"""A posteriori complex-binary64 residual certificate for the native Schur gaps."""
import argparse
from functools import lru_cache
import json
import math
from collections import Counter
import numpy as np
import scipy.linalg as la
import sympy as sp
from mpmath import iv
import wilson_wall_reference as w

U=2.0**-53
iv.dps=40
up=lambda x:math.nextafter(float(x),math.inf)
down=lambda x:math.nextafter(float(x),-math.inf)
def us(*x):
    y=0.
    for a in x:y=up(y+a)
    return y
def um(*x):
    y=1.
    for a in x:y=up(y*a)
    return y
def ma(A):
    # max entry complex modulus upper bounded by max |Re|+max |Im|.
    return us(np.max(np.abs(A.real)),np.max(np.abs(A.imag)))
def absupper(A):
    return np.nextafter(np.abs(A.real)+np.abs(A.imag),np.inf)
def direction(A,axis):
    k=A.shape[axis]
    return up(float(np.max(np.sum(absupper(A),axis=axis)))/down(1-up(k*U)))
def opupper(A):
    return up(math.sqrt(um(direction(A,0),direction(A,1))))
def dot_err(a,b):
    # Absolute error per complex entry: arbitrary reassociation of ordinary
    # complex multiply/add or FMA in binary64; handles gradual underflow.
    n=a.shape[1]; k=up(16*n*U); gam=up(k/down(1-k))
    return us(um(gam,min(um(direction(a,1),ma(b)),um(direction(b,0),ma(a)))),1e-290)
def product_error(A,B,R,C,subtractor=0.):
    # Enclose max entry error of exact R-A@B when C is computed R-A@B.
    return us(ma(C),dot_err(A,B),um(4*U,us(ma(R),ma(A),ma(B),ma(C),subtractor)))

def make_basis():
    HH=[[sp.Rational(a) for a in row] for row in json.loads(w.DATA)['harmonic_period_basis']]
    H=sp.Matrix(HH); J=80*H*(H.T*H).inv()
    scale=int(sp.ilcm(*[x.q for x in J]))
    J=scale*J
    unscaled_seams=J[list(w.vol),:]/scale
    assert unscaled_seams==80*sp.eye(3)
    assert len(set(sum((list(w.ed[e]) for e in w.vol),[])))==6
    J=np.array(J.tolist(),dtype=np.int64)
    P=np.array([[-1,0],[0,1j],[1j,0],[0,1]],complex)
    M=np.array([[1,0],[0,-1j],[1j,0],[0,1]],complex)
    assert np.array_equal(w.A@P,P) and np.array_equal(w.A@M,-M)
    assert np.array_equal(P.conj().T@P,2*np.eye(2))
    assert np.array_equal(M.conj().T@M,2*np.eye(2))
    pr0=lambda X:(P.conj().T@X@M)/2
    def pr(X):
        Y=pr0(X)
        return Y.real/scale+1j*(Y.imag/scale)
    # All entries in this construction are exact binary64 half-integers, with
    # intermediate Gaussian integers/half-integers below 2^40 before the final real/imaginary divisions.
    K=np.kron(np.eye(80),pr(6.5*scale*w.g5)).astype(complex)
    maps=[]
    for e,(a,b) in enumerate(w.ed):
        k=w.g5@(-2*scale*np.eye(4)+sum(w.gamma[j]*J[e,j]/2 for j in range(3)))
        if e in w.vol:
            maps.append((pr(k),pr(k.conj().T)))
        else:
            K[2*a:2*a+2,2*b:2*b+2]=pr(k)
            K[2*b:2*b+2,2*a:2*a+2]=pr(k.conj().T)
    ix=np.array([2*j+a for j in w.interior for a in range(2)])
    bx=np.array([2*j+a for j in w.boundary for a in range(2)])
    C=K[np.ix_(ix,ix)]; F=K[np.ix_(ix,bx)]; B=K[np.ix_(bx,ix)]; R=K[np.ix_(bx,bx)]
    lu=la.lu_factor(C)
    Z=la.lu_solve(lu,np.eye(len(C),dtype=complex))
    I=np.eye(len(C),dtype=complex)
    erK=um(4*U,ma(K))
    resZ=um(len(C),us(product_error(C,Z,I,I-C@Z),um(len(C),ma(Z),erK)))
    assert resZ<1
    invC=up(opupper(Z)/down(1-resZ))
    X=la.lu_solve(lu,F)
    resX=um(up(math.sqrt(len(C)*len(R))),us(product_error(C,X,F,F-C@X),erK,um(len(C),ma(X),erK)))
    S=R-B@X
    poly_err=um(len(S),us(dot_err(B,X),um(4*U,us(ma(R),ma(B),ma(X),ma(S)))))
    errS=us(poly_err,um(len(S),erK),um(up(math.sqrt(B.size)),erK,up(math.sqrt(X.size)),ma(X)),um(us(opupper(B),um(up(math.sqrt(B.size)),erK)),invC,resX))
    print('interior inverse residual',resZ,'inverse norm upper',invC,'Schur formation error',errS,flush=True)
    return np.kron(np.eye(16),S),maps,errS

@lru_cache(None)
def phase(k):
    # k is exact dyadic angle in units of pi.  Periodically reduce exactly.
    k=k%2
    x=iv.pi*iv.mpf(k)
    def eq(v):
        a=down(v.a); b=up(v.b)
        m=(a+b)/2
        return m,up(max(m-a,b-m))
    c,ec=eq(iv.cos(x)); s,es=eq(iv.sin(x))
    return complex(c,s),us(ec,es)

def factory(q):
    D0,maps,scherr=make_basis()
    terms=[]
    for x,y in w.xy:
        for mu,(e,pair) in enumerate(zip(w.vol,maps)):
            a,b=w.ed[e]
            x1,y1=((x+1)%4,y) if mu==0 else (x,(y+1)%4) if mu==1 else (x,y)
            i=12*w.b_lut[x,y]+2*w.bi[a];j=12*w.b_lut[x1,y1]+2*w.bi[b]
            flux=(-q*y/8 if mu==0 else q*x/2 if mu==1 and y==3 else 0)
            terms.append((i,j,mu,flux,*pair))
    Dmax=ma(D0)
    def D(c):
        out=D0.copy(); err=0.
        for i,j,mu,flux,P,M in terms:
            # All additions here combine dyadics and are exact.
            u,ee=phase(flux+c[mu]/(4 if mu!=2 else 1))
            out[i:i+2,j:j+2]+=P*u;out[j:j+2,i:i+2]+=M*u.conjugate()
            err=max(err,us(um(42,ee),um(32*U,us(42,Dmax))))
        # Off-diagonal 2x2 cell hops have disjoint endpoints and never overwrite
        # an internal cell contribution, except z (its cross-block can overlap).
        return out,us(scherr,um(2,err))
    return D

def positive(D,err,threshold):
    # Prove sigma_min(D_exact)>threshold using an explicitly verified L*L^*.
    Dstar=D.conj().T
    H=Dstar@D
    n=len(D)
    rho=2.**-9
    tau=us(um(threshold,threshold),rho)
    G=H.copy(); G.flat[::n+1]-=tau
    try:L=la.cholesky(G,lower=True,check_finite=False)
    except la.LinAlgError:return None
    LH=L.conj().T
    residual=G-L@LH
    e_res=um(n,product_error(L,LH,G,residual))
    e_g=um(n,us(dot_err(Dstar,D),um(4*U,us(ma(H),tau,ma(G)))))
    e_D=um(err,us(um(2,opupper(D)),err))
    error=us(e_res,e_g,e_D)
    if error>=rho:return None
    return error

def run(q,goal):
    assert 0 < goal < 100 and math.isfinite(goal)
    D=factory(q)
    pimax=up(iv.pi.b)
    v=[um(10.5,pimax),um(10.5,pimax),um(42,pimax)]
    todo=[((0.,0.,0.),(1.,1.,1.))]
    n=leaf=0; worst=0.; minedge=math.inf; depths=Counter()
    while todo:
        c,h=todo.pop();n+=1
        drift=[um(a,b) for a,b in zip(v,h)]; target=us(goal,max(drift))
        A,ea=D(c); e=positive(A,ea,target)
        if e is not None:
            worst=max(worst,e);leaf+=1; minedge=min(minedge,*h); depths[sum(int(-math.log2(a)) for a in h)]+=1
        else:
            mu=np.argmax(drift); hh=list(h);hh[mu]*=.5
            assert hh[mu]>=2**-22
            for s in (-1,1):
                cc=list(c);cc[mu]+=s*hh[mu];todo.append((tuple(cc),tuple(hh)))
        if n%500==0:print('running',q,n,leaf,flush=True)
    print('CERTIFIED',q,'gap greater than',goal,'nodes',n,'leaves',leaf,'depths',sorted(depths.items()),'residual upper',worst,'PSD safety',2**-9,'phase intervals',phase.cache_info(),flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('charge',type=int);a.add_argument('floor',type=float);z=a.parse_args()
    run(z.charge,z.floor)
