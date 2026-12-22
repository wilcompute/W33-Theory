"""Goncharova/Witt pentagonal ground spaces via integer Chevalley-Eilenberg homology."""
import itertools, json
from functools import lru_cache
from collections import defaultdict
import numpy as np
import sympy as sp
@lru_cache(None)
def parts(w, lo=1):
    if w==0:return ((),)
    return tuple((i,)+p for i in range(lo,w+1) for p in parts(w-i,i+1))
def coeff(i,j,alg):
    if alg=='witt':return j-i
    if alg=='m0':return int(i==1)
    return int(i==1 or i==2 and j>=3)
def diff(p,alg):
    r=defaultdict(int)
    for a,b in itertools.combinations(range(len(p)),2):
        i,j=p[a],p[b];k=i+j;c=coeff(i,j,alg)
        if not c or k in p:continue
        t=list(p[:a]+p[a+1:b]+p[b+1:]);sgn=(-1)**(a+b+sum(x<k for x in t))
        t.append(k);r[tuple(sorted(t))]+=sgn*c
    return {k:v for k,v in r.items() if v}
def rank(cols,P):
    piv={}
    for c in cols:
        r={k:v%P for k,v in c.items() if v%P}
        while r:
            p=min(r);a=r[p]
            if p not in piv:
                s=pow(a,-1,P);piv[p]={k:v*s%P for k,v in r.items()};break
            for k,v in piv[p].items():
                z=(r.get(k,0)-a*v)%P
                if z:r[k]=z
                else:r.pop(k,None)
    return len(piv)
def matrices(w,alg):
    by=defaultdict(list)
    for p in parts(w):by[len(p)].append(p)
    dim=[len(by[i]) for i in range(max(by)+1)]
    D=[None]*len(dim)
    cols=[[] for _ in dim]
    for k in range(1,len(dim)):
        idx={p:i for i,p in enumerate(by[k-1])}
        cols[k]=[{idx[q]:v for q,v in diff(p,alg).items()} for p in by[k]]
    return by,dim,cols
P=1000003; scans={}; nil=0; exact_rank_checks=0; spec=[]
for alg,W in [('witt',48),('m0',30),('m2',30)]:
    result=[]
    for w in range(W+1):
        by,dim,cols=matrices(w,alg)
        for p in parts(w):
            r=defaultdict(int)
            for q,c in diff(p,alg).items():
                for z,v in diff(q,alg).items():r[z]+=c*v
            assert all(v==0 for v in r.values()),(alg,w,p,r)
            nil+=1
        ranks=[rank(c,P) for c in cols]+[0]
        # A second large prime ensures rank lower bounds; for Witt known cohomology
        # and exact chain condition bound sum of ranks from above, hence ranks exact.
        ranks2=[rank(c,1000033) for c in cols]+[0];assert ranks==ranks2
        H=[d-ranks[k]-ranks[k+1] for k,d in enumerate(dim)]
        if alg=='witt':
            target=[int((k==0 and w==0) or (k>0 and w in (k*(3*k-1)//2,k*(3*k+1)//2))) for k in range(len(dim))]
            assert H==target,(w,H,target)
            exact_rank_checks+=len(dim)
        elif w<=20: # exact rational independent rank for sparse alternatives at low weights
            for k in range(1,len(dim)):
                if dim[k]*dim[k-1]:
                    mat=sp.zeros(dim[k-1],dim[k])
                    for j,c in enumerate(cols[k]):
                        for i,v in c.items():mat[i,j]=v
                    assert mat.rank()==ranks[k]
                    exact_rank_checks+=1
        result.append({'weight':w,'dimension':sum(dim),'homology':H})
        if alg=='witt' and w in (0,2,4,6,8,12,16,20,22,26,30,35,40,44,48):
            M=[np.zeros((dim[k-1],dim[k])) if k else np.zeros((0,dim[k])) for k in range(len(dim))]
            for k in range(1,len(dim)):
                for j,c in enumerate(cols[k]):
                    for i,v in c.items():M[k][i,j]=v
            vals=[]; harmonic=[]
            for k,d in enumerate(dim):
                if not d:continue
                L=M[k].T@M[k]
                if k+1<len(dim):L+=M[k+1]@M[k+1].T
                eig,V=np.linalg.eigh(L)
                assert sum(eig<1e-7)==H[k]
                vals+=list(eig[eig>1e-7])
                if H[k]:
                    vec=V[:,0];prob=vec**2
                    harmonic.append({'degree':k,'nonzero_terms':int(sum(abs(vec)>1e-8)),'max_basis_probability':float(max(prob))})
                    if w<=12:
                        ker=sp.Matrix(L.astype(int)).nullspace();assert len(ker)==1
                        v=ker[0];v=v*sp.ilcm(*[x.q for x in v]) if len(v)>1 else v
                        harmonic[-1]['integer_vector']=[(p,int(z)) for p,z in zip(by[k],v) if z]
            spec.append({'weight':w,'gap':float(min(vals)) if vals else None,'harmonic':harmonic})
    scans[alg]=result
print(json.dumps({'exact_nilpotence_states':nil,'rank_certificates':exact_rank_checks,'scans':scans,'Witt_spectra':spec},indent=2))
