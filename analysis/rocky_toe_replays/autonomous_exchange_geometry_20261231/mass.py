"""Winding zero-mode transport, chiral doubling and exact local multiplication bounds."""
import json
import numpy as np
from scipy.special import kv
from scipy.linalg import eigh
from itertools import product
S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1.,-1.])]
I2=np.eye(2)
mu=np.sqrt(2*1.3046951647058442) # numerical local first positive level from prior spectral comparator
def internal():
    # Exact finite comparator with 3 negative chirality zeros and two +/- massive pairs.
    # Physical all-mode theorem applies to unbounded Q; this retains 7 states faithfully algebraically.
    C=np.diag([-1.,-1.,-1.,1.,-1.,1.,-1.])
    Q=np.zeros((7,7),complex)
    Q[3,4]=Q[4,3]=mu;Q[5,6]=Q[6,5]=2*mu
    P=np.diag([1.,1.,1.,0.,0.,0.,0.])
    assert np.max(abs(C@Q+Q@C))==0 and np.max(abs(Q@P))==0
    return C,Q,P

def su3(rng):
    A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));U,_=np.linalg.qr(A);U[:,0]/=np.linalg.det(U);return U
def random_static_links(L=3):
    rng=np.random.default_rng(657);C,Q,P=internal();N=L**3;d=7
    ids=np.arange(N).reshape([L]*3)
    T=[];links=[]
    for j in range(3):
        M=np.zeros((N*d,N*d),complex);ll=[]
        for x,y in zip(ids.ravel(),np.roll(ids,-1,axis=j).ravel()):
            U=np.eye(d,dtype=complex);U[:3,:3]=su3(rng);ll.append(U)
            M[x*d:(x+1)*d,y*d:(y+1)*d]=U
        assert np.max(abs(M@M.conj().T-np.eye(N*d)))<1e-12
        T.append(M);links.append(ll)
    D=sum(np.kron(s,(t-t.conj().T)/(2j)) for s,t in zip(S,T))
    CC=np.kron(np.eye(2*N),C);QQ=np.kron(np.eye(2*N),Q);PP=np.kron(np.eye(2*N),P)
    H=D@CC+QQ
    res=np.max(abs(H@H-D@D-QQ@QQ))
    assert res<1e-10 and np.max(abs(H@PP-PP@H))<1e-10
    inds=np.flatnonzero(np.diag(PP))
    A=H[np.ix_(inds,inds)];B=D[np.ix_(inds,inds)]
    assert np.max(abs(A+B))<1e-12
    massive=np.flatnonzero(1-np.diag(PP))
    em=eigh(H[np.ix_(massive,massive)],eigvals_only=True)
    assert np.min(abs(em))>=mu-1e-10
    # compare exact massive spectral branches to covariant derivative squared
    e2=eigh((D@D+QQ@QQ)[np.ix_(massive,massive)],eigvals_only=True)
    spec=float(np.max(abs(np.sort(em**2)-e2)));assert spec<1e-9
    # arbitrary site-dependent SU3 conjugates links/hopping, leaves Q,C unchanged
    Usite=np.zeros((N*d,N*d),complex)
    for x in range(N):
        U=np.eye(d,dtype=complex);U[:3,:3]=su3(rng);Usite[x*d:(x+1)*d,x*d:(x+1)*d]=U
    transformed=[Usite@t@Usite.conj().T for t in T]
    D2=sum(np.kron(s,(t-t.conj().T)/(2j)) for s,t in zip(S,transformed));H2=D2@CC+QQ
    UV=np.kron(I2,Usite);cov=float(np.max(abs(H2-UV@H@UV.conj().T)));assert cov<1e-12
    return dict(L=L,dimension=H.shape[0],zero_flavor_sector_dimension=len(inds),square_residual=float(res),
                massive_gap=float(np.min(abs(em))),massive_spectral_residual=spec,covariance_residual=cov)

def wilson_obstruction():
    rng=np.random.default_rng(17);C,Q,P=internal()
    pos=np.flatnonzero(np.diag(C)>0);neg=np.flatnonzero(np.diag(C)<0)
    B=np.zeros((7,7),complex);R=rng.normal(size=(len(pos),len(neg)))+1j*rng.normal(size=(len(pos),len(neg)))
    B[np.ix_(pos,neg)]=R;B[np.ix_(neg,pos)]=R.conj().T
    assert np.max(abs(B@C+C@B))<1e-15
    rows=[]
    for bits in product([0,1],repeat=3):
        k=np.pi*np.array(bits);r=np.sum(1-np.cos(k))
        q=Q+r*B;D=sum(np.sin(x)*s for x,s in zip(k,S))
        H=np.kron(D,C)+np.kron(I2,q)
        e=eigh(H,eigvals_only=True);zeros=np.sum(abs(e)<1e-10)
        assert zeros>=6
        # at zero node, all internal zeros are C=-1; check each Wilson q
        vals,vec=eigh(q);U=vec[:,abs(vals)<1e-10]
        assert U.shape[1]==3
        assert np.max(abs(U.conj().T@C@U+np.eye(3)))<1e-10
        rows.append(dict(bits=list(bits),Wilson_r=float(r),internal_nullity=U.shape[1],physical_zero_dimension=int(zeros),node_chirality=(-1)**(sum(bits)+1)))
    assert sum(x['node_chirality'] for x in rows)==0
    # algebraic continuum anomaly of one complex fundamental SU3 Weyl multiplet
    T8=np.diag([1.,1.,-2.])/(2*np.sqrt(3))
    anomaly=float(np.trace(T8@T8@T8))
    return dict(corners=rows,unweighted_node_chirality_sum=0,Tr_T8_cubed=anomaly)

def zero_evaluation(n,nr,ntheta):
    nu=np.array([(n-l)/(n+1) for l in range(n)])
    c=n/(n+1); l=np.arange(n);m=l-n+1
    lr=np.linspace(-60,4.3,nr);rho=np.exp(lr)
    p=n+1;fact=p**(2/(n+1))/(n+1)
    norm=2*np.pi*fact*np.pi/(2*np.sin(np.pi*nu))
    F=rho[:,None]**c*kv(nu[None,:],rho[:,None])/np.sqrt(norm)[None,:]
    H=rho[:,None]**c*kv(1-nu[None,:],rho[:,None])/np.sqrt(norm)[None,:]
    theta=np.arange(ntheta)*2*np.pi/ntheta
    E=np.stack(np.broadcast_arrays(F[:,None,:]*np.exp(1j*theta[:,None]*l[None,:]),1j*H[:,None,:]*np.exp(1j*theta[:,None]*m[None,:])),axis=-2)
    # quadrature weights r dr dtheta = fact rho^(2/(n+1)) dlogrho dtheta
    w=fact*rho**(2/(n+1))*(lr[1]-lr[0])*(2*np.pi/ntheta)
    w[[0,-1]]*=.5
    return E,w

def procrustes(n,nr=640,ntheta=128):
    E,w=zero_evaluation(n,nr,ntheta)
    I=np.eye(n);omega=np.exp(2j*np.pi/n)
    targets={'identity':I,'cyclic_shift':np.roll(I,1,axis=0),'clock':np.diag(omega**np.arange(n)),
             'fourier':omega**np.outer(np.arange(n),np.arange(n))/np.sqrt(n)}
    if n==3:targets['SU3_diag']=np.diag([1.,1j,-1j])
    # sum singular values for 2x2 via sqrt(||M||F²+2|det M|), exact.
    norm=float(np.sum(w*np.sum(abs(E)**2,axis=(1,2,3))))
    vals={}
    for name,V in targets.items():
        M=E@V@np.swapaxes(E.conj(),-1,-2)
        det=M[...,0,0]*M[...,1,1]-M[...,0,1]*M[...,1,0]
        nuc=np.sqrt(np.sum(abs(M)**2,axis=(-2,-1))+2*abs(det))
        val=float(np.sum(w*np.sum(nuc,axis=1))/n)
        vals[name]=dict(overlap=val,entanglement_fidelity_upper=val*val,summed_HS_error=2*n*(1-val))
        if name=='identity':assert abs(val-1)<1e-5
        else:assert val<.99999
    return dict(n=n,nr=nr,ntheta=ntheta,mode_norm_sum=norm,targets=vals)
def gram_commutant(n):
    # At a single positive radius, full angle family has scalar commutant.
    rho=.7;nu=(n-np.arange(n))/(n+1);f=rho**(n/(n+1))*kv(nu,rho)*np.sqrt(np.sin(np.pi*nu))
    h=rho**(n/(n+1))*kv(1-nu,rho)*np.sqrt(np.sin(np.pi*nu))
    G=np.outer(f,f)+np.outer(h,h)
    # DFT extracts positive diagonals exact in algebra, finite numerical rank.
    rows=[]
    for a in range(2*n-1):
        phase=np.exp(2j*np.pi*a*np.arange(n)/(2*n-1))
        M=np.diag(phase).conj()@G@np.diag(phase)
        rows.append(np.kron(np.eye(n),M)-np.kron(M.T,np.eye(n)))
    sv=np.linalg.svd(np.vstack(rows),compute_uv=False);rank=np.sum(sv>1e-10)
    assert rank==n*n-1
    return dict(n=n,rank=int(rank),nullity=n*n-int(rank),min_nonzero=float(sv[-2]))
def geometric_u1():
    # Exact angular selection: J_-=L_z+(1-n)σ3/2 and J_+=L_z+(1+n)σ3/2.
    cases=0;charges=[]
    for n in range(1,9):
        # twice charges integer. D entries W, p_-, p_+, -W* shift +n,-1,+1,-n.
        offsets_plus=[1+n,-1-n];offsets_minus=[1-n,n-1]
        shifts=[[n,-1],[1,-n]]
        for l in range(-10,11):
            for i in range(2):
                for j in range(2):
                    assert 2*(l+shifts[i][j])+offsets_minus[i]==2*l+offsets_plus[j]
                    cases+=1
        doubled=[2*l-(n-1) for l in range(n)]
        assert sum(doubled)==0 and sum(q**3 for q in doubled)==0
        charges.append(dict(n=n,twice_charge=doubled,mixed_sum=sum(doubled),cubic_sum=sum(q**3 for q in doubled)))
    C,Q,P=internal();J=np.diag([-1.,0.,1.,2.,2.,-2.,-2.])
    assert np.max(abs(J@Q-Q@J))==0 and np.max(abs(J@C-C@J))==0
    # Random U(1) links on a 1D ring plus physical Pauli direction, block-paired tower charges.
    rng=np.random.default_rng(54);N=8;D=np.zeros((N*7,N*7),complex)
    for x in range(N):
        y=(x+1)%N;U=np.diag(np.exp(1j*rng.uniform(-np.pi,np.pi)*np.diag(J)))
        D[x*7:(x+1)*7,y*7:(y+1)*7]=U
    D=np.kron(S[0],(D-D.conj().T)/(2j))
    CC=np.kron(np.eye(2*N),C);QQ=np.kron(np.eye(2*N),Q);PP=np.kron(np.eye(2*N),P)
    H=D@CC+QQ;res=float(np.max(abs(H@H-D@D-QQ@QQ)))
    mi=np.flatnonzero(1-np.diag(PP));g=float(np.min(abs(eigh(H[np.ix_(mi,mi)],eigvals_only=True))))
    assert res<1e-12 and g>=mu-1e-10
    return dict(angular_intertwining_identities=cases,charge_anomalies=charges,ring_dimension=H.shape[0],square_residual=res,massive_gap=g)
def cone_and_jumps():
    C,Q,P=internal();G=np.array([[1.4,.2,.1],[.2,1.2,-.15],[.1,-.15,.9]])
    L=np.linalg.cholesky(G).T # D=σ·Lk gives |Lk|²=k^T Gk
    rng=np.random.default_rng(77);res=0.
    for k in rng.normal(size=(48,3)):
        D=sum(z*s for z,s in zip(L@k,S));H=np.kron(D,C)+np.kron(I2,Q)
        E=eigh(H,eigvals_only=True)
        expected=[]
        for e in [0,0,0,mu,mu,2*mu,2*mu]:expected.extend([-np.sqrt(k@G@k+e*e),np.sqrt(k@G@k+e*e)])
        res=max(res,np.max(abs(E-np.sort(expected))))
    assert res<1e-10
    # Floquet alias warning from local mass tower with asymptotic unbounded spectrum:
    # no universal period avoids a selected massive level crossing quasi-zero; exact alias at dt=2pi/mu.
    dt=2*np.pi/mu
    alias=abs(np.exp(-1j*mu*dt)-1)
    return dict(metric=G.tolist(),momenta=48,max_dispersion_residual=float(res),selected_alias_period=float(dt),alias_residual=float(alias))
if __name__=='__main__':
    a=procrustes(3,1024,128);b=procrustes(3,2048,256)
    err=max(abs(a['targets'][k]['overlap']-b['targets'][k]['overlap']) for k in a['targets'])
    print(json.dumps(dict(gauge=random_static_links(),wilson=wilson_obstruction(),procrustes=[a,b],quadrature_overlap_convergence=float(err),
          gram_commutants=[gram_commutant(n) for n in range(2,7)],metric_dispersion=cone_and_jumps(),geometric_u1=geometric_u1()),indent=2))
