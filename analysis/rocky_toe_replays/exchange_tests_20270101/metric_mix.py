"""Stress test only. The invariant-sector Gram is used as a proxy for all sectors."""
from pathlib import Path
import numpy as np,json
here=Path(__file__).resolve().parent
data=json.loads((here.parent/'reciprocal_canonical_20270101/matter/metric.json').read_text())
def half(G):
    w,v=np.linalg.eigh(G)
    assert min(w)>0
    return (v*w**(-.5))@v.conj().T
def sim(x,G):
    a=2-2*np.cos(2*np.pi*x/5)
    b=5-a
    e,f,g=np.eye(3)
    A=half(G)
    B=half(G+np.outer(f,f)*G[1,1]/a**2)
    u=A.T@np.diag([b,b-a,1+a+b])@A
    d=A.T@np.diag([b,b,1+b])@B
    U,s,_=np.linalg.svd(u)
    D,t,_=np.linalg.svd(d)
    V=U[:,::-1].conj().T@D[:,::-1]
    assert np.allclose(V.conj().T@V,np.eye(3))
    return dict(up=(s/s[0]).tolist(),down=(t/t[0]).tolist(),angles_proxy=abs(V[[0,1,0],[1,2,2]]).tolist(),J=float((V[0,0]*V[1,1]*V[0,1].conj()*V[1,0].conj()).imag))
out=[]
for c in data['controls']:
    for r in c['rows']:
        if r['trial']!=96: continue
        for part in ['train','heldout']:
            G=np.array(r[part]['idempotent_metric'],complex)
            for x in (1,2):
                z=sim(x,G)
                assert abs(sim(x,G.conj())['J']+z['J'])<1.e-9
                out.append(dict(metric=c['name'],measure=r['volume'],part=part,x=x,**z))
for k in ['up','down','angles_proxy','J']:
    v=np.array([r[k] for r in out])
    print(k,v.min(0),v.max(0))
(here/'metric_mix.json').write_text(json.dumps(out,indent=2)+'\n')
