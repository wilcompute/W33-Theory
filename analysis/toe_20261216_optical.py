"""Input and output ports in the native labeling. No experimental data."""
from pathlib import Path
import json, numpy as np
from itertools import combinations
from toe_20261216_exchange import read,E,P
def main():
    graphs=[];hist=[]
    for row in read('signed_diagnostic')['rows']:
        m=row['deleted'];V=sorted(set(range(80))-{v for i in m for v in E[i]})
        H=np.zeros((80,80),int)
        for u,v in E:
            if u in V and v in V:H[u,v]=H[v,u]=1
        graphs.append(H)
        hist.append(int(sum(np.diag(np.linalg.matrix_power(H,4))==26)))
    assert len(set(hist))==4
    common=[i for i in range(80) if all(sum(g[i]) for g in graphs)]
    probes=[]
    for k in [2,4,6,8]:
        d=np.array([np.linalg.matrix_power(g,k).diagonal() for g in graphs])
        for n in range(1,5):
            ans=next((t for t in combinations(common,n) if len(set(map(tuple,d[:,t])))==4),None)
            if ans:
                probes.append(dict(moment=k,ports=ans,values=d[:,ans].tolist()));break
    H=graphs[-1]
    paths=[[3]]
    for _ in range(4):paths=[q+[int(j)] for q in paths for j in np.flatnonzero(H[q[-1]])]
    paths=[q for q in paths if q[-1]==21]
    assert len(paths)==4 and sum(9 in q and 70 in q for q in paths)==1
    # Passive four-arm splitter, phase plate and inverse splitter.
    U=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
    assert np.array_equal(U@U,np.eye(4))
    # Deterministic conservative intensity ranges for independent arm
    # transmissions [0.95,1] and phase errors bounded by 0.03 radians.
    error=1-np.sqrt(.95)+.03
    arm=[]
    for z in [1,0,-1]:
        p=abs((U@np.diag([1,1,1,z])@U)[0,0])**2
        arm.append(dict(z=z,ideal=p,lower=(np.sqrt(p)-error)**2,upper=min(1.,(np.sqrt(p)+error)**2)))
    assert all(x['lower']>y['upper'] for x,y in zip(arm,arm[1:]))
    # Full network evolution with homogeneous modal loss.
    sim=[]
    for t in [.1,.25,.5,1.]:
        for z in [1,0,-1]:
            B=H.copy();B[9,70]=B[70,9]=z
            w,Q=np.linalg.eigh(B)
            p=abs((Q[3]*Q[21])@np.exp(-1j*t*w))**2
            sim.append(dict(t=t,z=z,probability=p,with_uniform_loss_rate_0_1=p*np.exp(-.1*t)))
    return dict(representatives=[r['deleted'] for r in read('signed_diagnostic')['rows']],
                counts_26=hist,minimum_ports_at_fixed_moment=probes,paths=paths,interferometer=arm,continuous_walk=sim)
if __name__=='__main__':
    d=main();print(d['minimum_ports_at_fixed_moment'],d['paths'])
    (P/'toe_20261216_optical_results.json').write_text(json.dumps(d,indent=2)+'\n')
