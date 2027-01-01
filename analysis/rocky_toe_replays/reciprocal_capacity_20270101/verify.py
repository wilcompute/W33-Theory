"""Portable replay of twelve independent modules, exact and invariant-check numeric outputs."""
import json,math,os,shutil,subprocess,sys,tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
jobs=[('genus6','run.py','results.json'),('genus6_code','run.py','results.json'),('action','action.py','action.json'),('arrow','arrow.py','arrow.json'),('compact','compactrecoil.py','compactrecoil.json'),('chiral','chiral.py','chiral.json'),('glue','glue.py','glue.json'),('glue','hodge_gaussian.py','hodge_gaussian.json'),('clock','clock.py','clock.json'),('clock','chiral_cursor.py','chiral_cursor.json'),('clock','wrap_cursor.py','wrap_cursor.json'),('clock','fiber.py','fiber.json')]
if len(sys.argv)>1:
 jobs=[j for j in jobs if j[0] in sys.argv[1:] or j[1] in sys.argv[1:]];assert jobs
def compare(a,b,p='$'):
 if isinstance(a,bool) or isinstance(b,bool):assert a==b,(p,a,b)
 elif isinstance(a,(int,float)) and isinstance(b,(int,float)):
  if isinstance(a,int) and isinstance(b,int):assert a==b,(p,a,b)
  else:assert math.isclose(a,b,rel_tol=2e-6,abs_tol=5e-8),(p,a,b)
 elif isinstance(a,list):
  assert isinstance(b,list) and len(a)==len(b),p
  for i,(x,y) in enumerate(zip(a,b)):compare(x,y,f'{p}[{i}]')
 elif isinstance(a,dict):
  assert isinstance(b,dict) and a.keys()==b.keys(),p
  for k in a:compare(a[k],b[k],f'{p}.{k}')
 else:assert a==b,(p,a,b)
def audit(folder,script,a,b):
 if folder=='compact':
  for v in (a,b):
   assert v['gauss_basis_states']==400388 and v['directed_hops']==152
   for r in v['recoil_cases']:
    assert r['max_divergence_residual']<1e-8
    assert abs(r['averaged_recoil']-r['exact_infinite_sum_rule'])<1e-5
    assert r['star_reconstruction_error']<1e-5
  compare(a['rounding_cases'],b['rounding_cases']);compare(a['torsion_lower_bounds'],b['torsion_lower_bounds'])
  for x,y in zip(a['recoil_cases'],b['recoil_cases']):
   for k in ('shape','S','Q','R','U','K','states','averaged_recoil','exact_infinite_sum_rule','universal_excess_bound','universal_recoil_bound','direct_epsilon'):compare(x[k],y[k],k)
   if x['K']!=0:
    for k in ('max_individual_departure','charge_excess_min','charge_excess_max'):compare(x[k],y[k],k)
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
