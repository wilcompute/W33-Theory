from pathlib import Path
import sys,json,tempfile,shutil,subprocess,math,os
p=Path(__file__).resolve().parent
def same(a,b):
    if isinstance(a,list):return len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
    if isinstance(a,dict):return a.keys()==b.keys() and all(same(a[k],b[k]) for k in a)
    if isinstance(a,float):return math.isclose(a,b,rel_tol=1.e-6,abs_tol=1.e-8)
    return a==b
with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp)/p.name
    d.mkdir()
    for name,file in [('record_sector_20270101','sectors.py'),('exchange_hierarchy_20270101','vacuum.py'),('return_gravity_20270101','shared.py'), *[('record_space_20270101',f+'.py') for f in ('heat','cone','reconstruct')], ('clock_covariance_20270102','defect.py'), ('clock_covariance_20270102','charge.py')]:
        q=Path(tmp)/name
        q.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(p.parent/name/file,q/file)
    names='ward record berry local returns quench'.split()
    for name in names:shutil.copyfile(p/(name+'.py'),d/(name+'.py'))
    for name in names:
        subprocess.run([sys.executable,'-B',name+'.py'],cwd=d,check=True,stdout=subprocess.DEVNULL,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1'))
        f=name+'.json'
        assert same(json.loads((d/f).read_text()),json.loads((p/f).read_text())),name
        print(name,'passed',flush=True)