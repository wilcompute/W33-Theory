"""Compact Spin(10) in the same complex 27. Fix a spinor as a vector."""
from gauge_intersection import *
def spin_basis():
    J,_=product()
    B=np.concatenate([(J[0]-J[1])[None],J[3:11]])
    # Real rotations and imaginary boosts. Twice-normalized spin generators.
    D=np.array([(a@b-b@a)//2 for a,b in itertools.combinations(B,2)])
    assert all(np.array_equal(2*d,a@b-b@a) for d,(a,b) in zip(D,itertools.combinations(B,2)))
    assert not D[:,2].any() and not B[:,2].any()
    return D,B
def realify(X,Y):
    return np.concatenate([np.concatenate([X,Y],axis=2),np.concatenate([-Y,X],axis=2)],axis=1)
def bracket_dim(A):
    return len(independent(x@y-y@x for x,y in itertools.combinations(A,2)))
def run():
    D,B=spin_basis();G=next(actions())
    for M in [G[32],G[35]]:
        D=restrict(D,comm(M));B=restrict(B,comm(M))
    assert (len(D),len(B))==(16,5)
    X=D[:,11:,11:];Y=B[:,11:,11:]
    H=np.concatenate([realify(X,0*X),realify(0*Y,Y)])
    gamma=spin_basis()[1][:,11:,11:]
    hist=Counter();out=[]
    for i,j in itertools.combinations(range(16),2):
        v=np.zeros(32,dtype=np.int64);v[i]=v[16+j]=1
        s=v[:16]+1j*v[16:]
        pure=not np.r_[s@s,s@gamma@s].any()
        # Build a rational null basis for the point stabilizer on 16 complex components
        F=v@H;U=np.eye(len(H),dtype=np.int64)
        for row in F.T:
            w=U@row
            if not w.any():continue
            k=np.flatnonzero(w)[0]
            U=np.delete(w[k]*U-w[:,None]*U[k],k,axis=0)
            U//=np.gcd.reduce(abs(U),axis=1)[:,None]
        A=(U@H.reshape(len(H),-1)).reshape(-1,32,32)
        assert not (v@A).any()
        sign=bool(G[32,11+i,11+i]==G[32,11+j,11+j])
        hist[str((bool(pure),sign,len(A)))]+=1
        if (i,j)==(0,2):
            assert len(A)==12 and bracket_dim(A)==11
            # solve for the centre with the same elimination routine padded to 32
            rows=(A[:,None]@A-A@A[:,None]).reshape(12,-1)
            W=np.eye(12,dtype=np.int64)
            for r in rows.T:
                w=W@r
                if not w.any():continue
                k=np.flatnonzero(w)[0]
                W=np.delete(w[k]*W-w[:,None]*W[k],k,axis=0)
                W//=np.gcd.reduce(abs(W),axis=1)[:,None]
            assert len(W)==1
            Z=(W@A.reshape(12,-1)).reshape(32,32)
            Z=Z[:16,:16]+1j*Z[:16,16:]
            assert not (Z+Z.conj().T).any()
            spec=np.linalg.eigvalsh(-1j*Z)
            charges=np.rint(spec/min(abs(spec[abs(spec)>1e-7]))).astype(int)
            if sum(charges==1)!=6:charges=-charges
            assert sorted(charges)==sorted([1]*6+[-4]*3+[2]*3+[-3]*2+[6,0])
            out=dict(dim=12,derived=11,charges=Counter(map(int,charges)),centre_coefficients=(W@U).tolist(),basis_coefficients=U.tolist())
    return dict(census=hist,selected=out)
if __name__=='__main__':print(json.dumps(run(),indent=2))
