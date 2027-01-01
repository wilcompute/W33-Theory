"""Replay in a temporary sibling tree, compare exact and floating fields."""
from pathlib import Path
import tempfile,subprocess,sys,json,math,shutil,os
p=Path(__file__).resolve().parent
def match(a,b):
    if isinstance(a,list):return len(a)==len(b) and all(match(x,y) for x,y in zip(a,b))
    if isinstance(a,dict):return a.keys()==b.keys() and all(match(a[k],b[k]) for k in a)
    if isinstance(a,float):return math.isclose(a,b,rel_tol=1.e-8,abs_tol=3.e-8 if name=='echo' else 1.e-12)
    return a==b
with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp)/p.name
    for directory,files in [(p.name,[x.name for x in p.glob('*.py')]),('record_sector_20270101',['sectors.py']),('exchange_hierarchy_20270101',['vacuum.py','nodes.py','bands.py'])]:
        target=Path(tmp)/directory
        target.mkdir()
        for f in files:shutil.copyfile(p.parent/directory/f,target/f)
    for name in 'law routing records cert frames echo flavor links'.split():
        subprocess.run([sys.executable,'-B',name+'.py'],cwd=d,check=True,stdout=subprocess.DEVNULL,env={**os.environ,'OPENBLAS_NUM_THREADS':'1'})
        f=name+'.json'
        assert match(json.loads((d/f).read_text()),json.loads((p/f).read_text())),name
        print(name,'passed',flush=True)
