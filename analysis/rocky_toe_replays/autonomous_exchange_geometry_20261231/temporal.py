"""Exact hybrid memory cost at a selected cut of an odd-qutrit stabilizer comb."""
import numpy as np
from itertools import product
from collections import Counter,defaultdict
import json

def omega(a,b):
    a=np.asarray(a);b=np.asarray(b)
    return np.sum(a[...,0::2]*b[...,1::2]-a[...,1::2]*b[...,0::2],axis=-1)%3
def rank(A):
    A=np.array(A,dtype=int)%3
    if not A.size:return 0
    i=0
    for j in range(A.shape[1]):
        x=next((x for x in range(i,len(A)) if A[x,j]),None)
        if x is None:continue
        A[[i,x]]=A[[x,i]];A[i]=A[i]*(1 if A[i,j]==1 else 2)%3
        for k in range(len(A)):
            if k!=i:A[k]=(A[k]-A[k,j]*A[i])%3
        i+=1
        if i==len(A):break
    return i
def extend(B,vecs):
    B=list(B);d=rank(B)
    for v in vecs:
        if rank(B+[v])>d:B.append(np.array(v));d+=1
    return B
def span(B,n):
    if not len(B):return np.zeros((1,n),dtype=int)
    return np.array(list(product(range(3),repeat=len(B))))@np.array(B)%3
def census():
    total=Counter();by=[]
    for k,nprefix in [(0,24),(1,36),(2,1)]:
        C=Counter({(0,0):1}) # r2=0
        C[0,0]+=36;C[0,1]+=36*(3**(2*k)-1)
        vs=np.array(list(product(range(3),repeat=2*k+2)))
        ka=vs[:,:2*k];ia=vs[:,2*k:]
        for i,a in enumerate(ka):
            good=(omega(a,ka)+omega(ia[i],ia))%3==2
            vals=ka[good]
            lam=omega(a,vals)
            if any(a):
                r=np.where(np.any(np.all(vals[:,None,:]==(np.arange(3)[:,None]*a%3)[None,:,:],axis=-1),axis=1),1,2)
            else:r=np.any(vals,axis=1).astype(int)
            e=(lam!=0).astype(int)
            for rr,ee in zip(r,e):C[int(ee),int(rr-2*ee)]+=1
        for j,v in C.items():total[j]+=nprefix*v
        by.append(dict(k=k,prefix=nprefix,cut_costs={str(j):v for j,v in sorted(C.items())}))
    assert sum(total.values())==270745 and sum(v for (e,c),v in total.items() if e)==172368
    return dict(geometry_count=sum(total.values()),cut_costs={str(j):v for j,v in sorted(total.items())},by_prefix=by)
def paired(B,m):
    B=[np.array(x) for x in B];pairs=[]
    while True:
        ij=next(((i,j) for i,a in enumerate(B) for j,b in enumerate(B) if omega(a[:m],b[:m])),None)
        if ij is None:return pairs,B
        i,j=ij;g=B[i];h=B[j]*int(omega(g[:m],B[j][:m]))%3
        pairs.append((g,h))
        B=[(w-int(omega(w[:m],h[:m]))*g+int(omega(w[:m],g[:m]))*h)%3 for k,w in enumerate(B) if k not in (i,j)]
def normal(B,m,n):
    pairs,left=paired(B,m)
    LL=span(left,n)
    LA=extend([], [w for w in LL if not any(w[m:])])
    LB=extend([], [w for w in LL if not any(w[:m])])
    cross=extend(LA+LB,left)[len(LA)+len(LB):]
    e=len(pairs);c=len(cross)
    assert 2*e+c+len(LA)+len(LB)==len(B)
    assert rank([w[:m] for w in LA+cross])==len(LA)+c
    assert rank([w[m:] for w in LB+cross])==len(LB)+c
    return pairs,LA,LB,cross
def choose_basis(n,pairs,zs):
    Vs=np.array(list(product(range(3),repeat=n)),dtype=int)
    pairs=list(pairs);zs=list(zs)
    # fixed Bell pairs then fixed classical and local Zs, then free pairs.
    for i,z in enumerate(zs):
        mask=np.ones(len(Vs),bool)
        for a,b in pairs:mask&=(omega(Vs,a)==0)&(omega(Vs,b)==0)
        for j,w in enumerate(zs):mask&=(omega(Vs,w)==int(i==j))
        a=Vs[np.flatnonzero(mask)[0]]
        pairs.append((a,z))
    while len(pairs)<n//2:
        mask=np.any(Vs,axis=1)
        for a,b in pairs:mask&=(omega(Vs,a)==0)&(omega(Vs,b)==0)
        a=Vs[np.flatnonzero(mask)[0]]
        mask2=mask&(omega(a,Vs)==1)
        b=Vs[np.flatnonzero(mask2)[0]]
        pairs.append((a,b))
    for i,(a,b) in enumerate(pairs):
        for j,(c,d) in enumerate(pairs):
            assert omega(a,c)==omega(b,d)==0 and omega(a,d)==int(i==j)
    return pairs
def monomial(v):
    n=len(v)//2;words=np.array(list(product(range(3),repeat=n)))
    a=np.asarray(v)[0::2];b=np.asarray(v)[1::2]
    out=(words+a)%3
    idx=out@np.array([3**j for j in reversed(range(n))])
    phases=np.exp(2j*np.pi*((words@b+2*(a@b))%3)/3)
    return idx,phases
def W(v):
    ix,ph=monomial(v);M=np.zeros((len(ix),len(ix)),complex);M[ix,np.arange(len(ix))]=ph
    return M
def unitary(pairs):
    n=len(pairs);D=3**n;P=np.eye(D,dtype=complex)
    X=[]
    for a,b in pairs:
        X.append(W(a));Z=W(b);P=P@(np.eye(D)+Z+Z@Z)/3
    maxcol=np.argmax(np.linalg.norm(P,axis=0));v=P[:,maxcol];v/=np.linalg.norm(v)
    U=[]
    for x in product(range(3),repeat=n):
        w=v.copy()
        for i,j in enumerate(x):
            for _ in range(j):w=X[i]@w
        U.append(w)
    U=np.array(U).T;assert np.max(abs(U.conj().T@U-np.eye(D)))<1e-10
    return U
def state(B,n):
    D=3**(n//2);R=np.zeros((D,D),complex)
    for v in span(B,n):
        i,ph=monomial(v);R[i,np.arange(D)]+=ph/D
    return R
def ptr_last(R,d,ntrace=1):
    # trace over last qutrit(s), leading virtual memory dimension d may be >3
    for _ in range(ntrace):
        k=R.shape[0]//3;R=np.trace(R.reshape(k,3,k,3),axis1=1,axis2=3)
    return R
def causal_suffix(S,dm,t):
    err=0.
    for j in range(t,0,-1):
        S1=ptr_last(S,dm,1);S0=ptr_last(S1,dm,1)
        err=max(err,float(np.max(abs(S1-np.kron(S0,np.eye(3)/3)))))
        S=S0
    err=max(err,float(np.max(abs(S-np.eye(dm)/dm))))
    return err
def sample_comb(n,rng,incs):
    B=[]
    for j,r in enumerate(incs):
        Vs=np.array([v for v in product(range(3),repeat=4*j+2)
                     if all(omega(v[:4*j],w)==0 for w in B)])
        B=[np.r_[w,[0,0,0,0]][:4*(j+1)] for w in B]
        if r>=1:
            a=Vs[rng.integers(len(Vs))]
            while r==2 and not np.any(omega(Vs,a)==1):a=Vs[rng.integers(len(Vs))]
            B.append(np.r_[a,[1,0]])
        if r==2:
            bs=Vs[omega(Vs,a)==1];b=bs[rng.integers(len(bs))];B.append(np.r_[b,[0,1]])
    return B
def explicit(B,n,j):
    m=4*j;pairs,LA,LB,cross=normal(B,m,4*n)
    e,c=len(pairs),len(cross)
    pa=[(g[:m],h[:m]) for g,h in pairs]
    z=[w[:m] for w in cross+LA]
    u=unitary(choose_basis(m,pa,z))
    da,db=3**(2*j),3**(2*(n-j));dm,dc=3**e,3**c
    dl=3**len(LA);df=da//(dm*dc*dl)
    R=state(B,4*n)
    # local Clifford transform of prefix
    J=np.einsum('ia,ibjc,jd->abdc',u.conj(),R.reshape(da,db,da,db),u,optimize=True).reshape(da*db,da*db)
    # reshape axes q,c,local,free,B twice.
    Jt=J.reshape(dm,dc,dl,df,db,dm,dc,dl,df,db)
    Jrec=np.zeros_like(Jt);suffixerr=0.;masserr=0
    # A_C labels measured; only local +1 support; free maximally mixed.
    for a in range(dc):
        # project and trace A_rest, keeping A_Q virtual memory input.
        S=sum(Jt[:,a,0,f,:,:,a,0,f,:] for f in range(df)).reshape(dm*db,dm*db)
        mass=float(np.trace(S).real);masserr=max(masserr,abs(mass-1/dc))
        S=S/mass
        suffixerr=max(suffixerr,causal_suffix(S,dm,n-j))
        for f in range(df):
            Jrec[:,a,0,f,:,:,a,0,f,:]=S.reshape(dm,db,dm,db)/(dc*df)
    recerr=float(np.max(abs(Jrec-Jt)))
    assert suffixerr<1e-10 and recerr<1e-10 and masserr<1e-10
    assert e==(len(pairs)) and c>=0
    return dict(n=n,cut=j,rank=len(B),e=e,c=c,quantum_min=dm,classical_min_at_qmin=dc,
                reconstruction=recerr,suffix_causal=suffixerr,probability=masserr)
def controls():
    rng=np.random.default_rng(13158);out=[]
    for inc in product(range(3),repeat=2):
        for a in range(4):
            B=sample_comb(2,rng,inc);out.append(explicit(B,2,1))
    for inc in [(0,1,2),(1,2,2),(0,2,2),(1,1,2),(0,0,2)]:
        B=sample_comb(3,rng,inc)
        for j in [1,2]:out.append(explicit(B,3,j))
    return dict(cases=out,max_reconstruction=max(x["reconstruction"] for x in out),max_suffix_causal=max(x["suffix_causal"] for x in out),
                max_probability_error=max(x["probability"] for x in out))
if __name__=='__main__':
    print(json.dumps(dict(census=census(),controls=controls(),all_assertions_passed=True),indent=2))
