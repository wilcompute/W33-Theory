"""2D evaluation of spatial odd winding by Laurent-pencil linearization."""
import sys
import numpy as np
from scipy.linalg import lu_factor, lu_solve, schur
from native_strong_toron import native

def sampler(q):
    const, terms = native(q)
    p,b=terms[-1]
    j=np.flatnonzero(np.max(abs(p)+abs(b),axis=0)>1e-12)
    assert np.max(abs(p[:,np.setdiff1d(np.arange(len(p)),j)]))+np.max(abs(b[:,np.setdiff1d(np.arange(len(p)),j)]))<1e-12
    n=len(j)
    I=np.eye(n)
    rhs=np.column_stack((p[:,j],b[:,j]))
    def at(x,y):
        H=const+p+b
        for a,(f,g) in zip(np.exp(1j*np.array([x,y])),terms): H=H+a*f+a.conj()*g
        inv=lu_solve(lu_factor(H,check_finite=False),rhs,check_finite=False)
        A,B=np.hsplit(inv[j,:],2)
        # L(1) = [[I-B,B],[-I,I]]; inverse = [[I,-B],[I,I-B]].
        G=np.block([[A,-B],[A,I-B]])
        S,U,k=schur(G,output='complex',sort=lambda lam:lam.real>0.5,check_finite=False)
        return U[:,:k],np.min(abs(S.diagonal().real-.5))
    return at

def compute(q,n):
    at=sampler(q)
    vs={}; gap=1.
    for x,y in np.ndindex(n,n):
        vs[x,y],g=at(2*np.pi*x/n,2*np.pi*y/n)
        gap=min(gap,g)
    links={}
    minsv=1.
    for x,y in vs:
        for m,(dx,dy) in enumerate([(1,0),(0,1)]):
            W=vs[x,y].conj().T@vs[(x+dx)%n,(y+dy)%n]
            links[x,y,m]=np.linalg.slogdet(W)[0]
            minsv=min(minsv,np.linalg.svd(W,compute_uv=False)[-1])
    angles=[]
    for x,y in vs:
        hol=links[x,y,0]*links[(x+1)%n,y,1]*links[x,(y+1)%n,0].conj()*links[x,y,1].conj()
        angles.append(np.angle(hol))
    print(q,n,'rank',vs[0,0].shape[1],'winding',sum(angles)/(2*np.pi),'max_flux',max(abs(np.array(angles))),'min_overlap',minsv,'min_pencil_line_dist',gap,flush=True)

if __name__=='__main__':
    for q in map(int,sys.argv[1].split(',')):
      for n in map(int,sys.argv[2].split(',')): compute(q,n)
