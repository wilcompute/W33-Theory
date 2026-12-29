"""Native three-share code: exact Wigner/partial-transpose equivalence."""
import numpy as np,itertools,json,math
rng=np.random.default_rng(629)
def group(ds):
    g=np.array(list(itertools.product(*[range(d) for d in ds])))
    index={tuple(x):i for i,x in enumerate(g)}
    add=np.array([[index[tuple((x+y)%ds)] for y in g] for x in g])
    sub=np.array([[index[tuple((x-y)%ds)] for y in g] for x in g])
    half=np.array([index[tuple((x*((np.array(ds)+1)//2))%ds)] for x in g])
    chars=np.exp(2j*np.pi*(g/np.array(ds))@g.T)
    return g,add,sub,half,chars
def wigner(rho,ad,sub,half,ch):
    n=len(rho)
    return (rho[ad[:,half],sub[:,half]]@ch.T/n).real
def pair(rho,ad,sub):
    n=len(rho);out=np.zeros((n*n,n*n),complex)
    for a in range(n):
        ix=ad[a]*n+sub[a] # [a+j,a-j]
        out[np.ix_(ix,ix)]+=rho/n
    return out
def pt(r,n):return r.reshape(n,n,n,n).transpose(0,3,2,1).reshape(n*n,n*n)
def pure(x):return np.outer(x,x.conj())
def tests(ds):
    g,ad,su,ha,ch=group(ds);n=len(g)
    rr=[]
    for case in range(9):
        if case==0:r=np.eye(n)/n
        else:
            A=rng.normal(size=(n,1 if case<5 else 3))+1j*rng.normal(size=(n,1 if case<5 else 3))
            r=A@A.conj().T;r/=r.trace()
        W=wigner(r,ad,su,ha,ch);R=pair(r,ad,su);T=pt(R,n)
        eig=np.linalg.eigvalsh(T);e=np.max(abs(np.sort(W.ravel())-eig))
        assert e<1e-12 and abs(W.sum()-1)<1e-12
        assert np.max(abs(np.trace(R.reshape(n,n,n,n),axis1=1,axis2=3)-np.eye(n)/n))<1e-12
        # Spectrum, and native pair Bell-vector eigenvectors / weights
        maxres=0
        for s,z in itertools.product(range(n),repeat=2):
            b=np.zeros(n*n,complex);i=np.arange(n);b[i*n+su[i,s]]=ch[z,i].conj()/np.sqrt(n)
            maxres=max(maxres,np.max(abs(T@b-W[ha[s],z]*b)))
        assert maxres<1e-12
        rr.append(dict(case=case,spectralError=float(e),bellEigenError=float(maxres),mana=float(np.log(np.sum(abs(W)))),negativity=float((np.sum(abs(W))-1)/2)))
    return dict(group=ds,dimension=n,rows=rr)
def enumerate_stabilizers(ds):
    g,ad,su,ha,ch=group(ds);n=len(g)
    # actual subgroup BFS; count symmetric bicharacters by enumerating homomorphism generator images
    subs={frozenset([0])};pending=list(subs)
    while pending:
      H=pending.pop()
      for x in range(n):
        if x in H:continue
        K=set(H);old=set(H)
        while True:
            K.update(ad[list(K),x]); 
            if K==old:break
            old=set(K)
        K=frozenset(K)
        if K not in subs:subs.add(K);pending.append(K)
    counts=[];state_count=0;seen=set();maxneg=0
    for H in subs:
        H=sorted(H);h=len(H)
        # greedily choose independent invariant factors by testing direct product representation.
        ords={x:next(t for t in range(1,n+1) if tuple((g[x]*t)%ds)==tuple(g[0])) for x in H}
        gens=[];coords={0:()}
        while len(coords)<h:
            candidates=[]
            for x in H:
                if x in coords:continue
                cyclic=[];y=x
                while y!=0:
                    cyclic.append(y);y=ad[y,x]
                if all(y not in coords for y in cyclic):candidates.append(x)
            x=max(candidates,key=lambda x:ords[x]);o=ords[x]
            d={}
            for y,c in coords.items():
                a=0
                for k in range(o):
                    v=ad[y,a]
                    if v in d:break
                    d[v]=c+(k,);a=ad[a,x]
            assert len(d)==len(coords)*o,(ds,H,gens,x)
            coords=d;gens.append(o)
        # choose symmetric bicharacter roots of order gcd of cycle sizes
        pairs=[(i,j,math.gcd(a,b)) for i,a in enumerate(gens) for j,b in enumerate(gens) if i<=j]
        nquad=math.prod(q for i,j,q in pairs);counts.append([h,nquad]);state_count+=n*nquad
        for qs in itertools.product(*[range(q) for _,_,q in pairs]):
            # q(x) = B(x/2,x/2); use standard symmetric quadratic form with factor 2 cross terms.
            phase={x:sum(v*(c[i]*c[j])*(1 if i==j else 2)/q for (i,j,q),v in zip(pairs,qs)) for x,c in coords.items()}
            for chs in itertools.product(*[range(q) for q in gens]):
                a=np.array([np.exp(2j*np.pi*(phase[x]+sum(v*k/q for v,k,q in zip(chs,coords[x],gens)))) for x in H])/np.sqrt(h)
                for x0 in sorted({min(ad[y,H]) for y in range(n)}):
                    psi=np.zeros(n,complex);psi[ad[x0,H]]=a
                    psi/=psi[np.flatnonzero(abs(psi)>1e-10)[0]]*np.sqrt(h)
                    key=tuple(np.round(np.r_[psi.real,psi.imag],9));assert key not in seen;seen.add(key)
                    W=wigner(pure(psi),ad,su,ha,ch);maxneg=max(maxneg,max(0,-W.min()));assert W.min()>-1e-10
    assert state_count==len(seen)
    return dict(group=ds,subgroups=len(subs),positivePureStates=state_count,subgroupSizeAndBicharacters=sorted(counts),maxNegativeRoundoff=float(maxneg))
def magic():
    ds=[3];g,ad,su,ha,ch=group(ds);z=np.exp(2j*np.pi/9);psi=np.array([1,z,z.conj()])/np.sqrt(3);rho=pure(psi)
    W=wigner(rho,ad,su,ha,ch);q=1/(1-9*W.min())
    r=(1-q)*np.eye(3)/3+q*rho
    return dict(wigner=W.tolist(),mana=float(np.log(np.abs(W).sum())),negativity=float((np.abs(W).sum()-1)/2),depolarizingRetentionThreshold=float(q),thresholdPTMin=float(np.linalg.eigvalsh(pt(pair(r,ad,su),3)).min()))
if __name__=='__main__':
 print(json.dumps(dict(spectra=[tests(d) for d in ([3],[5],[9],[3,3],[15],[3,9])],positive=[enumerate_stabilizers(d) for d in ([3],[5],[9],[3,3],[27],[3,9],[3,3,3])],magic=magic()),indent=2))
