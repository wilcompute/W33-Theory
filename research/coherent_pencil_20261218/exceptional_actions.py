"""Exact products for the octonion and three-matrix cubic actions."""
from signed_matrices import *
def q(a,b):
    w,x,y,z=a;t,i,j,k=b
    return np.array([w*t-x*i-y*j-z*k,w*i+x*t+y*k-z*j,w*j+y*t+z*i-x*k,w*k+z*t+x*j-y*i])
def bar(a):return a*[1,-1,-1,-1]
def octmul(x,y):
    a,b=x[:4],x[4:];c,d=y[:4],y[4:]
    return np.r_[q(a,c)-q(bar(d),b),q(d,a)+q(b,bar(c))]
def kernel(A):return np.flatnonzero((A==A[0]).all(axis=(1,2))).tolist()
def main():
    reps=[np.array(r['matrices']) for r in json.load(open('signed_matrices.json'))]
    G,*H=[np.concatenate([R,-R]) for R in sorted(reps,key=len_col,reverse=True)]
    C=np.array([np.trace(R,axis1=1,axis2=2) for R in [G,*H]])
    assert np.array_equal(C@C.T,64*np.eye(5)) and sum(C[:,0]**2)==32
    O=np.zeros((64,8,8),int);O[:,4:,4:]=G
    for X,g in zip(O,G):
        X[:4,:4]=np.array([q(bar(g[:,0]),v) for v in g.T]).T
        for a,b in itertools.product(np.eye(8,dtype=int),repeat=2):
            assert np.array_equal(X@octmul(a,b),octmul(X@a,X@b))
    assert np.array_equal(O[:,None]@O[None,:],O[T])
    A=np.zeros((4,64,3,3),int);A[:,:,:2,:2]=H
    A[:,:,2,2]=np.rint(np.linalg.det(H)).astype(int)
    assert (np.rint(np.linalg.det(A))==1).all()
    rows=[]
    for ix in itertools.combinations(range(4),3):
        U,V,W=A[list(ix)]
        L=np.array([np.kron(x,y) for x,y in zip(U,V)])
        L=np.stack([L,*[np.array([np.kron(x,y) for x,y in zip(B,D)]) for B,D in [(V,W),(W,U)]]])
        tr=np.trace(L,axis1=2,axis2=3).sum(axis=0)
        K=kernel(L.transpose(1,0,2,3).reshape(64,27,9))
        rows.append(dict(triple=ix,kernel=K,joint_kernel=sorted(set(K)&set(kernel(O))),fixed=int(sum(tr)//64),signed=(C@tr//64).tolist()))
    jordan=[]
    for U in A:
        # Sym^2(R3) plus Lambda^2(R3) tensor Im(O)
        u=np.trace(U,axis1=1,axis2=2);v=np.trace(U@U,axis1=1,axis2=2)
        chi=(u*u+v)//2+(u*u-v)//2*(np.trace(O,axis1=1,axis2=2)-1)
        K=np.flatnonzero(chi==27).tolist()
        assert K==[0]
        jordan.append(dict(kernel=K,fixed=int(sum(chi)//64),signed=(C@chi//64).tolist(),character=chi.tolist()))
    return dict(jordan=jordan,oct_kernel=kernel(O),oct_matrices=O.tolist(),triples=rows)
def len_col(R):return R.shape[1]
if __name__=='__main__':print(json.dumps(main()))
