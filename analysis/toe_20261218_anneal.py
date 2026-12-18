"""Search square-loop energy, counting one unit per negative trace magnitude."""
import os,tempfile,shutil,sys
from pathlib import Path
# Isolate legacy import side effects.
_tmp=tempfile.TemporaryDirectory()
for name in ["spin_cover.py","schlafli_transport.json"]:
    shutil.copy(Path(__file__).with_name("toe_20261218_"+name),_tmp.name)
sys.path.insert(0,_tmp.name)
from toe_20261218_spin_cover import M,edges,np,json,Path
from itertools import combinations
L={}
for i,j,p in edges:
    if i<j:
        L[i,j]=M[tuple(p)]
        L[j,i]=L[i,j].conj().T
idx={e:k for k,e in enumerate(sorted(e for e in L if e[0]<e[1]))}
B=[];weights=[]
for a,b,c,d in combinations(range(27),4):
    for i,j,k,l in [(a,b,c,d),(a,b,d,c),(a,c,b,d)]:
        loop=[(i,j),(j,k),(k,l),(l,i)]
        if all(e in L for e in loop):
            t=round(np.trace(L[l,i]@L[k,l]@L[j,k]@L[i,j]).real)
            if t:
                B.append([idx[tuple(sorted(e))] for e in loop])
                weights.append(t)
B=np.array(B);weights=np.array(weights)
assert len(B)==3510
# Each edge is in 65 nonzero squares. Heat bath over independent replicas.
def run():
    rng=np.random.default_rng(92502)
    incidence=np.array([np.flatnonzero((B==i).any(1)) for i in range(216)])
    size=256
    x=rng.choice([-1,1],(216,size)).astype(np.int8)
    w=(weights[:,None]*np.prod(x[B],axis=1)).astype(np.int8)
    best=9999
    history=[]
    for t in np.r_[np.geomspace(11,.38,220),[.001]*8]:
        for i in rng.permutation(216):
            a=incidence[i]
            h=w[a].sum(0)
            flip=h<t*rng.logistic(size=size)
            m=1-2*flip
            x[i]*=m.astype(np.int8)
            w[a]=w[a]*m
        loss=(4320-w.sum(0))//2
        k=loss.argmin()
        if loss[k]<best:
            best=int(loss[k])
            z=x[:,k].copy()
            history.append(best)
    u=weights*np.prod(z[B],axis=1)
    assert -u[u<0].sum()==best
    out=dict(loss=best,heavy=int((u==-4).sum()),unit=int((u==-1).sum()),history=history,negative=np.flatnonzero(z<0).tolist(),gaps=sorted(u[incidence].sum(1).tolist()),counts=dict(zip(*[a.tolist() for a in np.unique(loss,return_counts=True)])))
    print(best,out['heavy'],out['unit'],out['gaps'][:8])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()

