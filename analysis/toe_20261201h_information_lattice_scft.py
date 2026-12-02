"""Finite information-action Hessian, exact stable lattice split, and Gaussian modular commutator comparator."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np, sympy as sp, itertools as it, json
from scipy.linalg import eigh
from sympy.matrices.normalforms import hermite_normal_form
from fractions import Fraction

def gravity():
    # Unit internal vectors on cubic bonds. Action = sum unordered meeting edge pairs |cross|^2.
    # At collinear n, second variation of action = 2 line-graph Laplacian on transverse vectors.
    rows=[]
    for k in ([0,0,0],[.01,0,0],[.03,.04,.05],[np.pi,0,0],[np.pi,np.pi,np.pi]):
        B=np.array([1+np.exp(1j*t) for t in k])[None,:]
        L=12*np.eye(3)-B.conj().T@B
        ev=np.linalg.eigvalsh(L);pred=np.array([6-2*sum(np.cos(k)),12,12])
        assert np.max(abs(ev-pred))<1e-12
        rows.append(dict(k=k,hessian_eigenvalues=np.repeat(2*ev,2).tolist()))
    # Orthogonal frame repeated on all bonds: rotate x toward y on every x bond.
    # 4 xy pairs, 4 yz pairs, 4 zx pairs per vertex; same-axis pairs cost zero.
    def energy(t):
        vec=[np.array([np.cos(t),np.sin(t),0]),np.array([0,1.,0]),np.array([0,0,1.])]*2
        return sum(np.linalg.norm(np.cross(a,b))**2 for a,b in it.combinations(vec,2))
    curvature=(energy(.001)+energy(-.001)-2*energy(0))/.001**2
    assert abs(curvature+8)<1e-5
    # 3^3 explicit line graph Hessian, check complete spectrum against Fourier formula.
    L=3; sites=list(it.product(range(L),repeat=3)); idx={x:i for i,x in enumerate(sites)}
    B=np.zeros((len(sites),3*len(sites)))
    for i,x in enumerate(sites):
        for j in range(3):
            y=list(x);y[j]=(y[j]+1)%L
            B[i,3*i+j]=B[idx[tuple(y)],3*i+j]=1
    mat=12*np.eye(B.shape[1])-B.T@B
    actual=np.linalg.eigvalsh(mat);expect=[]
    for k in it.product(range(L),repeat=3):expect.extend([6-2*sum(np.cos(2*np.pi*np.array(k)/L)),12,12])
    assert max(abs(actual-np.sort(expect)))<1e-12
    return dict(rows=rows,finite_edges=81,finite_hessian_dim=162,zero_modes=2,orthogonal_frame_curvature=curvature,scope='Spatial stiffness only. Two internal transverse scalar branches, not helicity two; kinetic term and metric constraints not derived.')

def lattice():
    K6=2*sp.eye(6)
    for i,j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:K6[i,j]=K6[j,i]=-1
    K2=sp.Matrix([[2,-1],[-1,2]]);H=sp.Matrix([[0,1],[1,0]])
    K=sp.diag(K6,K2,H)
    w=K6.inv()[:,0];a=K2.inv()[:,0];b=K2.inv()[:,1]
    assert (w.T*K6*w)[0]==sp.Rational(4,3)
    u=sp.Matrix.vstack(3*w,3*a,sp.Matrix([3,-3]));v=-sp.Matrix.vstack(3*w,3*b,sp.Matrix([3,-3]))
    assert (u.T*K*u)[0]==(v.T*K*v)[0]==0 and (u.T*K*v)[0]==3
    assert all(x%3==0 for x in K*u) and all(x%3==0 for x in K*v)
    proj=sp.eye(10)-(u*v.T+v*u.T)*K/3
    assert all(z.q==1 for z in proj);C=hermite_normal_form(proj.applyfunc(int));assert C.shape==(10,8)
    Q=sp.Matrix.hstack(u,v,C);G=C.T*K*C
    assert abs(Q.det())==1 and G.det()==1 and Q.T*K*Q==sp.diag(3*H,G)
    assert all(G[i,i]%2==0 for i in range(8)) and min(np.linalg.eigvalsh(np.array(G,float)))>0
    return dict(K=K.tolist(),u=list(u),v=list(v),basis=Q.tolist(),E8_gram=G.tolist(),basis_det=int(Q.det()),E8_det=int(G.det()),scope='Exact stable integral equivalence E6+A2+U = D(Z3) K matrix + positive even unimodular rank8 E8; U is a trivial counterpropagating pair.')

def scft():
    # Candidate mass deformation R = r/2 + I3, not a-maximization proof.
    rows=[]
    for k in range(5):
        a=Fraction(498+68*k,24);c=Fraction(264+35*k,12)
        R=24*(a-c);R3=12*a-9*c
        aa=Fraction(3,32)*(3*R3-R);cc=Fraction(1,32)*(9*R3-5*R)
        assert aa==Fraction(9,32)*(4*a-c) and cc==(-12*a+39*c)/32 and aa<a
        rows.append(dict(strong_sectors=k,aUV=str(a),cUV=str(c),TrR=str(R),TrR3=str(R3),candidate_aIR=str(aa),candidate_cIR=str(cc),a_decrease=str(a-aa),neutral_complex_moduli_lower=4*k,conditional_full_Higgs_quaternionic_dim=30+2*k))
    return dict(rows=rows,scope='Exact candidate R anomalies under adjoint-mass deformation; assumes conserved R and no mixing or accidental fields for central charges. Classical/holomorphic inherited Higgs branch, no isolated quantum SM vacuum.')

def modular():
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.]);I=np.eye(2)
    rows=[]
    for L,R in [(10,2.6),(14,4.1),(18,5.6),(22,7.1)]:
        pts=[(x,y) for x,y in it.product(range(-L//2,L//2),repeat=2) if (x+.19)**2+(y+.11)**2<R**2]
        angles=np.array([np.arctan2(y+.11,x+.19) for x,y in pts]);labels=np.floor((angles+np.pi)*3/(2*np.pi)).astype(int)%3
        for m in [-3.,-1.,1.,3.]:
            ck=np.empty((L,L,2,2),complex)
            for i,j in it.product(range(L),repeat=2):
                a,b=2*np.pi*np.array([i,j])/L;h=np.array([np.sin(a),np.sin(b),m+np.cos(a)+np.cos(b)])
                ck[i,j]=(I-(h[0]*X+h[1]*Y+h[2]*Z)/np.linalg.norm(h))/2
            Cr=np.fft.ifft2(ck,axes=(0,1));p=np.array(pts);d=(p[:,None,:]-p[None,:,:])%L
            C=Cr[d[:,:,0],d[:,:,1]].transpose(0,2,1,3).reshape(2*len(p),2*len(p))
            assert np.max(abs(C-C.conj().T))<1e-12
            def K(which,clip):
                ix=np.flatnonzero(np.repeat(np.isin(labels,which),2));e,V=eigh(C[np.ix_(ix,ix)]);e=np.clip(e,clip,1-clip)
                out=np.zeros_like(C);out[np.ix_(ix,ix)]=(V*np.log((1-e)/e))@V.conj().T;return out
            vals=[]
            for clip in (1e-9,1e-11,1e-13):
                A=K([0,1],clip);B=K([1,2],clip)
                val=np.trace(1j*C@(A@B-B@A));assert abs(val.imag)<1e-9;vals.append(float(val.real))
            rows.append(dict(L=L,radius=R,sites=len(p),mass=m,J=vals,scaled_c=3*vals[-1]/np.pi))
    assert abs(rows[-3]['scaled_c'])>.5 and abs(rows[-2]['scaled_c'])>.5
    assert rows[-3]['scaled_c']*rows[-2]['scaled_c']<0
    assert max(abs(rows[-4]['scaled_c']),abs(rows[-1]['scaled_c']))<.1
    return dict(rows=rows,scope='Free fermion invertible Chern phases; 8 independent copies give additive J and c=8 in magnitude but are not a bosonic E8 realization. Finite disks and log cutoffs; not proof of quantization.')

if __name__=='__main__':
    out=dict(gravity=gravity(),lattice=lattice(),scft=scft(),modular=modular())
    print("RESULT "+json.dumps(out,default=lambda z:int(z) if isinstance(z,sp.Integer) else str(z)),flush=True)
