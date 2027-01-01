"""Replay pure-axis Peter-Weyl link parents. NumPy/SciPy, Python3."""
import numpy as np, json, math
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.special import zeta
from pathlib import Path
from numpy.polynomial.legendre import leggauss
P=Path(__file__).parent

def delta(q): return float((1-2.**(2-q))*zeta(q-2,1)-1)
def bounds(q):
    d=delta(q); r=(1+d)/(1-d)
    # After irrelevant scalar normalization the positive k-block S lies in [1-e,1+e].
    # ||P_W-P_SW||<=e/(1-e), from approximating any normalized vector of SW by W.
    b=lambda k:(r**(k/2)-1)/2
    a=2*b(2)+b(3)
    return dict(delta=d,projector_bound2=b(2),projector_bound3=b(3),angle=a,gap_lower=1-2*a)

def blocks(cut): return [(d,sl) for d,sl in zip(range(1,cut+2),[slice(sum(k*k for k in range(1,d)),sum(k*k for k in range(1,d+1))) for d in range(1,cut+2)])]
def rep(u,n):
    # symmetric n-fold tensor representation in normalized Dicke basis
    out=np.zeros((n+1,n+1),complex)
    for k in range(n+1): # input number of down spins
        for l in range(n+1):
            for r in range(max(0,l-k),min(l,n-k)+1):
                s=l-r
                out[l,k]+=math.comb(n-k,r)*math.comb(k,s)*u[0,0]**(n-k-r)*u[1,0]**r*u[0,1]**(k-s)*u[1,1]**s*math.sqrt(math.comb(n,k)/math.comb(n,l))
    return out

def gram(cut,q):
    bs=blocks(cut); D=bs[-1][1].stop; G=np.zeros((D,D),complex)
    # radial Haar weights from Chebyshev U quadrature, finite character expansion suffices
    n=2*cut+5; zs,zw=leggauss(cut+3); NA=4*cut+7
    for a in range(1,n+1):
        th=math.pi*a/(n+1); c,s=np.cos(th),np.sin(th)
        f=1+sum(d*(math.sin(d*math.pi/2)/d)**q*np.sin(d*th)/s for d in range(3,2*cut+2,2))
        wr=2/(n+1)*s*s*f
        for z,w in zip(zs,zw):
            for k in range(NA):
                phi=2*math.pi*k/NA; x=np.sqrt(1-z*z)*np.cos(phi); y=np.sqrt(1-z*z)*np.sin(phi)
                u=np.array([[c+1j*s*z,s*(y+1j*x)],[s*(-y+1j*x),c-1j*s*z]])
                v=np.concatenate([np.sqrt(d)*rep(u,d-1).ravel() for d,_ in bs]); G+=wr*w/(2*NA)*np.outer(v.conj(),v)
    return G

def matmap(cut,m):
    bs=blocks(cut); D=bs[-1][1].stop
    F=np.zeros((D**m,D))
    from itertools import product
    for d,sl in bs:
        for endpoints in product(range(d),repeat=2):
            a,b=endpoints
            for internal in product(range(d),repeat=m-1):
                inds=(a,)+internal+(b,)
                ix=tuple(sl.start+inds[k]*d+inds[k+1] for k in range(m)); row=np.ravel_multi_index(ix,(D,)*m)
                F[row,sl.start+a*d+b]=d**(-(m-1)/2)
    return F

def tensorfilter(S,F,m):
    D=S.shape[0]; x=F.reshape((D,)*m+(-1,))
    for i in range(m): x=np.moveaxis(np.tensordot(S,x,axes=(1,i)),0,i)
    return x.reshape(D**m,-1)

def orth(A): return np.linalg.qr(A)[0]

def experiment(cut,q):
    G=gram(cut,q); ev,V=eigh(G); S=(V*np.sqrt(ev))@V.conj().T; D=len(G)
    F2=matmap(cut,2); F3=matmap(cut,3); W2=orth(tensorfilter(S,F2,2)); W3=orth(tensorfilter(S,F3,3))
    P2=W2@W2.conj().T
    # adjacent ground spaces A= W2 tensor I, B= I tensor W2; singular values nontrivial
    A=np.kron(W2,np.eye(D)); B=np.kron(np.eye(D),W2); sv=np.linalg.svd(A.conj().T@B,compute_uv=False)
    inter=np.sum(sv>1-1e-8); gap=1-sv[D]
    # directly test common ground filter
    res=max(np.linalg.norm(W3-A@(A.conj().T@W3)),np.linalg.norm(W3-B@(B.conj().T@W3)))
    assert inter==D and res<1e-8
    b=bounds(q); assert np.max(abs(ev-1))<=b['delta']+1e-10 and gap>=1-b['angle']-1e-10
    # physical coordinate Gram is in matrix-entry order; check Haar exact sampled if q very large
    return dict(cut_twice_j=cut,q=q,D=D,gram_eigen_range=[float(ev[0]),float(ev[-1])],intersection=int(inter),ground_residual=float(res),three_block_gap=float(gap),nontrivial_angle=float(sv[D]),bounds=b)

if __name__=='__main__':
    data=[experiment(c,q) for c,q in [(1,5),(2,5),(2,8),(3,8)]]
    print(data)
    (P/'tower.json').write_text(json.dumps(dict(cases=data,uniform_bounds=[dict(q=q,**bounds(q)) for q in (5,6,8,12,16)]),indent=2)+'\n')
