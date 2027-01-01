"""Execute in a temporary folder and compare all committed fixtures."""
import json,numpy as np,subprocess,sys,tempfile,shutil
from pathlib import Path
p=Path(__file__).resolve().parent
def same(a,b):
    if isinstance(a,dict):return a.keys()==b.keys() and all(same(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(same(i,j) for i,j in zip(a,b))
    if isinstance(a,float):return np.isclose(a,b,atol=2e-7 if f.stem=='split' else 2e-11,rtol=2e-5)
    return a==b
with tempfile.TemporaryDirectory() as td:
    d=Path(td)
    for f in p.glob('*.py'):shutil.copy2(f,d/f.name)
    for stem in 'localized filter charge cubic split bounds covers'.split():
        subprocess.run([sys.executable,'-B',stem+'.py'],cwd=d,check=True,stdout=subprocess.DEVNULL)
        print(stem,'ran',flush=True)
    for f in sorted(p.glob('*.json')):
        assert same(json.loads(f.read_text()),json.loads((d/f.name).read_text())),f
    print('Replay passed')