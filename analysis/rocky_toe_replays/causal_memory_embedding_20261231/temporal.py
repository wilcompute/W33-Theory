"""Odd-qutrit causal stabilizer-comb census and exact temporal-memory witness."""
import numpy as np
from itertools import product,combinations
from collections import Counter,defaultdict
import json
p=3

def omega(a,b):
    a=np.asarray(a);b=np.asarray(b)
    return (np.sum(a[...,0::2]*b[...,1::2]-a[...,1::2]*b[...,0::2],axis=-1))%3
def project(v):
    v=tuple(int(x)%3 for x in v)
    if not any(v):return v
    return tuple((x*(1 if next(x for x in v if x)==1 else 2))%3 for x in v)
def span(B,n=None):
    B=np.asarray(B,dtype=int)
    if B.size==0:return [tuple([0]*n)]
    return sorted(set(tuple((np.array(c)@B%3).tolist()) for c in product(range(3),repeat=len(B))))
def rank(A):
    A=np.array(A,dtype=int)%3
    if not A.size:return 0
    i=0
    for j in range(A.shape[1]):
        x=next((x for x in range(i,len(A)) if A[x,j]),None)
        if x is None:continue
        A[[i,x]]=A[[x,i]]; A[i]=(A[i]*(1 if A[i,j]==1 else 2))%3
        for k in range(len(A)):
            if k!=i:A[k]=(A[k]-A[k,j]*A[i])%3
        i+=1
        if i==len(A):break
    return i
def prefix(L,j):
    n=len(L[0])//4
    return {w[:4*j] for w in L if not any(w[4*j:])}
def valid(L):
    n=len(L[0])//4
    for j in range(1,n+1):
        Lj=prefix(L,j)
        A={w[:4*j-4] for w in Lj if not any(w[-2:]) and not any(w[-4:-2])}
        assert A==prefix(L,j-1)
        if any(not any(w[-2:]) and any(w[-4:-2]) for w in Lj):return False
    return True
def points_lines():
    pts=[v for v in product(range(3),repeat=4) if any(v) and project(v)==v]
    lines={}
    for a,b in combinations(pts,2):
        if omega(a,b)==0:
            L=tuple(span([a,b])); lines.setdefault(L,[a,b])
    assert len(pts)==len(lines)==40
    goodpts=[a for a in pts if valid(span([a]))]
    goodlines={L:B for L,B in lines.items() if valid(L)}
    inc=Counter(a for L in goodlines for a in pts if a in L)
    assert len(goodpts)==36 and len(goodlines)==24 and Counter(inc.values())=={3:32}
    return goodpts,goodlines,dict(points=len(pts),lines=len(lines),causal_points=len(goodpts),causal_lines=len(goodlines),
       pure_clifford_channels=9*len(goodlines),point_degrees=dict(Counter(inc.values())),zero_degree_points=len(goodpts)-len(inc))
def Nt(m,x):
    if m==0:return int(x==0)
    z=(3**(2*m)-1)*3**(2*m-1)
    return z+(3**(2*m) if x==0 else 0)
def exts(k):
    return [1,4*3**(2*k+2),(3**(2*k+2)-1)*3**(2*k+1)]
def count_pair_controls():
    out=[]
    for k in [0,1,2]:
        Vs=np.array(list(product(range(3),repeat=2*k+2)),dtype=int)
        ka=Vs[:,:2*k];ia=Vs[:,2*k:]
        full=Counter()
        for i,a in enumerate(Vs):
            lam=omega(ka[i],ka);mu=omega(ia[i],ia)
            vals=lam[(lam+mu)%3==2]
            full.update(map(int,vals))
        pred=[Nt(k,x)*Nt(1,(2-x)%3) for x in range(3)]
        assert [full[x] for x in range(3)]==pred and sum(pred)==exts(k)[2]
        out.append(dict(k=k,pairs=pred,total=sum(pred),entangled=sum(pred[1:])))
    cnt=[]
    for r1,nfirst in [(0,1),(1,36),(2,24)]:
        k=2-r1
        for r2,N in enumerate(exts(k)):
            en=sum(out[k]["pairs"][1:]) if r2==2 else 0
            cnt.append(dict(r1=r1,r2=r2,rank=3**(4-r1-r2),geometries=nfirst*N,classical=nfirst*(N-en),quantum=nfirst*en,
                            character_geometries=nfirst*N*3**(r1+r2),character_quantum=nfirst*en*3**(r1+r2)))
    return dict(pair_controls=out,two_slot_rows=cnt,total=sum(x["geometries"] for x in cnt),quantum=sum(x["quantum"] for x in cnt),
                classical=sum(x["classical"] for x in cnt),total_chars=sum(x["character_geometries"] for x in cnt),
                quantum_chars=sum(x["character_quantum"] for x in cnt))
def dp(maxn=8):
    d={0:1};rows=[]
    for n in range(1,maxn+1):
        e=defaultdict(int)
        for k,v in d.items():
            for r,cnt in enumerate(exts(k)):e[k+2-r]+=v*cnt
        d=dict(e)
        dim=72*sum(81**j for j in range(n))
        rows.append(dict(n=n,affine_dimension=dim,causal_projective_points=dim//2,geometry_count=str(sum(d.values())),
                         character_count=str(sum(v*3**(2*n-k) for k,v in d.items())),
                         rank_exponent_counts={str(k):str(v) for k,v in sorted(d.items())},
                         pure_count=d[0],expected_pure=24**n))
        assert d[0]==24**n
    return rows
def pauli(a,b):
    X=np.roll(np.eye(3),a,axis=0)
    return np.exp(2j*np.pi*((a*b*2)%3)/3)*X@np.diag(np.exp(2j*np.pi*b*np.arange(3)/3))
def state(B,n):
    L=span(B,4*n); D=3**(2*n)
    R=np.zeros((D,D),complex)
    for v in L:
        W=np.array([[1.+0j]])
        for i in range(2*n):W=np.kron(W,pauli(v[2*i],v[2*i+1]))
        R+=W/D
    return R,L
def controls(pts,lines):
    rng=np.random.default_rng(13157); maxcaus=0.; maxneg=0.; maxeig=0.
    counts=Counter();maxproj=0.
    # exact sampled prefix and extension geometries, physical Choi density and t_B
    for r1 in range(3):
        for r2 in range(3):
            for _ in range(8):
                B1=[] if r1==0 else ([pts[rng.integers(len(pts))]] if r1==1 else list(list(lines.values())[rng.integers(len(lines))]))
                candidates=np.array([v for v in product(range(3),repeat=6)
                    if all(omega(v[:4],u)==0 for u in B1)])
                B=[tuple(u)+(0,0,0,0) for u in B1]
                if r2>=1:
                    a=candidates[rng.integers(len(candidates))]
                    while r2==2 and not np.any(omega(candidates,a)==1):
                        a=candidates[rng.integers(len(candidates))]
                    B.append(tuple(a)+(1,0))
                if r2==2:
                    bs=candidates[omega(candidates,a)==1] # omega(a,b)=2 cancels O form +1
                    b=bs[rng.integers(len(bs))]
                    B.append(tuple(b)+(0,1))
                R,L=state(B,2)
                assert valid(L) and len(L)==3**(r1+r2)
                R1,_=state(B1,1)
                # axes I1 O1 I2 O2 / I1 O1 I2 O2
                C=np.trace(R.reshape([3]*8),axis1=3,axis2=7).reshape(27,27)
                err=np.max(abs(C-np.kron(R1,np.eye(3)/3)))
                maxcaus=max(maxcaus,float(err));assert err<1e-11
                ev=np.linalg.eigvalsh(R)
                pred_rank=3**(4-r1-r2)
                assert np.count_nonzero(ev>1e-8)==pred_rank and min(ev)>-1e-10
                maxeig=max(maxeig,float(max(abs(ev[ev>1e-8]-1/pred_rank))))
                AA=np.array([w[:4] for w in B],dtype=int)
                GG=np.array([[omega(a,b) for b in AA] for a in AA])
                e=rank(GG)//2
                pt=R.reshape(9,9,9,9).transpose(0,3,2,1).reshape(81,81)
                neg=sum(abs(np.linalg.eigvalsh(pt)));err=abs(neg-3**e)
                maxneg=max(maxneg,float(err));assert err<1e-10
                counts[(r1,r2,e)]+=1
    return dict(rows=[[list(k),v] for k,v in sorted(counts.items())],cases=sum(counts.values()),causal_residual=maxcaus,
                negativity_residual=maxneg,eigenvalue_residual=maxeig)
def afford():
    # Exhaust full nonidentity Pauli labels at n=1,2 and test iff last output active.
    out=[]
    for n in [1,2,3]:
        # n=3 has 531440 labels; direct last condition count.
        good=0
        for w in product(range(3),repeat=4*n):
            if not any(w):continue
            j=max(i for i in range(n) if any(w[4*i:4*i+4]))
            g=any(w[4*j+2:4*j+4])
            if n<=2:assert g==valid(span([w]))
            good+=g
        assert good==72*sum(81**j for j in range(n))
        out.append(dict(n=n,affine_dimension=good,projective_points=good//2))
    return out
if __name__=='__main__':
    pts,lines,w=points_lines()
    print(json.dumps(dict(W33=w,two_slot=count_pair_controls(),tower=dp(),matrix_controls=controls(pts,lines),
      affine_controls=afford(),all_assertions_passed=True),indent=2))
