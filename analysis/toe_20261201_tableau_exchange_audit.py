"""Cross-check Young orthogonal exchange with full tensor code and Coxeter relations."""
import json, itertools, math, random
from pathlib import Path
import numpy as np
from toe_20261201_tableau_exchange_remote import tableaux, run
def small():
    n=6; N=3**n
    powers=3**np.arange(n); X=(np.arange(N)[:,None]//powers)%3
    perms=list(itertools.permutations(range(3)))
    signs=[(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3)) for p in perms]
    vs=[]
    for a in itertools.combinations(range(n),3):
        if 0 not in a: continue
        b=[j for j in range(n) if j not in a]
        v=np.zeros(N)
        for p,sp in zip(perms,signs):
            for q,sq in zip(perms,signs):
                x=np.zeros(n,dtype=int);x[list(a)]=p;x[b]=q;v[x@powers]=sp*sq
        vs.append(v)
    V,s,_=np.linalg.svd(np.array(vs).T,full_matrices=False)
    Q=V[:,s>1e-8];assert Q.shape[1]==5
    HQ=np.zeros_like(Q)
    for k in range(n-1):
        swapped=X.copy();swapped[:,[k,k+1]]=swapped[:,[k+1,k]]
        HQ+=(1+.2*math.cos(k*1.731))*Q[swapped@powers]
    E=np.linalg.eigvalsh(Q.T@HQ)
    exact=run(2)['energies'];error=float(np.max(abs(E[:2]-exact)))
    assert error<1e-10
    return dict(spectrum=E.tolist(),error=error)
def coxeter():
    ts=tableaux(6);rng=random.Random(42)
    def action(v,k):
        w={}
        for t,c in v.items():
            count=[0,0,0];a=[]
            for r in t:a.append(count[r]-r);count[r]+=1
            d=a[k+1]-a[k];w[t]=w.get(t,0)+c/d
            if abs(d)>1:
                u=list(t);u[k],u[k+1]=u[k+1],u[k];u=tuple(u)
                w[u]=w.get(u,0)+c*math.sqrt(1-1/d**2)
        return w
    def delta(a,b):return max(abs(a.get(k,0)-b.get(k,0)) for k in set(a)|set(b))
    errs=[0.,0.,0.]
    for t in rng.sample(ts,300):
        v={t:1.}
        for i in range(17):
            errs[0]=max(errs[0],delta(action(action(v,i),i),v))
            if i<16:errs[1]=max(errs[1],delta(action(action(action(v,i),i+1),i),action(action(action(v,i+1),i),i+1)))
            for j in range(i+2,17):errs[2]=max(errs[2],delta(action(action(v,i),j),action(action(v,j),i)))
    assert max(errs)<1e-12
    return dict(sampled_tableaux=300,errors=errs,checks=300*(17+16+120))
if __name__=='__main__':
    r=dict(full_tensor=small(),coxeter=coxeter())
    print(json.dumps(r),flush=True)
    (Path(__file__).resolve().parent.parent/'data'/'toe_20261201_tableau_exchange_audit.json').write_text(json.dumps(r,indent=2)+'\n')
