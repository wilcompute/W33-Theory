"""Counter-only homogeneous memory selection. Test same-label reinforcement control."""
from pathlib import Path
import json,numpy as np
from scipy.special import i0e
def heat(p,t):return float(i0e(t*p/2).prod())
def simulate(seed,N,feedback):
    rng=np.random.default_rng(seed)
    records=np.zeros(3,int)
    images=[]
    for k in range(1,N+1):
        if feedback=='reinforce':w=1.+records
        elif feedback=='uniform':w=np.ones(3)
        else:w=1./(1.+records)
        p=w/w.sum()
        # one actual transition: preserve label j, reverse the other two
        j=int((rng.random()>=np.cumsum(p)[:2]).sum())
        records[j]+=1
        if k in (100,1000,10000):
            images.append([k,p.tolist(),float(heat(p,300)/heat(np.ones(3)/3,300))])
    return images
out={}
for name in ('reinforce','uniform','balance'):
    runs=[simulate(seed,10000,name) for seed in range(24)]
    out[name]=runs
    err=[np.mean([np.linalg.norm(np.array(row[i][1])-1/3) for row in runs]) for i in range(3)]
    print(name,err)
    if name=='balance':assert err[2]<.012
    if name=='reinforce':assert err[2]>.2
for p in np.random.default_rng(16).dirichlet([1,1,1],size=500):
    for t in (1,100,10000):
        assert heat(p,t)>=heat(np.ones(3)/3,t)-1e-12
Path(__file__).with_suffix('.json').write_text(json.dumps(out)+'\n')
