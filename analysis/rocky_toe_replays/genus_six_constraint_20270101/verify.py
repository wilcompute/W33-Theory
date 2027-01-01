"""Portable exact/invariant replay of ten research modules."""
import json,math,os,shutil,subprocess,sys,tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
jobs=[('quotient','run.py','results.json'),('monodromy','run.py','results.json'),('gravity','gravity.py','gravity.json'),('glue','glue.py','results.json'),('processor','processor.py','processor.json'),('processor','fixed_cell.py','fixed_cell.json'),('processor','fiber_record.py','fiber_record.json'),('photon','photonlimit.py','photonlimit.json'),('flavor','flavor.py','flavor.json'),('history','history.py','history.json'),('klein','run.py','results.json')]
if len(sys.argv)>1:jobs=[j for j in jobs if j[0] in sys.argv[1:] or j[1] in sys.argv[1:]];assert jobs
def compare(a,b,p='$'):
 if isinstance(a,bool) or isinstance(b,bool):assert a==b,(p,a,b)
 elif isinstance(a,(float,int)) and isinstance(b,(float,int)):
  if isinstance(a,int) and isinstance(b,int):assert a==b,(p,a,b)
  else:assert math.isclose(a,b,rel_tol=2e-6,abs_tol=2e-7),(p,a,b)
 elif isinstance(a,list):
  assert isinstance(b,list) and len(a)==len(b),p
  for i,(x,y) in enumerate(zip(a,b)):compare(x,y,f'{p}[{i}]')
 elif isinstance(a,dict):
  assert isinstance(b,dict) and a.keys()==b.keys(),p
  for k in a:compare(a[k],b[k],f'{p}.{k}')
 else:assert a==b,(p,a,b)
def audit(folder,script,a,b):
 if folder=='flavor':
  for k in a:
   if k!='metric':compare(a[k],b[k],k)
  for q in (a,b):
   assert q['metric']['metric_condition']>600
   assert max(q['metric']['residuals'])<1e-10
   assert q['metric']['condition_lower_phase_convention']>240
  for k in ('correlations','metric_condition','condition_lower_phase_convention'):compare(a['metric'][k],b['metric'][k],k)
 elif folder=='photon':
  for k in ('geometry_controls','polynomial_scaling_order_factors','exact_integer_states'):compare(a[k],b[k],k)
  for x,y in zip(a['compact_spectral_controls'],b['compact_spectral_controls']):
   keys=('kind','S','R','states','oscillator_modes','harmonic_gap','harmonic_residue','ground_energy','harmonic_ground_energy','total_magnetic_weight','full_probe_mean_frequency','full_probe_variance','mean_square_error_to_harmonic','full_spectrum_weight_lower_by_halfwidth')
   for k in keys:compare(x[k],y[k],k)
 else:compare(a,b)
with tempfile.TemporaryDirectory() as td:
 tmp=Path(td);env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'};ps=[]
 for i,(folder,script,res) in enumerate(jobs):
  d=tmp/str(i);shutil.copytree(src/folder,d);exp=json.loads((d/res).read_text());(d/res).unlink()
  f=(d/'stdout.txt').open('w');g=(d/'stderr.txt').open('w')
  p=subprocess.Popen([sys.executable,'-B',str(d/script)],cwd=d,env=env,stdout=f,stderr=g)
  ps.append((folder,script,res,p,f,g,d,exp))
 fail=[]
 for folder,script,res,p,f,g,d,exp in ps:
  rc=p.wait();f.close();g.close()
  try:
   assert rc==0,(rc,(d/'stderr.txt').read_text())
   got=json.loads((d/res).read_text() if (d/res).exists() else (d/'stdout.txt').read_text())
   audit(folder,script,exp,got);print(folder+'/'+script,'PASS','exact JSON' if exp==got else 'numeric / invariant tolerance',flush=True)
  except Exception as e:fail.append((folder,script,str(e)));print('FAIL',fail[-1],flush=True)
 if fail:raise RuntimeError(fail)
