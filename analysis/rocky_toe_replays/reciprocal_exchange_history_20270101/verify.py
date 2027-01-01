"""Independent replay. Exact certificates compared; floating optimizers checked by invariant tests."""
import json, math, os, shutil, subprocess,sys,tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
jobs=[('torus_hodge','run.py','results.json'),('discriminant','run.py','results.json'),('arrow','arrow.py','arrow.json'),('clock','clock.py','clock.json'),('force','mobileforce.py','mobileforce.json'),('h27','h27.py','h27.json'),('h27','spectral_cert.py','spectral_cert.json'),('tree','tree.py','tree.json'),('family','familylock.py','familylock.json'),('family','familycontact.py','familycontact.json')]
if len(sys.argv)>1:
 jobs=[j for j in jobs if j[0] in sys.argv[1:] or j[1] in sys.argv[1:]]
 assert jobs, 'no requested verifier'
def compare(a,b,p='$'):
 if isinstance(a,bool) or isinstance(b,bool):assert a==b,p
 elif isinstance(a,(int,float)) and isinstance(b,(int,float)):
  if isinstance(a,int) and isinstance(b,int):assert a==b,(p,a,b)
  else:assert math.isclose(a,b,rel_tol=1e-6,abs_tol=3e-8),(p,a,b)
 elif isinstance(a,list):
  assert isinstance(b,list) and len(a)==len(b),p
  for i,(x,y) in enumerate(zip(a,b)):compare(x,y,f'{p}[{i}]')
 elif isinstance(a,dict):
  assert isinstance(b,dict) and a.keys()==b.keys(),p
  for k in a:compare(a[k],b[k],f'{p}.{k}')
 else:assert a==b,(p,a,b)
def audit(folder,script,a,b):
 if script=='familycontact.py':
  # local search can choose different symmetry-related branches and SVD coordinate frames;
  # the desired class is compared against a lower energy competitor, not global optimality.
  for x in (a,b):
   assert len(x)==75
   for c in sorted({r['cost'] for r in x}):
    z=[r for r in x if r['cost']==c]
    low=lambda p:min(r['energy'] for r in z if r['class_phases']==p)
    assert low([0,0,0]) < low([0,2,3])-.004
    assert low([0,1,4]) < low([0,2,3])-.0003
   assert all(r['gradient']<1e-6 for r in x)
 elif folder=='force':
  for x in (a,b):
   assert x['physical_states']==908648 and x['forward_gauge_hops']==1275192 and x['forward_plaquette_moves']==4275845
   for z in x['cases']:
    for q in z.get('full_evolutions',[]):
     assert q['energy_conservation_residual']<1e-8 and q['gauss_expectation_residual']<1e-8 and q['spectral_residual']<1e-7
     if q['feshbach_bound'] is not None:assert q['projected_error']<=q['feshbach_bound']+1e-9
  compare(a['periodic_radiative_residue'],b['periodic_radiative_residue'])
  for i,(x,y) in enumerate(zip(a['cases'],b['cases'])):
   for k in x:
    if k=='full_evolutions':
     for j,(u,v) in enumerate(zip(x[k],y[k])):
      for key in ('h','feshbach_bound','moved_prob'):compare(u[key],v[key],f'case{i}.evolution{j}.{key}')
      if u['feshbach_bound'] is not None:compare(u['projected_error'],v['projected_error'],f'case{i}.evolution{j}.projected_error')
    else:compare(x[k],y[k],f'case{i}.{k}')
 elif script=='h27.py':
  compare(a['exact'],b['exact'])
  # branch-cut argument of negative real eigenvalue may display ±pi
  for x in (a,b):
   n=x['numeric']
   assert min(n['Fourier_singular_values'])>.93
   assert max(n['clock_shift_identity_residuals'].values())<1e-8
   assert n['fiber_twirled_power_lie_ranks']==[1,52,52,52] and n['fiber_Lie_rank_with_orientation']==80
  for k in ('Fourier_singular_values','Fourier_condition','polar_nonscalar_monodromy_residual','raw_class_sum_non_clock_fraction'):compare(a['numeric'][k],b['numeric'][k],k)
 elif script=='familylock.py':
  # Numerical tied classes can be ordered differently on different platforms.
  for x in (a,b):
   assert x['joint_order3_order5']['target_rank']==17 and x['joint_order3_order5']['target_rank_noncentral']==11
   assert x['ideal_family_best']['phases']==[0,2,3] and x['full_E8_alcove'][-1]['candidate_rank']==4
   assert x['normal_force_range'][1]<-3.9e-6
   assert all(y['certified_gap_lower']>0 for y in x['full_E8_alcove'])
  compare(a['separate_holonomies'],b['separate_holonomies']);compare(a['ideal_family_runnerup_gap'],b['ideal_family_runnerup_gap'])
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
