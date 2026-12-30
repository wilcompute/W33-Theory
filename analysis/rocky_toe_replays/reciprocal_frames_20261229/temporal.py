"""Standalone verifier for temporal H27 memory width and Schmidt witness."""
import itertools, json, math
import numpy as np

def rank3(a):
    a=np.asarray(a,dtype=np.int64).copy()%3
    r=0
    for j in range(a.shape[1]):
        nz=np.flatnonzero(a[r:,j])
        if not len(nz): continue
        k=r+int(nz[0])
        a[[r,k]]=a[[k,r]]; a[r]=a[r]*int(a[r,j])%3
        for i in range(r+1,len(a)):
            a[i]=(a[i]-a[i,j]*a[r])%3
        r+=1
        if r==len(a): break
    return r

def kernel3(a):
    a=np.asarray(a,dtype=np.int64).copy()%3
    r=0; piv=[]
    for j in range(a.shape[1]):
        nz=np.flatnonzero(a[r:,j])
        if not len(nz): continue
        k=r+int(nz[0]); a[[r,k]]=a[[k,r]]
        a[r]=a[r]*int(a[r,j])%3
        for i in range(len(a)):
            if i!=r: a[i]=(a[i]-a[i,j]*a[r])%3
        piv.append(j); r+=1
        if r==len(a): break
    out=[]
    for j in range(a.shape[1]):
        if j in piv: continue
        x=np.zeros(a.shape[1],dtype=np.int64); x[j]=1
        for i,p in enumerate(piv): x[p]=-a[i,j]%3
        out.append(x)
    return np.asarray(out,dtype=np.int64)

def code(h):
    n=3**h; D=(n+1)//2
    idx=1; j=np.eye(D,dtype=np.int64)[0]
    def recur(depth,x):
        nonlocal idx
        if depth==0: return [x]
        a=np.eye(D,dtype=np.int64)[idx]; idx+=1
        return sum((recur(depth-1,(a+i*x)%3) for i in range(3)),[])
    result=np.stack([j]+recur(h,j))
    assert idx==D
    return result

def cut_cost(h,mask):
    # e0 = mincut with external root on complement, e1 vice versa.
    if h==0:
        b=int(mask&1); return b,1-b,b
    n=3**(h-1); alln=(1<<n)-1
    child=[cut_cost(h-1,(mask>>(i*n))&alln) for i in range(3)]
    A=sum(x[0] for x in child); B=sum(x[1] for x in child)
    e0=min(A,1+B); e1=min(1+A,B)
    b=int(sum(x[2] for x in child)>=2)
    assert e1-e0==1-2*b
    return e0,e1,b

def cut_kernel(h,mask):
    # dimension of the solution space when selected leaves vanish and
    # whether input is forced to vanish.
    if h==0: return 1-int(mask&1),int(mask&1)
    n=3**(h-1); alln=(1<<n)-1
    child=[cut_kernel(h-1,(mask>>(i*n))&alln) for i in range(3)]
    s=sum(x[1] for x in child)
    d=2-min(2,s)+sum(x[0]-1+x[1] for x in child)
    return d,int(s>=2)

def balanced_digits(v):
    out=[]
    while v:
        r=v%3
        if r==2: r=-1
        out.append(r); v=(v-r)//3
    return out

def verify_subset(h,C,m):
    n=3**h; D=C.shape[1]
    left=[0]+[i+1 for i in range(n) if m>>i&1]
    right=[i+1 for i in range(n) if not (m>>i&1)]
    k=rank3(C[left])+rank3(C[right])-D
    d,b=cut_kernel(h,m); dt,bt=cut_kernel(h,((1<<n)-1)^m)
    e0,e1,bc=cut_cost(h,m)
    assert k==D-d-dt+1-b==e1 and b==bc==1-bt
    return k

def exact_stream(h):
    n=3**h
    vals=[cut_cost(h,(1<<k)-1)[1] for k in range(n+1)]
    vals0=[cut_cost(h,(1<<k)-1)[0] for k in range(n+1)]
    assert max(vals)==max(vals0)==h+1
    k=(n-1)//2; assert vals[k]==h+1
    digits=balanced_digits(n-k)
    assert digits==[-1]*h+[1]
    return dict(level=h,emitted=n,distance=2**h,optimal_memory_qutrits=h+1,
                memory_dimension=3**(h+1),balanced_cut=k,balanced_digits=digits,
                DFS_profile=vals)

def full_enc_verify(h):
    # Matrix description of the explicit recursive encoder: each expansion
    # consumes a logical register j, prepares a fresh a in a uniform state,
    # and uses the invertible routing (a,j)->(a+j,a+2j) after emitting a.
    C=code(h); n=3**h; D=C.shape[1]
    assert rank3(C)==D
    # The dual Z stabilizer set, and exact checks for CSS projector.
    H=kernel3(C.T)
    assert H.shape==(D,n+1) and not np.any(H@C%3)
    # Full codeword enumeration for level 1,2 (243 terms max).
    labels=np.array(list(itertools.product(range(3),repeat=D)))
    words=labels@C.T%3
    assert len(np.unique(words,axis=0))==3**D
    # all commuting stabilizer generators support and eigenvalue identities
    for i in range(D):
        assert set(map(tuple,(words+C[:,i])%3))==set(map(tuple,words))
    assert not np.any(words@H.T%3)
    return dict(level=h,codewords=len(words),CSS_X=D,CSS_Z=D,checks=2*D)

def main():
    rng=np.random.default_rng(290129)
    profiles=[exact_stream(h) for h in range(7)]
    # All literal subsets at levels 0,1,2; independently random rank audit at
    # levels 3,4 and all balanced sizes in the small full enumerations.
    audits=[]
    for h in range(5):
        C=code(h); n=3**h; k=(n-1)//2
        masks=(list(range(1<<n)) if h<=2 else
               [sum(1<<int(i) for i in rng.choice(n,size=int(nsel),replace=False))
                for nsel in list(rng.integers(0,n+1,size=100))+[k]*100])
        balanced=[]
        for mask in masks:
            q=verify_subset(h,C,mask)
            if mask.bit_count()==k: balanced.append(q)
        assert balanced and min(balanced)>=h+1
        audits.append(dict(level=h,checked=len(masks),balanced_checked=len(balanced),
                           minimum_balanced_seen=min(balanced)))
    # Explicit factorization of native streaming steps via Clifford permutation:
    # rows a,j first copied as a into output; memory then two children b,c.
    inv=[]
    for a,j in itertools.product(range(3),repeat=2):
        b=(a+j)%3;c=(a+2*j)%3
        assert (2*b-c)%3==a and (c-b)%3==j
        inv.append([a,j,b,c])
    # Verify flat Schmidt spectrum numerically at level 1 and 2, balanced cut.
    spectra=[]
    for h in (1,2):
        C=code(h);n=3**h;D=C.shape[1];k=(n-1)//2
        r=3**(h+1); state=np.zeros((3**(k+1),3**(n-k)))
        for t in itertools.product(range(3),repeat=D):
            w=C@np.array(t)%3
            l=int(''.join(map(str,w[:k+1])),3)
            rr=int(''.join(map(str,w[k+1:])),3)
            state[l,rr]=3**(-D/2)
        s=np.linalg.svd(state,compute_uv=False)
        assert np.count_nonzero(s>1e-9)==r
        assert np.max(abs(s[:r]**2-1/r))<1e-12
        # Explicit rank-M truncations saturate fidelity bound M/r.
        for M in (1,3,r):
            assert abs(np.sum(s[:M]**2)-M/r)<1e-12
        spectra.append(dict(level=h,Schmidt_rank=r,nonzero_squared=1/r,
                            max_residual=float(np.max(abs(s[:r]**2-1/r)))))
    # Compact profile certificates; maximum and locations suffice for replay.
    for row in profiles:
        row['DFS_profile_max']=max(row['DFS_profile'])
        row['DFS_profile_balanced']=row['DFS_profile'][row['balanced_cut']]
        if row['level']>3: del row['DFS_profile']
    enc=[full_enc_verify(h) for h in (1,2)]
    print(json.dumps(dict(profiles=profiles,rank_audits=audits,encoder=enc,
                          local_routing=inv,Schmidt_spectra=spectra,
                          fidelity_bound_missing_one_qutrit=1/3,
                          witness_sample_bound_5percent_error_gap_1over3=
                          math.ceil(2*math.log(40)/(1/3)**2)),indent=2))

if __name__=='__main__': main()
