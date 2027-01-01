"""Native Cayley gap generates convex electric energy for boson-rishon link ends.
The rishon is a separate link information register; the physical CAR
transition is an even number-conserving on-cell transfer.
"""
import itertools as it,json,math
from pathlib import Path
from fractions import Fraction as F
import sympy as sp
import mpmath as mp
import numpy as np
from scipy.linalg import eigh
from native_basis import native,subsets

def local():
    h,full,C,phi,_=native();H=full[3]
    rows=subsets(8,3);ind={s:i for i,s in enumerate(rows)};tr=[s for s in rows if 0 not in s]
    P=np.zeros(len(rows),int);P[[ind[s]for s in tr]]=phi
    assert P@P==28 and np.all(H@P==0)
    cases=[]
    for j in range(1,8):
        # integer physical one-body c0^†cj, acting at fixed total physical Q=3.
        A=np.zeros_like(H);B=np.diag([int(j in s)for s in rows]);N=np.diag([int(0 in s)for s in rows])
        for t,s in enumerate(rows):
            if 0 not in s and j in s:
                dst=(0,)+tuple(k for k in s if k!=j)
                A[ind[dst],t]=(-1)**s.index(j)
        aa=B@P;bb=(np.eye(len(rows),dtype=int)-B)@P;cc=A@P
        assert np.array_equal(A@aa,cc) and np.all(A@bb==0)
        assert np.array_equal(A.T@cc,aa)
        assert aa@aa==12 and bb@bb==16 and cc@cc==12
        assert np.array_equal(H@aa,16*aa-12*bb)
        assert np.array_equal(H@bb,12*bb-16*aa)
        assert np.array_equal(H@cc,16*cc)
        assert np.array_equal(H@N,N@H) and np.array_equal(N@A-A@N,A)
        cases.append((A,N,aa,bb,cc))
    return H,P,cases

def small_matrix(x):
    h=np.array([[16.,-8*np.sqrt(3),-x],[-8*np.sqrt(3),12,0],[-x,0,16]])
    val,vec=eigh(h)
    v=vec[:,0]
    if v[0]<0:v=-v
    return val[0],v

def controls():
    H,P,cases=local()
    out=[]
    for j,(A,N,aa,bb,cc)in enumerate(cases,1):
        Q=np.stack([aa/np.sqrt(12),bb/4,cc/np.sqrt(12)],axis=1)
        assert np.max(np.abs(Q.T@Q-np.eye(3)))<1e-12
        for x in (.025,.1,.5,1.,4.,8.,11.999):
            K=H-x*(A+A.T)
            ev=np.linalg.eigvalsh(K)
            e,v=small_matrix(x);y=-e
            assert abs(ev[0]-e)<1e-11
            expected=y*(y+16)*(y+28)/(y+12)
            assert abs(expected-x*x)<1e-9
            assert min(ev[1:])>e
            out.append(dict(transverse_orbital=j,x=x,ground=float(e),next_gap=float(ev[1]-ev[0]),cubic_residual=float(abs(expected-x*x))))
    return out

def analytic():
    y,X,g,n,e=sp.symbols('y X g n e')
    fun=y*(y+16)*(y+28)/(y+12)
    assert sp.simplify(fun-(y*y+32*y+64-768/(y+12)))==0
    assert sp.simplify(sp.diff(fun,y,2)-(2-1536/(y+12)**3))==0
    a,b,c=sp.symbols('a b c')
    exp=sp.series(fun.subs(y,a*X+b*X**2+c*X**3)-X,X,0,4).removeO()
    sol=sp.solve([exp.coeff(X,i)for i in (1,2,3)],(a,b,c))[0]
    assert sol[0]==sp.Rational(3,112) and sol[1]==-sp.Rational(15,1404928)
    return dict(negative_ground_expansion=[str(x)for x in sol],leading_positive_two_endpoint_curvature=str(-2*sol[1]),
        convexity_lower_for_inverse_function='10/9',condition_global_ground='g sqrt(M)<12 (native units)')

def link_controls():
    out=[]
    for S in (1,2,4,8,16,32,64,128):
        # g = g0/sqrt(S); keep the maximum coupling g sqrt(2S)<12.
        for g0 in (.1,1.,4.):
            g=g0/np.sqrt(S);states=[small_matrix(g*np.sqrt(n))for n in range(2*S+1)]
            # High-precision inverse of the exact cubic avoids cancellation
            # when the electric second difference shrinks as S^{-2}.
            with mp.workdps(50):
                fine=[]
                for n in range(2*S+1):
                    X=mp.mpf(str(g0))**2*n/S
                    y=mp.mpf(3)*X/112
                    for _ in range(12):
                        y-=(y*(y+16)*(y+28)/(y+12)-X)/(2*y+32+768/(y+12)**2)
                    fine.append(-y)
                eps=np.array([float(fine[n]+fine[2*S-n]-2*fine[S])for n in range(2*S+1)])
            assert max(abs(float(x)-v[0])for x,v in zip(fine,states))<1e-11
            assert np.min(np.delete(eps,S))>0
            assert np.max(np.abs(eps-eps[::-1]))<1e-13
            assert eps[S+1] <= (2/32**3)*g0**4/S**2
            ladd=[]
            for n in range(2*S):
                v=states[n][1];z=states[n+1][1]
                # ground sector n = n_bos+N0, so raised-boson matrix element
                a=np.sqrt(n+1)*(z[0]*v[0]+z[1]*v[1])+np.sqrt(n)*z[2]*v[2]
                ladd.append(float(a))
            W=np.array([ladd[S+m]*ladd[S-m-1]/(S+.5)for m in range(-S,S)])
            assert np.min(W)>0
            out.append(dict(S=S,g0=g0,primitive_g=float(g),electric_step=float(eps[S+1]),
                 scaled_electric_step=float(eps[S+1]*S*S),leading_small_g=float(F(15,702464))*g**4,
                 barrier=float(eps[-1]),central_link_amplitude=float(W[S]),maximum_amplitude=float(max(W)),edge_amplitude=float(W[0])))
    return out

def main():
    out=dict(exact_native_controls=controls(),analytic=analytic(),link_scaling=link_controls())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print('PASS',len(out['exact_native_controls']),'full native spectra, positive generated electric stiffness and normalized ladder')
if __name__=='__main__':main()
