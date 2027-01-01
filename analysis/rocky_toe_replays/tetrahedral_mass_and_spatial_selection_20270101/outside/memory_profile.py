"""Uniform causal stabilizer memory profiles; exact finite-field sampling."""
import random,math,itertools as it,json
from collections import Counter
from fractions import Fraction
from pathlib import Path
import numpy as np

def echelon(A,q):
    A=np.array(A,dtype=np.int64).copy()%q
    rows,cols=A.shape
    k=0;p=[]
    for j in range(cols):
        i=np.flatnonzero(A[k:,j])
        if not len(i):continue
        i=int(i[0])+k
        A[[k,i]]=A[[i,k]]
        A[k]=(A[k]*pow(int(A[k,j]),-1,q))%q
        f=A[:,j].copy();f[k]=0
        A=(A-f[:,None]*A[k])%q
        p.append(j);k+=1
        if k==rows:break
    return A[:k],p

def rank(A,q):
    return len(echelon(A,q)[1])

def null(A,q):
    A,p=echelon(A,q)
    d=A.shape[1];free=[j for j in range(d)if j not in p]
    R=np.zeros((len(free),d),dtype=np.int64)
    for i,j in enumerate(free):
        R[i,j]=1
        R[i,p]=(-A[:,j])%q
    return R

def sj(A):
    # rows A times J; <a,b>=sum x_a z_b-z_a x_b
    z=np.empty_like(A)
    z[...,::2]=-A[...,1::2]
    z[...,1::2]=A[...,::2]
    return z

def gram(A,B,q):
    return (sj(A)@B.T)%q

def extend_weights(j,k,q):
    D=4*j-2*k+2
    return (1,(q+1)*q**D,(q**D-1)*q**(D-1))

def suffix(n,q,signed=False):
    C=[{} for _ in range(n+1)]
    C[n]={k:(q**k if signed else 1) for k in range(2*n+1)}
    for j in range(n-1,-1,-1):
        C[j]={k:sum(w*C[j+1][k+r] for r,w in enumerate(extend_weights(j,k,q)))for k in range(2*j+1)}
    return C

def sample_path(n,q,rng,C):
    k=0;path=[]
    for j in range(n):
        w=[w*C[j+1][k+r]for r,w in enumerate(extend_weights(j,k,q))]
        x=rng.randrange(sum(w))
        r=next(i for i in range(3)if x<sum(w[:i+1]))
        path.append(r);k+=r
    return path

def support(path,q,rng):
    S=np.zeros((0,0),dtype=np.int64)
    for j,r in enumerate(path):
        old=np.pad(S,((0,0),(0,2)))
        V=null(sj(old),q)
        old=np.pad(S,((0,0),(0,4)))
        def sample():
            a=np.array([rng.randrange(q)for _ in V],dtype=np.int64)
            return (a@V)%q
        if r==1:
            rays=[(1,a) for a in range(q)]+[(0,1)]
            a=np.r_[sample(),rays[rng.randrange(q+1)]]
            S=np.vstack((old,a))
        elif r==2:
            while True:
                a,b=sample(),sample()
                if int(sj(a)@b)%q==q-1:break
            S=np.vstack((old,np.r_[a,1,0],np.r_[b,0,1]))
        else:S=old
    assert rank(S,q)==len(S) and np.all(gram(S,S,q)==0)
    # Independent direct causal cut check: rows surviving trace of future slots
    # must have rank equal prefix k; surviving last B of prefix must not add A.
    k=0
    for j,r in enumerate(path,1):
        k+=r
        assert len(S)-rank(S[:,4*j:],q)==k
        # delete prefix last output plus all future; no new generator on prefix input
        assert len(S)-rank(S[:,4*j-2:],q)==k-r
    return S

def profile(S,path,q):
    k=len(S);kL=0;ans=[]
    for j,r in enumerate(path,1):
        kL+=r
        P=S[:,:4*j]
        t=rank(P,q)-kL
        a=rank(gram(P,P,q),q)
        assert a%2==0 and t>=a
        ans.append((a//2,t-a))
    return ans

def gauss(n,k,q):
    if k<0 or k>n:return 0
    x=Fraction(1)
    for i in range(k):x*=Fraction(q**(n-i)-1,q**(k-i)-1)
    assert x.denominator==1
    return x.numerator

def iso(n,k,q):
    x=Fraction(1)
    for i in range(k):x*=Fraction(q**(2*n-i)-q**i,q**k-q**i)
    assert x.denominator==1
    return x.numerator

def fixed_budget(q,m,n):
    # all normalized stabilizer-projector states on 2(m+1) qudits
    h=2*(m+1);A=sum(q**k*iso(h,k,q)for k in range(h+1))
    T=suffix(n,q,False)[0][0]
    return dict(local_signed_upper=str(A),log_q_fraction_bound=min(0.0,n*math.log(A,q)-math.log(T,q)))

def radical_count(d,t,c,q):
    """Uniform t-space in symplectic Fq^d, exact pairing radical dimension c."""
    if not(0<=c<=min(t,d-t)) or (t-c)%2:return 0
    e=(t-c)//2;h=(d-2*c)//2
    if e>h:return 0
    # choose radical then nondegenerate 2e subspace in quotient R^perp/R
    # |Sp(2h)|/(|Sp(2e)| |Sp(2h-2e)|)=q^(2e(h-e))*gauss_{q²}(h,e)
    return iso(d//2,c,q)*q**(2*e*(h-e))*gauss(h,e,q*q)

def exact_controls(q):
    tests=[]
    for d in range(2,14,2):
        for t in range(d+1):
            vals=[radical_count(d,t,c,q)for c in range(d+1)]
            assert sum(vals)==gauss(d,t,q)
            tests.append(dict(d=d,t=t,nonzero=[c for c,v in enumerate(vals)if v],total=str(sum(vals))))
    # exhaustive rank-two subspaces in F_q^4 using independent RREF enumeration
    hist=Counter()
    for piv in it.combinations(range(4),2):
        vars=[(i,j)for i in range(2)for j in range(piv[i]+1,4)if j not in piv]
        for v in it.product(range(q),repeat=len(vars)):
            A=np.zeros((2,4),dtype=np.int64);A[0,piv[0]]=1;A[1,piv[1]]=1
            for (i,j),a in zip(vars,v):A[i,j]=a
            hist[2-rank(gram(A,A,q),q)]+=1
    assert all(hist[c]==radical_count(4,2,c,q) for c in hist)
    return dict(subspace_partition_checks=tests,d4_rank2_census=dict(hist))

def audit_samples(q,depth,count,signed,seed):
    rng=random.Random(seed);C=suffix(depth,q,signed)
    summary=Counter();ranks=Counter();rr=Counter()
    med=Counter();mean_e=np.zeros(depth,dtype=np.int64);mean_t=np.zeros(depth,dtype=np.int64)
    maxcur=0;checks=0
    for _ in range(count):
        path=sample_path(depth,q,rng,C)
        S=support(path,q,rng)
        p=profile(S,path,q)
        # predictive algebra commutant centralizes full S at each cut and has exact quotient dimension
        # Test all cuts of small examples, two deterministic cuts of large examples.
        for j in (range(1,depth) if depth<=6 else {max(1,depth//4),max(1,depth//2)}):
            P=S[:,:4*j];L=null(sj(P),q)
            assert np.all(gram(P,L,q)==0)
            e,c=p[j-1]
            kL=sum(path[:j]);q_dim=4*j-2*kL
            assert len(L)-kL==q_dim-2*e-c
            checks+=1
        e=max(x[0]for x in p);m=max(sum(x)for x in p)
        summary[e,m]+=1;ranks[len(S)]+=1;rr[max(x[1]for x in p)]+=1
        med[p[max(0,depth//2-1)]]+=1
        mean_e+=np.array([x[0]for x in p]);mean_t+=np.array([sum(x)for x in p])
        maxcur=max(maxcur,max((sum(x)for x in p),default=0))
    keys=lambda C:[[list(k)if isinstance(k,tuple)else k,v]for k,v in sorted(C.items())]
    return dict(q=q,depth=depth,uniform_signed=signed,samples=count,peak_coherent_total=keys(summary),rank=keys(ranks),max_classical_radical=keys(rr),
                middle=keys(med),coherent_profile_sum=mean_e.tolist(),total_profile_sum=mean_t.tolist(),
                exact_cut_commutant_checks=checks,log_q_count=math.log(C[0][0],q))

def main():
    out=dict(exact={str(q):exact_controls(q) for q in (3,5,7)},budget=[
        dict(q=3,m=m,n=n,**fixed_budget(3,m,n)) for n in (10,20,50,100)for m in (0,1,2)])
    samples=[]
    for j,(q,n,count,s) in enumerate([(3,2,240,False),(3,3,100,False),(3,6,80,False),(3,12,48,False),
                                     (3,24,24,False),(3,40,12,False),(3,12,36,True),(5,10,32,False),(7,10,24,False)]):
        r=audit_samples(q,n,count,s,7341+j);samples.append(r);print(q,n,s,r['peak_coherent_total'],flush=True)
    out['samples']=samples
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS causal profiles and finite subspace moment audits')
if __name__=='__main__':main()
