"""Replay each standalone module in disposable temporary copies; compare frozen JSON."""
from pathlib import Path
import sys,shutil,tempfile,subprocess,json,os,math
ROOT=Path(__file__).resolve().parent
cases=[('eligibility', 'hex_records.py', 'hex_records.json', False), ('eligibility', 'flat_records.py', 'flat_records.json', False), ('eligibility', 'collapse_selector.py', 'collapse_selector.json', False), ('eligibility', 'signed_selector.py', 'signed_selector.json', False), ('eligibility', 'defect_crossover.py', 'defect_crossover.json', False), ('gauge', 'quantum_link.py', 'quantum_link.json', False), ('gauge', 'spin_ice.py', 'spin_ice.json', False), ('gauge', 'light_link.py', 'light_link.json', False), ('gauge', 'charged_dressing.py', 'charged_dressing.json', False), ('gauge', 'saturating_rishon.py', 'saturating_rishon.json', False), ('frames', 'gram_flux.py', 'gram_flux.json', False), ('frames', 'phase_frames.py', 'phase_frames.json', False), ('frames', 'occupation_code.py', 'occupation_code.json', False), ('frames', 'phase_splitting.py', 'phase_splitting.json', False), ('frames', 'paired_force.py', 'paired_force.json', False), ('gravity', 'stopping_clock.py', 'stopping_clock.json', False), ('gravity', 'coexact_clock.py', 'coexact_clock.json', False), ('gravity', 'susceptibility_depth.py', 'susceptibility_depth.json', False), ('gravity', 'metric_clock.py', 'metric_clock.json', False), ('conic', 'smoothness.py', 'smoothness.json', False), ('conic', 'spin_boundary.py', 'spin_boundary.json', False), ('conic', 'map_residue.py', 'map_residue.json', False), ('conic', 'multicover.py', 'multicover.json', False), ('conic', 'glsm_audit.py', 'glsm_audit.json', False), ('clocks', 'shared_seed_witness.py', 'shared_seed_witness.json', False), ('clocks', 'transparent_optical.py', 'transparent_optical.json', False), ('clocks', 'tagged_program.py', 'tagged_program.json', False), ('outside', 'causal_pascal.py', 'causal_pascal.json', False), ('outside', 'direct_rref.py', 'direct_rref.json', False), ('outside', 'memory_tester.py', 'memory_tester.json', False), ('outside', 'rank_theta.py', 'rank_theta.json', False)]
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
 if isinstance(a,float) and path.endswith('/scaled_second_error_ell3'):
  # Multiplication by ell^3 amplifies cancellation of independent quadratures.
  # The raw second-order errors and their rigorous convergence assertions are unchanged.
  return [] if isinstance(b,(int,float)) and math.isclose(a,b,rel_tol=2e-6,abs_tol=2e-7) else [path+' scaled quadrature residual difference']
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
