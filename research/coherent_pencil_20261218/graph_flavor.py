"""Independent reconstruction from anonymous edges with NumPy only. Row convention."""
import itertools,json,numpy as np
from collections import Counter
def kernel(F):
    # Columns of F impose constraints on real coefficients. Primitive integer rows.
    F=F.reshape(len(F),-1)
    F=np.c_[F.real,F.imag]
    assert np.equal(F,F.round()).all()
    M=np.eye(len(F),dtype=np.int64)
    for r in F.astype(np.int64).T:
        if not r.any():continue
        w=M@r
        if not w.any():continue
        i=np.flatnonzero(w)[0]
        assert int(abs(M).max())*int(abs(w).max())<2**50
        M=np.delete(w[i]*M-w[:,None]*M[i],i,axis=0)
        if not len(M):break
        M//=np.gcd.reduce(abs(M),axis=1)[:,None]
    assert not (M@F).any()
    return M
def sub(A,F):
    return np.einsum('ij,jkl->ikl',kernel(F),A)
def support(A):
    n=len(A);I=np.eye(n,dtype=np.int64)
    vals=np.linalg.eigvalsh(A)
    assert np.allclose(vals,vals.round())
    roots=sorted(set(map(int,vals.round())))
    assert len(roots)==7
    # Spectral rule: positive modes with quarter-time phase -i.
    bands=[v for v in roots if v>0 and v%8==6]
    assert len(bands)==2
    cols=[]
    for b in bands[::-1]:
        P=I;scale=1
        for x in roots:
            if b!=x:P=P@(A-x*I);scale*=b-x
        assert np.array_equal(P@A,b*P) and P.trace()==scale*sum(vals.round()==b)
        P//=np.gcd.reduce(abs(P.ravel()))
        P=P.astype(np.int64)
        candidates=set()
        def save(v):
            ix=np.flatnonzero(v)
            if len(ix):candidates.add(tuple(v*np.sign(v[ix[0]])//np.gcd.reduce(abs(v))))
        for i,j in itertools.combinations(range(n),2):
            save(P[i]+P[j]);save(P[i]-P[j])
        size=min(np.count_nonzero(c) for c in candidates)
        V=np.array(sorted(x for x in candidates if np.count_nonzero(x)==size)).T
        assert np.array_equal(V.T@V,size*np.eye(V.shape[1]))
        assert V.shape[1]==sum(vals.round()==b)
        cols.append(V)
    return cols
def symmetry(H,S):
    D=np.einsum('ni,nj,nk->ijk',H,S,S)
    D//=np.gcd.reduce(abs(D.ravel()))
    h,s=H.shape[1],S.shape[1]
    assert np.array_equal(D[:,None]@D[None,:]+D[None,:]@D[:,None],2*np.eye(h)[:,:,None,None]*np.eye(s))
    parts=[]
    for sign in [-1,1]:
        M=[]
        for group in [range(h),range(h,h+s)]:
            for i,j in itertools.combinations_with_replacement(group,2):
                if sign<0 and i==j:continue
                a=np.zeros((h+s,h+s),dtype=np.int64);a[i,j]=1;a[j,i]=sign
                M.append(a)
        M=np.array(M);b=M[:,None,h:,h:]
        E=np.einsum('nij,jkl->nikl',M[:,:h,:h],D)+b@D+D@b.transpose(0,1,3,2)
        parts.extend(sub(M,E)*(1 if sign==-1 else 1j))
    parts=np.array(parts)
    chi=np.linalg.multi_dot(list(D))
    assert not (parts[:,h:,h:]@chi-chi@parts[:,h:,h:]).any()
    T=parts[:,h:,h:]
    ps=sub(parts,np.c_[parts[:,:h,:h].trace(axis1=1,axis2=2),T.trace(axis1=1,axis2=2),(T@chi).trace(axis1=1,axis2=2)])
    brackets=[(x@y-y@x).ravel() for x,y in itertools.combinations(parts,2)]
    b=np.array(brackets)
    assert np.linalg.matrix_rank(np.c_[b.real,b.imag])==len(ps)
    return ps,chi,len(parts)
def charges(ps,chi,i,j):
    h=len(ps[0])-len(chi);e=np.eye(len(ps[0]))
    v=e[h+i]+1j*e[h+j]
    sm=sub(ps,v@ps)
    if len(sm)!=12:return len(sm),None
    def central(a):
        return sub(a,a[:,None]@sm-sm@a[:,None])
    Z=central(sm);C=central(ps)
    assert len(Z)==1 and len(C)==2
    # Right sector contains the chosen vector. No input charge matrix.
    sign=int(chi[i,i]);assert sign*sign==1 and np.array_equal(v[h:]@chi,sign*v[h:])
    R=np.zeros_like(e);R[h:,h:]=(np.eye(len(chi))+sign*chi)/2
    L=e-R;L[:h,:h]=0
    B=sub(C,C[:,:h,:]);T=sub(C,L@C)
    assert len(B)==len(T)==1
    def normalize(x,target):
        lam=v@x@v.conj()/2
        assert lam!=0 and np.allclose(v@x,lam*v)
        return x*(target/lam)
    # Units fix integer labels. The eigenspace projectors and ratios are invariant.
    b=normalize(B[0],3);t=normalize(T[0],-1)
    q=b+3*t
    assert not (v@q).any()
    assert np.linalg.matrix_rank(np.vstack([Z[0].ravel(),q.ravel()]))==1
    assert np.allclose(t@t,e-L)
    P=(R+R@t)/2
    assert np.allclose(P@P,P) and np.allclose(P@sm,sm@P)
    assert np.allclose(P@v.conj(),0)
    # Joint table of Q, B and twice the right-isospin, on the spinor only.
    z=lambda x:x[h:,h:]
    assert np.allclose(b@t,t@b)
    M=z(q+20*b+200*t)
    _,U=np.linalg.eigh(M)
    def diag(x):
        y=U.conj().T@z(x)@U;a=np.rint(y.diagonal().real).astype(int)
        assert np.allclose(y,np.diag(a))
        return a
    table=Counter(zip(*map(diag,[q,b,t,P])))
    return len(sm),[list(map(int,k))+[n] for k,n in sorted(table.items())]
def run(A):
    H,S=support(A);ps,chi,dim=symmetry(H,S)
    hist=Counter();tables=[]
    for i,j in itertools.combinations(range(S.shape[1]),2):
        k,m=charges(ps,chi,i,j);hist[k]+=1
        if m:tables.append(m)
    assert len(tables)==24 and all(t==tables[0] for t in tables)
    return dict(continuous=dim,derived=len(ps),stabilizers=hist,table_Q_B_T_P_count=tables[0])
if __name__=='__main__':
    edges=np.array(json.load(open('shell_edges.json')))
    A=np.zeros((edges.max()+1,)*2,dtype=np.int64);A[tuple(edges.T)]=1;A=A+A.T
    out=run(A)
    for seed in [4,13010]:
        p=np.random.default_rng(seed).permutation(len(A))
        assert run(A[np.ix_(p,p)])==out
    print(json.dumps(out,indent=2))
