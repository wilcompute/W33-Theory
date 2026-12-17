"""No chosen overlap scale. Bond-response frames and their observable null spaces."""
import json
from pathlib import Path
from itertools import combinations
import numpy as np
import sympy as s

def run():
    # Equal-angle and radial fourth response imply a saturated projective 2-design.
    solutions=[]
    for m in range(6,42,2):
        r=2**(m//2-1)
        for d in [2*r-1,2*r]:
            n=d*(d+1)//2
            w=s.sqrt(d+2)
            if w.is_integer:
                for sign in [1,-1]:
                    eig=[1+sign*w*(n/s.Integer(d)-1),1-sign*w]
                    if max(map(abs,eig))<=2*r:
                        solutions.append([m,n,d,int(w),sign])
    assert solutions==[[6,28,7,3,-1]]
    # Binary model. Reconstruct the Gram directly from a commuting sign.
    V=[x for x in range(64) if ((x&21)&(x>>1)).bit_count()%2]
    q=lambda x:((x&21)&(x>>1)).bit_count()%2
    H=np.array([[(-1)**q(x^y) for y in V] for x in V])
    # A convenient realization as pairs of eight labels
    P=np.array([[4*int(i in c)-1 for i in range(8)] for c in combinations(range(8),2)])
    G=P@P.T
    assert np.array_equal(G@G,96*G) and set(G.ravel())=={24,8,-8}
    # Match switching classes explicitly via a graph isomorphism with first site fixed.
    def local(A):
        D=A[1:,1:]*A[0,1:,None]*A[0,None,1:]
        return D<0
    L=local(G)
    T=local(4*np.eye(28,dtype=int)-H)
    def match(a):
        i=len(a)
        if i==27:return a
        for j in range(27):
            if j not in a and np.array_equal(L[i,:i],T[j,a]):
                b=match(a+[j])
                if b:return b
    perm=[0]+[i+1 for i in match([])]
    K=(4*np.eye(28,dtype=int)-H)[np.ix_(perm,perm)]
    z=np.sign(K[0]*G[0])
    assert np.array_equal(8*K*z[:,None]*z[None,:],G)
    # Choose the sum-zero subspace of the first four coordinates as space.
    U=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]+[[0]*3]*4)
    W=P@U
    assert np.array_equal(U.T@U,4*np.eye(3))
    B=[]
    for i in range(3):
        for j in range(i,3):
            a=np.zeros((3,3),int)
            a[i,j]=a[j,i]=1
            B.append(a)
    B=np.array(B)
    R=np.einsum('li,aij,lj->la',W,B,W)
    # W is sqrt(96) times the projected unit lines
    tr=B.trace(axis1=1,axis2=2)
    fro=B.reshape(6,9)@B.reshape(6,9).T
    assert np.array_equal(9*R.T@R,4*96**2*(2*fro+np.outer(tr,tr)))
    # Binary KL with p=1/2+v.h.v/2 has this Fisher matrix.
    F=R.T@R/96**2
    mode={}
    for k in [np.array([1.,0,0]),np.array([1.,2.,3.]),np.array([1.,1.,1.])]:
        k=k/np.linalg.norm(k)
        E=[np.outer(k,e)+np.outer(e,k) for e in np.eye(3)]+[np.eye(3)]
        A=np.array([[x[i,j] for x in E] for i in range(3) for j in range(i,3)])
        for count in [0,3,4]:
            C=A[:,:count]
            T=F-F@C@np.linalg.solve(C.T@F@C,C.T@F)
            ev=np.linalg.eigvalsh(np.diag(1/np.sqrt(fro.diagonal()))@T@np.diag(1/np.sqrt(fro.diagonal())))
            assert np.count_nonzero(ev>1e-8)==6-count
            if count==4:
                assert np.allclose(ev[-2:],8/9)
            mode[count]=ev.round(9).tolist()
    return dict(scan=solutions,permutation=perm,switch=z.tolist(),ranks=[6,3,2],fisher=mode)

if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
