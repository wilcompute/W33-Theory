"""Check saved results. --full regenerates all scripts first."""
from pathlib import Path
import sys,subprocess,json,itertools as it
import numpy as np
p=Path(__file__).resolve().parent
if '--full' in sys.argv:
    for spec in ['spin','bracket','clocks','six','hodge','exact','inverse','ranklaw','complex_check','vacuum 0','vacuum 1','scrambles 1']:
        f,*args=spec.split()
        subprocess.run([sys.executable,'-B',f+'.py',*args],cwd=p,check=True)
def get(k):return json.loads((p/(k+'.json')).read_text())
from ranklaw import case
from collections import Counter
proof=[]
counts=Counter()
for s,a in it.product(range(5),range(1,5)):
    for h in [a,5-a]:counts.update(case(s,a,h,proof))
assert get('ranklaw')==dict(counts=counts,witnesses=proof) and sum(counts.values())==2536
assert get('spin')['error']<1e-12 and get('bracket')['lie_dim']==171
assert get('clocks')['six_symmetries']==120 and len(get('clocks')['all'])==6
assert get('inverse')['waves']==[2,0,0,0,2] and len(get('inverse')['skew'])==10
assert len(get('hodge')['selections'])==2 and get('six')['solutions']==2
for row in get('exact'):
    c=np.array(row['conference'])
    assert np.array_equal(c@c,5*np.eye(6))
    holes=np.zeros((6,6),int)
    for j in np.array(row['twice_lorentz']):
        assert np.array_equal(j@j,-4*np.eye(6)) and np.array_equal(j,-j.T)
        holes+=j==0
    assert np.array_equal(holes,1+4*np.eye(6))
for a in get('complex_check').values():assert a['rank']==a['ambiguity']==0 and a['tests']==9
for k in ('vacuum0','vacuum1'):
    r=get(k)
    assert r['MA'][1]<r['MA'][0] and r['HYM'][-1]<r['HYM'][0]
    assert np.allclose((np.array(r['12']['V'])**2).sum(1),1)
a=[r['J'] for r in get('scrambles')]
print('Checks passed.',counts,'CP control mean, std',np.mean(a),np.std(a,ddof=1))
