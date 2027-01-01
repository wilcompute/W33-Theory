"""Coherent tetrahedron record transducer. python clock.py"""
import itertools as it,json,pathlib
import numpy as np
from scipy.linalg import expm
E=list(it.combinations(range(4),2))
V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
Q=V/2
C=np.zeros((4,6))
for e,(i,j) in enumerate(E): C[i,e]=2;C[j,e]=-2
D=Q.T@C
trip=list(it.combinations(range(6),3))
trees=np.array([abs(np.linalg.det(D[:,s]))>1 for s in trip])
assert trees.sum()==16
basis=list(it.combinations(range(10),3))
def ed(h):
    H=np.zeros((len(basis),len(basis)),complex)
    index={s:k for k,s in enumerate(basis)}
    for col,S in enumerate(basis):
        for j in S:
            T=list(S);sign=(-1)**T.index(j);T.remove(j)
            for i in range(10):
                if i in T:continue
                k=sum(x<i for x in T);U=tuple(sorted(T+[i]))
                H[index[U],col]+=h[i,j]*sign*(-1)**k
    return H
psi=np.array([np.linalg.det(Q[list(s),:]) if max(s)<4 else 0 for s in basis])
assert abs(psi@psi-1)<1e-14
edge_idx=[basis.index(tuple(4+i for i in s)) for s in trip]
def law(z,t):
    B=C*np.sqrt(z)[None,:]
    h=np.block([[np.zeros((4,4)),B],[B.T,np.zeros((6,6))]])
    G=Q.T@B;A=G@G.T
    lam=np.linalg.eigvalsh(A)
    U=expm(-1j*t*h)
    X=U[4:,:4]@Q
    amps=np.array([np.linalg.det(X[list(s),:]) for s in trip])
    p=np.prod(np.sin(t*np.sqrt(lam))**2)
    weights=np.array([np.prod(z[list(s)]) if ok else 0 for s,ok in zip(trip,trees)])
    q=weights/weights.sum()
    assert np.max(abs(abs(amps)**2-p*q))<1e-11
    assert abs(p-abs(amps)@abs(amps))<1e-11
    return p,q,amps,lam,h
rng=np.random.default_rng(20261231)
zset=[np.ones(6)]+list(np.exp(rng.uniform(-1,1,(15,6))))
max_ed=0;max_scaling=0;max_bound=0;rows=[]
for z in zset:
    p,q,amps,lam,h=law(z,.12)
    state=expm(-1j*.12*ed(h))@psi
    max_ed=max(max_ed,float(np.max(abs(state[edge_idx]-amps))))
    assert max_ed<1e-11
    for t in [.001,.005,.02,.05,.12]:
        p,q,_,lam,h=law(z,t)
        scale=2.3
        p2,q2,*_=law(scale*z,t/np.sqrt(scale))
        max_scaling=max(max_scaling,abs(p-p2),float(np.max(abs(q-q2))))
        approx=t**6*np.prod(lam)
        # sin²x/x² >= 1-x²/3 for |x|<=1 (alternating cosine bound)
        if t*np.sqrt(max(lam))<=1:
            lower=1-t*t*sum(lam)/3
            assert p<=approx*(1+1e-12) and p>=approx*lower*(1-1e-12)
            max_bound=max(max_bound,abs((p/approx-1)/t**2))
        # Fisher log-global-scale from success flag
        deriv=p*sum(t*np.sqrt(lam)/np.tan(t*np.sqrt(lam)))
        F=deriv**2/(p*(1-p))
        eps=1e-5
        pplus=law(z*np.exp(eps),t)[0];pminus=law(z*np.exp(-eps),t)[0]
        assert abs(deriv-(pplus-pminus)/(2*eps))<2e-8
        if np.allclose(z,1):rows.append(dict(t=t,p=p,leading=approx,F_logscale=F,F_per_success=F/p))
# coherent modulo counter: after pointer-controlled addition, undo exactly
# retain two coherent trial bits with arbitrary probabilities; no environment reset.
p=law(np.ones(6),.12)[0]
a=np.array([np.sqrt(1-p),np.sqrt(p)],complex)
x=np.zeros((2,2,3),complex);x[:,:,0]=np.outer(a,a)
y=np.zeros_like(x)
for i,j,k in it.product(range(2),range(2),range(3)):y[i,j,(k+i+j)%3]=x[i,j,k]
distribution=np.sum(abs(y)**2,axis=(0,1))
assert np.max(abs(distribution-[(1-p)**2,2*p*(1-p),p*p]))<1e-14
inv=np.zeros_like(x)
for i,j,k in it.product(range(2),range(2),range(3)):inv[i,j,k]=y[i,j,(k+i+j)%3]
assert np.max(abs(inv-x))<1e-14
out=dict(status='PASS',tree_count=int(trees.sum()),weight_cases=len(zset),time_cases=80,fermion_ED_dimension=len(basis),max_ED_residual=max_ed,max_scale_time_invariance_residual=max_scaling,uniform=rows,max_relative_error_per_t2=max_bound,coherent_counter_distribution=distribution.tolist())
print(json.dumps(out,indent=2))
pathlib.Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
