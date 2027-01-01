"""Exchange pump, metric phase and time inference. These tests are independent."""
from pathlib import Path
import json,numpy as np
here=Path(__file__).resolve().parent
def pump(n,direction,offset):
    k,t=np.meshgrid(*([np.arange(n)*2*np.pi/n]*2),indexing='ij')
    a=offset+.55*np.cos(t)
    h=direction*.9*np.sin(t)
    off=1+a+(1-a)*np.exp(-1j*k)
    H=np.stack((h,off,off.conj(),-h),-1).reshape(n,n,2,2)
    w,v=np.linalg.eigh(H)
    v=v[...,0]
    def link(j):
        d=(v.conj()*np.roll(v,-1,axis=j)).sum(-1)
        return d/abs(d)
    x,y=link(0),link(1)
    curvature=np.angle(x*np.roll(y,-1,axis=0)/(y*np.roll(x,-1,axis=1)))
    return [n,direction,offset,float(curvature.sum()/(2*np.pi)),float(np.min(w[:,:,1]-w[:,:,0]))]
pumps=[pump(n,d,b) for n in (10,20,40) for d,b in ((1,0),(-1,0),(1,.75))]
for a,b,c in np.reshape(pumps,(3,3,5)):
    assert np.allclose([abs(a[3]),a[3]+b[3],c[3]],[1,0,0])
print('pump',pumps[3:6])
data=json.loads((here.parent/'reciprocal_canonical_20270101/matter/metric.json').read_text())
def loop(G):
    return G[0,1]*G[1,2]*G[2,0]
results=[]
for g in data['controls']:
    for row in g['rows']:
        pair=[]
        for key in ('train','heldout'):
            G=np.array(row[key]['idempotent_metric'],complex)
            D=np.diag(np.exp(1j*np.array([.4,1.2,-.6])))
            z=loop(G)
            assert np.allclose(loop(D.conj().T@G@D),z)
            assert np.allclose(loop(G[[1,0,2]][:,[1,0,2]]),z.conjugate())
            pair.append(float(np.angle(z)))
        results.append([g['name'],row['volume'],row['trial'],*pair])
print('metric',[r for r in results if r[2]==96])
# Information about elapsed time from a Poisson jump count vs final position.
# Each jump +-1 on a 20-cycle. The conditional distribution given N is time independent.
from scipy.linalg import expm
def fisher(t,bias):
    x=np.eye(20)
    Q=(1+bias)/2*np.roll(x,1,axis=0)+(1-bias)/2*np.roll(x,-1,axis=0)-x
    p=expm(t*Q)[:,0]
    dp=Q@p
    frac=float(t*np.sum(dp**2/p))
    assert 0<=frac<=1+1e-10
    return [t,bias,frac]
info=[fisher(t,b) for b in (0.,.6,1.) for t in (1.,10.,50.,200.)]
print('fraction',info)
(here/'independent.json').write_text(json.dumps(dict(pumps=pumps,metric=results,fisher=info),indent=2)+'\n')
