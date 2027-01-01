"""Replay each standalone module in disposable temporary copies; compare frozen JSON."""
from pathlib import Path
import sys,shutil,tempfile,subprocess,json,os,math
ROOT=Path(__file__).resolve().parent
cases=[('clockforce', 'clockforce.py', 'clockforce.json', False), ('clockforce', 'fourth.py', 'fourth.json', False), ('clockforce', 'energy_exchange.py', 'energy_exchange.json', False), ('clockforce', 'dynamic.py', 'dynamic.json', False), ('clockforce', 'budget.py', 'budget.json', False), ('clockforce', 'ratio_no_go.py', 'ratio_no_go.json', False), ('clockforce', 'fcc_green.py', 'fcc_green.json', False), ('clockforce', 'fermi_gate.py', 'fermi_gate.json', False), ('mass', 'spin_lift.py', 'spin_lift.json', False), ('mass', 'joint_vacuum.py', 'joint_vacuum.json', False), ('mass', 'reciprocal.py', 'reciprocal.json', False), ('mass', 'fcc_green.py', 'fcc_green.json', False), ('eligibility', 'rank_selector.py', 'rank_selector.json', False), ('eligibility', 'flag_parent.py', 'flag_parent.json', False), ('eligibility', 'bounded_ports.py', 'bounded_ports.json', False), ('eligibility', 'entropy_limits.py', 'entropy_limits.json', False), ('gauge', 'paired_cone.py', 'paired_cone.json', False), ('gauge', 'paired_quantum_link.py', 'paired_quantum_link.json', False), ('gauge', 'paired_path_gauge.py', 'paired_path_gauge.json', False), ('gauge', 'spin_oscillator.py', 'spin_oscillator.json', False), ('gravity', 'clock_mass.py', 'clock_mass.json', False), ('gravity', 'schur_clock.py', 'schur_clock.json', False), ('gravity', 'subdivision.py', 'subdivision.json', False), ('gravity', 'transported_clock.py', 'transported_clock.json', False), ('outside', 'eligibility.py', 'eligibility.json', False), ('flavor', 'fs_comparator.py', 'fs_comparator.json', True), ('flavor', 'hidden_rg.py', 'hidden_rg.json', True), ('flavor', 'tensor_support.py', 'tensor_support.json', True), ('flavor', 'audit_scan.py', 'audit_scan.json', True)]
def compare(a,b,path=''):
 if path.startswith('/paired_cone.py/bands/') and '/speed_tests/' in path and path.endswith('/relative_error') and isinstance(a,float):
  # Relativistic slope check divides diagonalization error by a tiny path
  # tunnelling energy. Actual eigenenergies and predicted speed still
  # separately compare; script's strict relative-error bound remains.
  return [] if isinstance(b,(int,float)) and math.isclose(a,b,rel_tol=2e-6,abs_tol=2e-7) else [f'{path}: {a} vs {b}']
 if path.startswith('/clockforce.py/exact_full_quantum/') and '/response/' in path and path.endswith('/third'):
  # Odd finite difference divides small eigenvalue cancellation by 2 eps^3.
  # Exact cubic coefficient and full spectral Ward assertions are compared separately.
  return [] if isinstance(b,(int,float)) and math.isclose(a,b,rel_tol=2e-6,abs_tol=5e-7) else [f'{path}: {a} vs {b}']
 if path.startswith('/reciprocal.py/static_phase_local_optimizations/') and path.endswith('/scan'):
  # Symmetry-equivalent flux sectors have identical energies; sorting by
  # floating eigenvalue reverses their order across platforms. Compare each sign tuple.
  if not isinstance(b,list) or len(a)!=len(b):return [path+' length']
  A={tuple(r['signs']):r for r in a};B={tuple(r['signs']):r for r in b}
  if A.keys()!=B.keys():return [path+' sign keys']
  return sum((compare(A[k],B[k],path+'/'+str(k)) for k in sorted(A)),[])
 if path.startswith('/reciprocal.py/static_phase_local_optimizations/') and path.endswith('/gradient'):
  # Independent BFGS stopping tolerances; the underlying script verifies
  # the small gradient component, and each optimum energy/density is compared.
  return [] if 0<=a<3e-5 and 0<=b<3e-5 else [path+' optimization residual']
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
