"""Replay each standalone module in disposable temporary copies; compare frozen JSON."""
from pathlib import Path
import sys,shutil,tempfile,subprocess,json,os,math
ROOT=Path(__file__).resolve().parent
cases=[('assembly', 'annealed.py', 'annealed.json', False), ('assembly', 'switch_parent.py', 'switch_parent.json', False), ('berry', 'bundle.py', 'bundle.json', False), ('berry', 'frame_contact.py', 'frame_contact.json', False), ('berry', 'orbit.py', 'orbit.json', False), ('berry', 'stabilizer.py', 'stabilizer.json', False), ('clock', 'symmetry_parent.py', 'symmetry_parent.json', False), ('clock', 'kl_derivative.py', 'kl_derivative.json', False), ('clock', 'clock_mediator.py', 'clock_mediator.json', False), ('clock', 'bare_field_mediator.py', 'bare_field_mediator.json', False), ('clock', 'coupled_cooldown.py', 'coupled_cooldown.json', False), ('flavor', 'characters.py', 'characters.json', False), ('flavor', 'conic.py', 'conic.json', False), ('flavor', 'conic_boundary.py', 'conic_boundary.json', False), ('flavor', 'continuous.py', 'continuous.json', False), ('gravity', 'joint_sources.py', 'joint_sources.json', False), ('gravity', 'serial_dual.py', 'serial_dual.json', False), ('novel', 'temporal_positivity.py', 'temporal_positivity.json', False), ('reciprocal', 'induced_loops.py', 'induced_loops.json', False), ('reciprocal', 'pi_flux.py', 'pi_flux.json', False), ('reciprocal', 'quantum_metric.py', 'quantum_metric.json', False), ('reciprocal', 'rpa_pole.py', 'rpa_pole.json', False)]
def compare(a,b,path=''):
 if path.endswith('/independent_fd_residual'):
  return [] if 0<=a<1e-5 and 0<=b<1e-5 else [path+' finite difference threshold']
 if path.endswith('/optimization_iterations') or path.endswith('/optimization_status'):
  return []
 if path.endswith('/weight_max_discrepancy') or path.endswith('/numerical_weights_off_diameter'):
  return [] if isinstance(b,(int,float)) and (math.isclose(a,b,rel_tol=2e-4,abs_tol=2e-6) or b<1e-6 and a<1e-6) else [f'{path}: {a} vs {b}']
 if isinstance(a,dict):
  if not isinstance(b,dict) or a.keys()!=b.keys():return [path+' keys']
  return sum((compare(a[k],b[k],path+'/'+k) for k in a),[])
 if isinstance(a,list) and path.endswith('/idempotent_metric'):
  # Each normalized residue eigenvector carries an arbitrary independent phase.
  # Recover a common diagonal phase from the first row and verify the ENTIRE matrix.
  try:
   A=[[complex(v) for v in row]for row in a]; B=[[complex(v)for v in row]for row in b]
   d=[1+0j]+[B[0][j]/A[0][j] for j in range(1,len(A))]
   d=[v/abs(v) for v in d]
   err=max(abs(A[i][j]*d[i].conjugate()*d[j]-B[i][j])for i in range(len(A))for j in range(len(A)))
   return [] if err<2e-6 else [f'{path} phase-aligned matrix residual {err}']
  except (ZeroDivisionError,TypeError,ValueError,IndexError):pass
 if isinstance(a,list):
  if not isinstance(b,list) or len(a)!=len(b):return [path+' length']
  return sum((compare(x,y,path+'/'+str(i))for i,(x,y) in enumerate(zip(a,b))),[])
 if isinstance(a,str) and a.startswith('(') and a.endswith('j)'):
  try:
   return [] if abs(complex(a)-complex(b))<=2e-8+2e-6*abs(complex(a)) else [path+' complex difference']
  except (ValueError,TypeError):pass
 if isinstance(a,float) and path.startswith('/lorentz.py/refinement/') and path.endswith(('/scalar_error','/curvature_error')):
  # Lorentz continuum reference nests finite differences at 2e-6 and 1e-4.
  # Compare cancellation-sensitive reference diagnostics at absolute 1e-5;
  # exact torsion, metric, Bianchi and convergence assertions remain unchanged.
  return [] if isinstance(b,(int,float)) and math.isclose(a,b,rel_tol=2e-6,abs_tol=1e-5) else [path+' nested derivative difference']
 if isinstance(a,float) and path.endswith('/max_scaled_error'):
  # Low spectrum residual after dividing by h^4 amplifies cancellation of
  # eigensolver roundoff. Compare the residual, not the physical levels alone.
  return [] if isinstance(b,(int,float)) and math.isclose(a,b,rel_tol=2e-5,abs_tol=2e-7) else [path+' scaled ED residual difference']
 if isinstance(a,float) and path.endswith('/magnetic_finite_coefficient'):
  # Subtracted finite part is a cancellation-sensitive diagnostic after removing IR logarithm.
  return [] if isinstance(b,(int,float)) and math.isclose(a,b,rel_tol=1e-5,abs_tol=3e-6) else [path+' finite-part difference']
 if isinstance(a,float) and path.endswith('/stiffness_fd_relative_error'):
  return [] if 0<=a<1e-4 and 0<=b<1e-4 else [path+' finite difference threshold']
 if isinstance(a,float) and path.endswith('/fd_hessian_residual'):
  return [] if 0<=a<1e-6 and 0<=b<1e-6 else [path+' residual threshold']
 if isinstance(a,float):
  return [] if isinstance(b,(int,float)) and math.isclose(a,b,rel_tol=2e-6,abs_tol=2e-8) else [f'{path}: {a} vs {b}']
 return [] if a==b else [f'{path}: {a} vs {b}']
def main():
 env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
 with tempfile.TemporaryDirectory() as temp:
  base=Path(temp)
  for d in {a[0]for a in cases}:shutil.copytree(ROOT/d,base/d)
  fail=[]
  for d,s,j,stdout in cases:
   if len(sys.argv)>1 and d not in sys.argv[1:] and s not in sys.argv[1:]:continue
   run=subprocess.run(["node" if s.endswith(".js") else sys.executable,*s.split()],cwd=base/d,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace')
   if run.returncode:
    print(d,s,'FAILED',run.stderr[-1500:],flush=True);fail.append(s);continue
   if j is None:
    print(d,s,'PASS assertions',flush=True);continue
   try:
    a=json.loads((ROOT/d/j).read_text(encoding='utf-8'));b=json.loads(run.stdout if stdout else (base/d/j).read_text(encoding='utf-8'))
    dif=compare(a,b,"/"+s)
    if dif:fail.append(s);print(d,s,'FROZEN DIFFERENCES',len(dif),dif[:5],flush=True)
    else:print(d,s,'PASS exact JSON' if a==b else 'PASS numerical comparison',flush=True)
   except Exception as e:fail.append(s);print(d,s,'PARSE ERROR',repr(e),flush=True)
  print('FAILED',fail,flush=True)
  return int(bool(fail))
if __name__=='__main__':raise SystemExit(main())
