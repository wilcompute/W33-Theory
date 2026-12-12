"""Einstein cubic Noether selection in a specified Gamma-Gamma ansatz.
Spatial 3D periodic comparator; continuum Ward check and lattice defect.
Also symbolic scalar common-cone constraint."""
import json
from itertools import product
import numpy as np
import sympy as sp

def matter():
    # Local functional derivatives for H[N]=1/2 N(A p²/sqrt(g)+
    # B sqrt(g) g^ab phi_a phi_b + V). Product rule gives
    # antisymmetric gradient-of-lapse terms; all other terms cancel.
    A,B,p,J,N,M,dN,dM,dphi=sp.symbols('A B p J N M dN dM dphi')
    local=sp.symbols('L')
    hN_q=N*local-B*J*dN*dphi;hM_q=M*local-B*J*dM*dphi
    hN_p=N*A*p/J;hM_p=M*A*p/J
    bracket=sp.expand(hN_q*hM_p-hN_p*hM_q)
    assert sp.expand(bracket-A*B*p*dphi*(N*dM-M*dN))==0
    # Independently varying field species momentum densities must each
    # match the same gravitational shift. Normalization c_g=1.
    a,b=sp.symbols('a b')
    v=sp.Matrix([[1,0],[0,1],[2,-3]])
    assert v.rank()==2 and sp.solve(v*sp.Matrix([a-1,b-1]),[a,b])=={a:1,b:1}
    return dict(bracket=str(bracket),common_cone='A_species B_species=1 for every scalar coupled to common ADM metric',scope='continuum scalar canonical ansatz; gravity bracket assumed standard, no exceptional derivation')

def deriv(a,N,scheme):
    if scheme=='spectral':
        k=np.fft.fftfreq(N,1/N)
        return np.stack([np.fft.ifft(1j*k.reshape(tuple(N if j==i else 1 for j in range(a.ndim)))*np.fft.fft(a,axis=i),axis=i).real if not np.iscomplexobj(a) else np.fft.ifft(1j*k.reshape(tuple(N if j==i else 1 for j in range(a.ndim)))*np.fft.fft(a,axis=i),axis=i) for i in range(3)],axis=-1)
    dx=2*np.pi/N
    return np.stack([(np.roll(a,-1,axis=i)-np.roll(a,1,axis=i))/(2*dx) for i in range(3)],axis=-1)
def field(N,seed):
    rng=np.random.default_rng(seed);grid=np.stack(np.meshgrid(*[2*np.pi*np.arange(N)/N]*3,indexing='ij'),axis=-1)
    h=np.zeros((N,N,N,3,3));v=np.zeros((N,N,N,3))
    modes=[p for p in product((-1,0,1),repeat=3) if any(p) and next(x for x in p if x)>0]+[(2,0,0),(0,2,0),(0,0,2),(2,1,0),(1,2,0),(0,1,2)]
    for k in modes:
        z=grid@np.array(k)
        A=rng.normal(size=(3,3));B=rng.normal(size=(3,3))
        h+=np.cos(z)[...,None,None]*(A+A.T)*.1+np.sin(z)[...,None,None]*(B+B.T)*.1
        v+=np.cos(z)[...,None]*rng.normal(size=3)*.1+np.sin(z)[...,None]*rng.normal(size=3)*.1
    return h,v
def terms(h,N,scheme):
    dh=deriv(h,N,scheme) # ... h_ab, derivative c
    # G1^a_bc=.5(d_b h_ac+d_c h_ab-d_a h_bc)
    G=(dh.swapaxes(-1,-2)+dh-dh.transpose(0,1,2,5,3,4))/2
    # Above last transpose maps G[a,b,c] to dh[b,c,a].
    G2=-np.einsum('...ad,...dbc->...abc',h,G)
    def pair(A,B):
        return np.einsum('...aib,...bja->...ij',A,B)-np.einsum('...aij,...bab->...ij',A,B)
    P=pair(G,G);L2=np.trace(P,axis1=-2,axis2=-1)
    C=np.trace(pair(G,G2)+pair(G2,G),axis1=-2,axis2=-1)
    vals=[L2,.5*np.trace(h,axis1=-2,axis2=-1)*L2,-np.einsum('...ij,...ij->...',h,P),C]
    return np.array([v.mean() for v in vals])
def row(N,seed,scheme):
    h,v=field(N,seed);dv=deriv(v,N,scheme);dh=deriv(h,N,scheme)
    d0=dv+dv.swapaxes(-1,-2)
    d1=np.einsum('...a,...ija->...ij',v,dh)+np.einsum('...aj,...ai->...ij',h,dv)+np.einsum('...ia,...aj->...ij',h,dv)
    # Complex step for polynomial integrated action.
    # FFT imaginary roundoff corrupts complex step; use exact polynomial
    # centered evaluations instead (quadratic and cubic).
    # Derivative of cubic = [8(f(h+d/2)-f(h-d/2))-(f(h+d)-f(h-d))]/6
    def direction(d):
        return (8*(terms(h+.5*d,N,scheme)-terms(h-.5*d,N,scheme))-(terms(h+d,N,scheme)-terms(h-d,N,scheme)))/6
    q=direction(d0);w=direction(d1)
    return np.r_[q[1:],w[0]],q[0]
def exact_mod():
    # Formal Laurent polynomial Fourier grid; 9 > maximum product
    # frequency 6 and all derivatives of products (frequency <=4).
    p=1009;N=9;z=next(x for x in range(2,p) if pow(x,9,p)==1 and pow(x,3,p)!=1)
    I=pow(N,-1,p);half=pow(2,-1,p)
    D=np.array([[I*sum(k*pow(z,((i-j)*k)%N,p) for k in range(-4,5))%p for j in range(N)] for i in range(N)],dtype=np.int64)
    def d(a):
        return np.stack([np.moveaxis(np.tensordot(D,np.moveaxis(a,i,0),axes=1)%p,0,i) for i in range(3)],axis=-1)
    def terms0(h):
        dh=d(h);G=(half*(dh.swapaxes(-1,-2)+dh-dh.transpose(0,1,2,5,3,4)))%p
        G2=-np.einsum('...ad,...dbc->...abc',h,G)%p
        def pair(A,B):return (np.einsum('...aib,...bja->...ij',A,B)-np.einsum('...aij,...bab->...ij',A,B))%p
        P=pair(G,G);L2=np.trace(P,axis1=-2,axis2=-1)%p;C=np.trace(pair(G,G2)+pair(G2,G),axis1=-2,axis2=-1)%p
        a=[L2,half*np.trace(h,axis1=-2,axis2=-1)*L2%p,-np.einsum('...ij,...ij->...',h,P)%p,C]
        return np.array([int(v.sum())*pow(I,3,p)%p for v in a],dtype=np.int64)
    rs=[];grid=list(product(range(N),repeat=3))
    for seed in range(6):
        rng=np.random.default_rng(800+seed);h=np.zeros((N,N,N,3,3),np.int64);v=np.zeros((N,N,N,3),np.int64)
        for k in list(product((-1,0,1),repeat=3))+[(2,0,0),(-2,0,0),(1,2,0),(-1,-2,0)]:
            mode=np.array([pow(z,sum(a*b for a,b in zip(k,x))%N,p) for x in grid]).reshape(N,N,N)
            A=rng.integers(0,p,size=(3,3));h=(h+mode[...,None,None]*(A+A.T))%p
            v=(v+mode[...,None]*rng.integers(0,p,size=3))%p
        dv=d(v);dh=d(h);d0=(dv+dv.swapaxes(-1,-2))%p
        d1=(np.einsum('...a,...ija->...ij',v,dh)+np.einsum('...aj,...ai->...ij',h,dv)+np.einsum('...ia,...aj->...ij',h,dv))%p
        def direct(t):
            return ((8*(terms0((h+half*t)%p)-terms0((h-half*t)%p))-(terms0((h+t)%p)-terms0((h-t)%p)))*pow(6,-1,p))%p
        a,b=direct(d0),direct(d1)
        assert a[0]==0
        r=[int(x) for x in a[1:]]+[int(b[0])]
        assert sum(r)%p==0;rs.append(r)
    from itertools import combinations
    dets=[(ix,int(sp.Matrix([rs[i][:3] for i in ix]).det())%p) for ix in combinations(range(6),3)]
    ix,det=next((ix,v) for ix,v in dets if v)
    return dict(prime=p,root_of_unity=z,ward_rows=rs,rank_minor_indices=ix,minor_determinant=det)
def run():
    rows=[row(11,410+i,'spectral') for i in range(12)]
    M=np.array([x[0] for x in rows]);free=max(abs(x[1]) for x in rows)
    assert free<1e-10
    assert np.max(abs(M.sum(1)))<1e-10,(M,free)
    fit,res,rank,sv=np.linalg.lstsq(M[:,:3],-M[:,3],rcond=None)
    assert np.max(abs(M[:,:3]@fit+M[:,3]))<1e-10
    scan=[]
    for N in (7,13,25,49):
        r,f=row(N,410,'central')
        scan.append(dict(N=N,free_Ward_defect=float(abs(f)),cubic_Ward_defect=float(abs(sum(r))),individual_terms=r.tolist()))
    return dict(matter=matter(),exact_modular_certificate=exact_mod(),cubic=dict(ward_rows=M.tolist(),rank=int(rank),singular_values=sv.tolist(),fit=fit.tolist(),
        spectral_free_residual=float(free),spectral_cubic_residual=float(np.max(abs(M.sum(1)))),finite_difference=scan,
        scope='3D spatial Einstein-Hilbert Gamma-Gamma integrated density; fixed nonlinear Lie derivative, three-term cubic ansatz; no full spacetime dynamical derivation or uniqueness beyond ansatz'))
if __name__=='__main__':print(json.dumps(run(),indent=2))
