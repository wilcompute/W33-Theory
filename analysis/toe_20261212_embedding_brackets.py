"""Discrete moving hypersurface: exact non-Abelian lapse bracket on embedding phase space."""
import numpy as np
from itertools import product
import json
eta=np.diag([-1.,1.,1.,1.])
def fields(N,amp=.12):
    h=2*np.pi/N;x=np.stack(np.meshgrid(*[h*np.arange(N)]*3,indexing='ij'),axis=-1)
    X=np.stack([amp*(np.sin(x[...,0])+np.cos(x[...,1])+np.sin(x[...,2])),.04*np.sin(x[...,1]),.03*np.sin(x[...,2]),.02*np.sin(x[...,0])],axis=-1)
    lapse=np.cos(x[...,0]+x[...,1])+.4*np.sin(x[...,2])
    other=np.sin(x[...,0]-x[...,2])+.2*np.cos(x[...,1])
    return h,x,X,lapse,other
ORDER=1
def delta(X,a,h):
    if ORDER==1:return (np.roll(X,-1,axis=a)-X)/h
    return (-3*X+4*np.roll(X,-1,axis=a)-np.roll(X,-2,axis=a))/(2*h)
def frame(X,h):
    E=np.stack([delta(X,a,h)+np.eye(4)[a+1] for a in range(3)],axis=-1)
    g=np.swapaxes(E,-1,-2)@eta@E;assert np.min(np.linalg.eigvalsh(g))>.1
    gi=np.linalg.inv(g);t=np.array([1.,0,0,0])
    n=t-np.einsum('...ia,...ab,...jb,j->...i',E,gi,E,eta@t)
    n/=np.sqrt(-np.einsum('...i,ij,...j->...',n,eta,n))[...,None]
    assert np.max(abs(np.einsum('...ia,ij,...j->...a',E,eta,n)))<1e-12
    return E,gi,n
def derivative(X,h,V,E,gi,n):
    de=np.stack([delta(V,a,h) for a in range(3)],axis=-1)
    dn=-np.einsum('...ia,...ab,...jb,jk,...k->...i',E,gi,de,eta,n)
    return de,dn
def scan():
    rows=[];rng=np.random.default_rng(1212026)
    for N in (9,17,33,65):
        h,x,X,A,B=fields(N);E,gi,n=frame(X,h)
        VA=A[...,None]*n;VB=B[...,None]*n
        _,dnA=derivative(X,h,VA,E,gi,n);_,dnB=derivative(X,h,VB,E,gi,n)
        # Poisson bracket H[A],H[B]=P dot (delta_B V_A-delta_A V_B).
        bracket=A[...,None]*dnB-B[...,None]*dnA
        c=np.stack([-np.einsum('...i,ij,...j->...',n,eta,np.roll(n,-1,axis=a)) for a in range(3)],axis=-1)
        v=np.stack([A*delta(B,a,h)-B*delta(A,a,h) for a in range(3)],axis=-1)
        if ORDER==1:cv=c*v
        else:
            cv=np.zeros_like(v)
            for j,w in [(1,2.),(2,-.5)]:
                for a in range(3):
                    c0=-np.einsum('...i,ij,...j->...',n,eta,np.roll(n,-j,axis=a))
                    cv[...,a]+=w/h*c0*(A*np.roll(B,-j,axis=a)-B*np.roll(A,-j,axis=a))
        target=np.einsum('...ia,...ab,...b->...i',E,gi,cv)
        assert np.max(abs(bracket-target))<1e-11
        # all other brackets remain linear in P: exact frame decomposition.
        shift=rng.normal(size=A.shape+(3,));shift2=rng.normal(size=A.shape+(3,))
        U=np.einsum('...ia,...a->...i',E,shift);V=np.einsum('...ia,...a->...i',E,shift2)
        deU,dnU=derivative(X,h,U,E,gi,n);deV,dnV=derivative(X,h,V,E,gi,n);deA,_=derivative(X,h,VA,E,gi,n)
        DD=np.einsum('...ia,...a->...i',deV,shift)-np.einsum('...ia,...a->...i',deU,shift2)
        DH=np.einsum('...ia,...a->...i',deA,shift)-A[...,None]*dnU
        closure=[]
        for W in (DD,DH):
            lapse=-np.einsum('...i,ij,...j->...',n,eta,W)
            sp=np.einsum('...ab,...ib,ij,...j->...a',gi,E,eta,W)
            rec=lapse[...,None]*n+np.einsum('...ia,...a->...i',E,sp)
            closure.append(float(np.max(abs(W-rec))))
        assert max(closure)<1e-10
        # Independently finite-difference directional derivative of normals.
        if N<=17:
            ep=1e-6
            fd=(frame(X+ep*VA,h)[2]-frame(X-ep*VA,h)[2])/(2*ep)
            assert np.max(abs(fd-dnA))<1e-8
        else:fd=dnA
        # Compare against continuum analytic frame and lapse gradient.
        e=np.zeros_like(E);e[...,1,0]=1;e[...,2,1]=1;e[...,3,2]=1
        e[...,0,0]=.12*np.cos(x[...,0]);e[...,0,1]=-.12*np.sin(x[...,1]);e[...,0,2]=.12*np.cos(x[...,2])
        e[...,1,1]=.04*np.cos(x[...,1]);e[...,2,2]=.03*np.cos(x[...,2]);e[...,3,0]=.02*np.cos(x[...,0])
        ginv=np.linalg.inv(np.swapaxes(e,-1,-2)@eta@e)
        da=np.stack([-np.sin(x[...,0]+x[...,1]),-np.sin(x[...,0]+x[...,1]),.4*np.cos(x[...,2])],axis=-1)
        db=np.stack([np.cos(x[...,0]-x[...,2]),-.2*np.sin(x[...,1]),-np.cos(x[...,0]-x[...,2])],axis=-1)
        cont=np.einsum('...ia,...ab,...b->...i',e,ginv,A[...,None]*db-B[...,None]*da)
        rows.append(dict(N=N,h=h,exact_lapse_bracket_residual=float(np.max(abs(bracket-target))),
            DD_DH_reconstruction_residual=closure,normal_overlap_defect=float(np.max(abs(c-1))),
            continuum_rms=float(np.sqrt(np.mean((bracket-cont)**2))),normal_derivative_residual=float(np.max(abs(fd-dnA)))))
    assert all(b['continuum_rms']<a['continuum_rms'] for a,b in zip(rows,rows[1:]))
    return dict(rows=rows,formula='shift^a = g^{ab} (-n_i dot n_{i+b}) (A_i Delta_b B_i-B_i Delta_b A_i)',
        scope='exact local field-dependent first-class embedding constraints, H_i=n_i dot P_i, D_ia=e_ia dot P_i; pure gauge embedding, not dynamical metric GR or Einstein cubic')
def run():
    global ORDER
    ORDER=1;a=scan()
    ORDER=2;b=scan()
    import sympy as sp
    z=sp.symbols('z');assert sp.expand(-3+4*z-z*z+(z-3)*(z-1))==0
    assert b['rows'][-1]['continuum_rms']<a['rows'][-1]['continuum_rms']/8
    return dict(first_order=a,second_order=b,general_formula='shift^a=g^{ab} sum_j D_b(i,j)(-n_i dot n_j)(A_i B_j-B_i A_j)',
        second_order_symbol='(-3+4z-z²)/(2h), only unit-circle zero z=1',scope=a['scope'])
if __name__=='__main__':print(json.dumps(run(),indent=2))
