"""Local CG and graph definitions from composition_foundations_20270101 (unchanged)."""
import itertools as it, math
from functools import lru_cache
import numpy as np
import scipy.linalg as la
def kron_all(items):
    m=np.array([[1.]])
    for a in items:m=np.kron(m,a)
    return m
@lru_cache(None)
def singlets(ks):
    ds=[k+1 for k in ks];size=math.prod(ds)
    z=np.zeros(size);jp=np.zeros((size,size))
    for i,k in enumerate(ks):
        m=k/2-np.arange(k+1)
        Jp=np.diag(np.sqrt((k/2-m[1:])*(k/2+m[1:]+1)),1)
        jp+=kron_all([Jp if j==i else np.eye(d) for j,d in enumerate(ds)])
        z+=np.diag(kron_all([np.diag(m) if j==i else np.eye(d) for j,d in enumerate(ds)]))
    zero=np.flatnonzero(abs(z)<1e-12)
    if not len(zero):return np.empty((size,0))
    ker=la.null_space(jp[:,zero]);Q=np.zeros((size,ker.shape[1]));Q[zero,:]=ker
    # Deterministic orthonormal basis from projector columns.
    P=Q@Q.T;out=[]
    for j in range(size):
        v=P[:,j].copy()
        for w in out:v-=w*np.dot(w,v)
        if np.linalg.norm(v)>1e-9:out.append(v/np.linalg.norm(v))
    return np.column_stack(out) if out else np.empty((size,0))

def A(k,l,a):
    if abs(k-l)!=1:return np.zeros((l+1,k+1))
    u=np.zeros((l+1,k+1));d=k+1
    for b in range(k+1):
        m=k/2-b;mp=m+a/2;bp=round(l/2-mp)
        if not 0<=bp<=l:continue
        if l==k+1:
            coeff=math.sqrt((k/2+a*m+1)/d)
        else:
            coeff=-a*math.sqrt(max(0,(k/2-a*m)/d))
        u[bp,b]=coeff*(d/(l+1))**.25
    return u

def corner(ks,ls,i,j):
    if any(k!=l for v,(k,l) in enumerate(zip(ks,ls)) if v not in (i,j)):return None
    if abs(ks[i]-ls[i])!=1 or abs(ks[j]-ls[j])!=1:return None
    out=sum(a*kron_all([A(k,l,a) if v==i else A(k,l,-a) if v==j else np.eye(k+1) for v,(k,l) in enumerate(zip(ks,ls))]) for a in (1,-1))
    Q=singlets(ks);R=singlets(ls)
    C=R.T@out@Q
    err=np.linalg.norm(out@Q-R@C)
    assert err<1e-9
    back=sum(a*kron_all([A(l,k,a) if v==i else A(l,k,-a) if v==j else np.eye(k+1) for v,(k,l) in enumerate(zip(ks,ls))]) for a in (1,-1))
    sign=(ls[i]-ks[i])*(ls[j]-ks[j])
    adjerr=np.linalg.norm(back.T-sign*out)
    assert adjerr<1e-9
    return C,err,adjerr

class Graph:
    def __init__(self,loops,part):
        self.loops=loops; self.n=max(max(x) for x in loops)+1
        und=sorted({tuple(sorted((x,y))) for lp in loops for x,y in zip(lp,lp[1:]+lp[:1])})
        self.edges=[(u,v) if u in part else (v,u) for u,v in und]; assert all(u in part and v not in part for u,v in self.edges)
        self.neigh=[tuple(i for i,e in enumerate(self.edges) if v in e) for v in range(self.n)]
        self.pc=[];self.pe=[]
        for lp in loops:
            signed=[]
            for u,v in zip(lp,lp[1:]+lp[:1]):
                ed=self.edges.index((u,v)) if (u,v) in self.edges else self.edges.index((v,u))
                signed.append((ed,(u,v) in self.edges))
            self.pe.append(tuple(i for i,_ in signed));cs={}
            for k,v in enumerate(lp):
                x,s=signed[k-1];y,t=signed[k];assert s!=t
                cs[v]=(self.neigh[v].index(x if s else y),self.neigh[v].index(y if s else x))
            self.pc.append(cs)
    def phys(self,K):
        out=[]
        for ks in it.product(range(K+1),repeat=len(self.edges)):
            js=[tuple(ks[e] for e in es) for es in self.neigh]
            dim=[singlets(k).shape[1] for k in js]
            for a in it.product(*[range(d) for d in dim]):out.append((ks,a))
        return out
    def wilson(self,K):
        basis=self.phys(K);W=[];signbad=0;rs=0;ar=0;badnorm=[]
        for p,cs in enumerate(self.pc):
            w=np.zeros((len(basis),len(basis)));wrong=np.zeros_like(w)
            for i,(ks,aa) in enumerate(basis):
                for j,(ls,bb) in enumerate(basis):
                    if any(abs(a-b)!=1 if e in self.pe[p] else a!=b for e,(a,b) in enumerate(zip(ks,ls))):continue
                    t=1.;phase=1j**0
                    for v,es in enumerate(self.neigh):
                        l=tuple(ls[e] for e in es);k=tuple(ks[e] for e in es)
                        if v not in cs:t*=int(aa[v]==bb[v]);continue
                        a,b=cs[v];C,r,d=corner(k,l,a,b);rs=max(rs,r);ar=max(ar,d)
                        t*=C[bb[v],aa[v]]
                        if (l[a]-k[a])*(l[b]-k[b])==-1:phase*=1j
                    assert abs(phase.imag)<1e-9
                    w[j,i]=t;wrong[j,i]=t*phase.real
                    if abs(t)>1e-9 and phase.real==-1:signbad+=1
            assert np.max(abs(w-w.T))<1e-9 and np.max(abs(wrong-wrong.T))<1e-9
            W.append(w);badnorm.append(float(np.linalg.norm(w-wrong)))
        return basis,W,dict(sign_flipped_entries=signbad,naive_hermitian_corner_difference_norms=badnorm,max_local_Gauss_residual=rs,max_adjoint_sign_residual=ar)

