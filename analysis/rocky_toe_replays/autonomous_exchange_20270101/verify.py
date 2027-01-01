"""Replay every published experiment in isolated directories; validate cross-platform numeric certificates."""
import json, math, os, shutil, subprocess, sys, tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
jobs=[('relay','relay.py','relay.json'),('autochiral','autochiral.py','autochiral.json'),('protected27','protected27.py','exact.json'),('protected27','holonomy.py','holonomy.json'),('protected27','spectrum.py','spectrum.json'),('e8family','e8family.py','e8family.json'),('creative','recordforce.py','recordforce.json'),('commoncone','commoncone.py','commoncone.json'),('family_stationarity','run.py','results.json'),('relay_energy','run.py','results.json')]
def compare(a,b,path='$'):
 if isinstance(a,bool) or isinstance(b,bool):assert a==b,path
 elif isinstance(a,(int,float)) and isinstance(b,(int,float)):
  if isinstance(a,int) and isinstance(b,int):assert a==b,(path,a,b)
  else:assert math.isclose(a,b,rel_tol=5e-7,abs_tol=2e-8),(path,a,b)
 elif isinstance(a,list):
  assert isinstance(b,list) and len(a)==len(b),path
  for i,(x,y) in enumerate(zip(a,b)):compare(x,y,f'{path}[{i}]')
 elif isinstance(a,dict):
  assert isinstance(b,dict) and a.keys()==b.keys(),path
  for k in a:compare(a[k],b[k],f'{path}.{k}')
 else:assert a==b,(path,a,b)
def audit(name,a,b):
 if name=='family_stationarity':
  for v in (a,b):
   assert len(v['scan'])==24
   for x in v['scan']:
    # constrained Weyl replay must give actual branch; relaxed local endpoint may vary
    assert x['replayed_forces']==12 and x['replayed_light']==[0,0,9],x
    assert x['energy_reconstruction_error'] is None or x['energy_reconstruction_error']<1e-8,x
    assert x['line_derivative']<-.004 and abs(x['line_derivative']-x['fd'])<1e-9,x
    assert x['energy_drop']>0 and x['light']==[0,0,0],x
  compare(a['ideal_trinification'],b['ideal_trinification'])
 elif name=='commoncone':
  for v in (a,b):
   z=v['actual'];assert z['basis']==146343 and z['principal_component']==146327
   assert z['ground_interval'][1]-z['ground_interval'][0]<1e-5
   assert z['gap_cert']>0 and max(abs(s) for s in z['eigenvalues'][:14])<1e-6 and z['eigenvalues'][14]>1
   assert abs(z['independent_tilted_semigroup']['variance_finite_difference']-z['independent_tilted_semigroup']['variance_formula'])<1e-5
  compare(a['topology'],b['topology']);compare(a['gaussian'],b['gaussian'])
  compare(a['actual']['eigenvalues'],b['actual']['eigenvalues'])
  # exact rational histories; numerical quadrature diagnostics independent
  for x,y in zip(a['plane_strong_coupling'],b['plane_strong_coupling']):
   for k in ('L','history_count','one_plane_history_sum','leading_helicity_coefficient'):compare(x[k],y[k])
 else:compare(a,b)
with tempfile.TemporaryDirectory() as td:
 tmp=Path(td); env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}; ps=[]
 for i,(folder,script,result) in enumerate(jobs):
  d=tmp/str(i);shutil.copytree(src/folder,d)
  exp=json.loads((d/result).read_text());(d/result).unlink()
  f=(d/'stdout.txt').open('w');g=(d/'stderr.txt').open('w')
  p=subprocess.Popen([sys.executable,'-B',str(d/script)],cwd=d,env=env,stdout=f,stderr=g)
  ps.append((folder,script,result,p,f,g,d,exp))
 fail=[]
 for folder,script,result,p,f,g,d,exp in ps:
  code=p.wait();f.close();g.close()
  try:
   assert code==0,(code,(d/'stderr.txt').read_text())
   got=json.loads((d/result).read_text() if (d/result).exists() else (d/'stdout.txt').read_text())
   audit(folder,exp,got)
   print(folder+'/'+script,'PASS','exact JSON' if exp==got else 'numeric / invariant tolerance',flush=True)
  except Exception as e:fail.append((folder,script,str(e)));print('FAIL',fail[-1],flush=True)
 if fail:raise RuntimeError(fail)
