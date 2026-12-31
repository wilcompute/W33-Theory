"""Exact local staggered scalar stress, matter normal bracket, and modular momentum calibration."""
import json
from collections import defaultdict
from itertools import combinations_with_replacement
import numpy as np
from scipy.special import ellipk

rng=np.random.default_rng(1315902)
def D(x,i,shift=0,a=1):
    return (np.roll(x,-1,i)-x)/a if not shift else (x-np.roll(x,1,i))/a
def A(x,i,shift=0):
    return (np.roll(x,-1,i)+x)/2 if not shift else (x+np.roll(x,1,i))/2
def fields(q,p,m,a,lam=0):
    d=q.ndim
    u=[D(q,i,a=a) for i in range(d)]
    v=[D(p,i,a=a) for i in range(d)]
    pd=sum(D(u[i],i,1,a) for i in range(d))-m*m*q-lam*q**3
    rho=p*p/2+m*m*q*q/2+lam*q**4/4+sum(A(x*x,i,1) for i,x in enumerate(u))/2
    S=[-A(p,i)*u[i] for i in range(d)]
    lag=(p*p-m*m*q*q-sum(A(x*x,i,1) for i,x in enumerate(u)))/2
    T=[[A(u[i],j,int(i==j))*A(u[j],i,int(i==j))+(lag if i==j else 0) for j in range(d)] for i in range(d)]
    rd=p*pd+(m*m*q+lam*q**3)*p+sum(A(u[i]*v[i],i,1) for i in range(d))
    Sd=[-A(pd,i)*u[i]-A(p,i)*v[i] for i in range(d)]
    return u,pd,rho,S,T,rd,Sd

def normal_grad(q,p,u,N,m,a,lam):
    g=N*(m*m*q+lam*q**3)-sum(D(A(N,i)*u[i],i,1,a) for i in range(q.ndim))
    return g,N*p

def maxabs(x):return float(np.max(np.abs(x)))
ward=[]; brackets=[]; gauge=[]
for d in (1,2,3):
    for L in (3,4,5,9):
        for a in (.3,1,2):
            for m in (0.,.37,2.):
                shape=(L,)*d
                q,p=rng.normal(size=(2,)+shape)
                u,pd,rho,S,T,rd,Sd=fields(q,p,m,a)
                e=rd+sum(D(S[i],i,1,a) for i in range(d))
                mom=[Sd[i]+sum(D(T[i][j],j,int(i!=j),a) for j in range(d)) for i in range(d)]
                err=max(maxabs(e),max(map(maxabs,mom)))
                sym=max(maxabs(T[i][j]-T[j][i]) for i in range(d) for j in range(d))
                assert err<1e-10 and sym<1e-12 and np.min(rho)>=0
                ward.append(dict(d=d,L=L,a=a,m=m,residual=err,symmetry=sym))
                # Linearized gauge coupling delta h_{μν} = d_μ xi_ν+d_ν xi_μ.
                # Integrating temporal part by parts, compare spatial stress variation with time derivative.
                xi=rng.normal(size=(d+1,)+shape)
                spatial=np.sum(sum(S[i]*D(xi[0],i,a=a) for i in range(d)))
                spatial+=np.sum(sum(T[i][j]*D(xi[i+1],j,int(i==j),a) for i in range(d) for j in range(d)))
                temporal=-np.sum(rho*0+rd*xi[0]+sum(Sd[i]*xi[i+1] for i in range(d)))
                ge=abs(spatial+temporal)
                assert ge<2e-9
                gauge.append(ge)
                for lam in (0,.4,2):
                    uf,_,_,Sf,_,_,_=fields(q,p,m,a,lam)
                    N,M=rng.normal(size=(2,)+shape)
                    nq,np_=normal_grad(q,p,uf,N,m,a,lam)
                    mq,mp=normal_grad(q,p,uf,M,m,a,lam)
                    pb=np.sum(nq*mp-np_*mq)
                    xiN=[A(N,i)*D(M,i,a=a)-A(M,i)*D(N,i,a=a) for i in range(d)]
                    pred=-sum(np.sum(xiN[i]*Sf[i]) for i in range(d))
                    be=abs(pb-pred)
                    assert be<1e-9
                    brackets.append(be)
# Plane wave exact flux: scalar momentum is central symbol, not staggered symbol.
waves=[]
for L in (8,11,16,31):
    for k_idx in range(1,L):
        for m in (.2,1,3):
            a=.73
            k=2*np.pi*k_idx/(a*L)
            st=2*np.sin(a*k/2)/a
            w=np.sqrt(m*m+st*st)
            x=a*np.arange(L)
            # Avoid special Nyquist standing waveform through generic time phase.
            q=np.cos(k*x-.37)
            p=w*np.sin(k*x-.37)
            _,_,rho,S,_,_,_=fields(q,p,m,a)
            total_E=rho.sum()
            total_P=S[0].sum()
            target=np.sin(k*a)/(a*w)
            assert abs(total_P/total_E-target)<1e-13
            waves.append(dict(L=L,k_index=k_idx,m=m,ratio=float(total_P/total_E),group_velocity=float(target),staggered_momentum=float(st),central_momentum=float(np.sin(a*k)/a)))
# Nonlinear onsite obstruction: finite nonzero total energy flux derivative.
# q=(0,1,2,c=2...) on a periodic ring, p=0.
nonlinear=[]
for L in (3,4,7,10):
    q=np.r_[0.,1.,np.full(L-2,2.)]; p=np.zeros(L)
    for lam in (0,.2,1):
        _,_,rho,S,T,rd,Sd=fields(q,p,.3,1,lam)
        actual=float(Sd[0].sum())
        target=lam*np.sum(q**3*(np.roll(q,-1)-np.roll(q,1))/2)
        assert abs(actual-target)<1e-12
        assert abs(actual+3*lam)<1e-12
        nonlinear.append(dict(L=L,lam=lam,total_flux_derivative=actual))
# CTM calibrated coherent momentum. Unit lattice spacing.
# Axial Fourier diagonalization leaves independent real cosine/sine chains;
# conjugate complex modes contribute the same squared norm with unitary FFT.
modular=[]
for L in (4,7,12):
    for m in (.15,.8,2.):
        nx=40
        q=np.zeros((nx,L,L)); p=np.zeros_like(q)
        q[12:20],p[12:20]=rng.normal(size=(2,8,L,L))
        _,pd,rho,S,T,rd,Sd=fields(q,p,m,1.)
        Q=np.fft.fftn(q,axes=(1,2),norm='ortho')
        P=np.fft.fftn(p,axes=(1,2),norm='ortho')
        Pd=np.fft.fftn(pd,axes=(1,2),norm='ortho')
        k=2*np.pi*np.fft.fftfreq(L)
        mu=m*m+4*np.sin(k[:,None]/2)**2+4*np.sin(k[None,:]/2)**2
        beta=4*ellipk(-mu/4)
        U=Q[1:]-Q[:-1]; V=P[1:]-P[:-1]
        flux=-np.real(np.conj((P[1:]+P[:-1])/2)*U).sum(axis=0)
        for b in (2,5,10):
            w=(np.arange(b,nx)-b+.5)[:,None,None]
            wb=(np.arange(b,nx-1)-b+1)[:,None,None]
            # Exact coherent relative entropy R=beta*K_B shift. Compute dot R directly.
            K=(w*(abs(P[b:])**2+mu*abs(Q[b:])**2)/2).sum(axis=0)+(wb*abs(U[b:])**2/2).sum(axis=0)
            Kdot=(w*np.real(np.conj(P[b:])*Pd[b:]+mu*np.conj(Q[b:])*P[b:])).sum(axis=0)+(wb*np.real(np.conj(U[b:])*V[b:])).sum(axis=0)
            R=beta*K
            Rdot=beta*Kdot
            recP=(Rdot/beta).sum()
            trueP=S[0].sum()
            # A unit movement of far-left cut recovers physical energy.
            K1=(w[1:]-1)*(abs(P[b+1:])**2+mu*abs(Q[b+1:])**2)/2
            K1=K1.sum(axis=0)+((wb[1:]-1)*abs(U[b+1:])**2/2).sum(axis=0)
            recE=((R-beta*K1)/beta).sum()
            err=max(abs(recP-trueP),abs(recE-rho.sum()),maxabs(Kdot-flux))
            assert err<1e-9
            modular.append(dict(L=L,m=m,cut=b,energy=float(rho.sum()),momentum=float(trueP),calibrated_momentum=float(recP),naive_momentum=float((Rdot/(2*np.pi)).sum()),residual=float(err)))

# Exact local polynomial Ward matrix for the fixed sine-translation charge.
# Translation orbit of a classical/Weyl symbol monomial is represented by
# sorted (offset,species) factors with minimum spatial offset set to zero.
def canonical(items):
    r=min(a for a,b in items)
    return tuple(sorted((a-r,b) for a,b in items))
def orbit_columns(degree,R,species):
    return [c for c in combinations_with_replacement([(r,b) for r in range(R+1) for b in range(species)],degree) if c[0][0]==0]
def ward_column(c):
    col=defaultdict(int)
    for i,(r,b) in enumerate(c):
        for off in (-1,1):
            terms=list(c); terms[i]=(r+off,b)
            col[canonical(terms)]+=off
    return {k:v for k,v in col.items() if v}
def rank_mod(columns,prime=1000003):
    basis={}
    for column in columns:
        c={k:v%prime for k,v in column.items() if v%prime}
        while c:
            pivot=min(c)
            if pivot not in basis:
                inv=pow(c[pivot],-1,prime)
                basis[pivot]={k:v*inv%prime for k,v in c.items()}
                break
            f=c[pivot]
            for k,v in basis[pivot].items():
                val=(c.get(k,0)-f*v)%prime
                if val:c[k]=val
                elif k in c:del c[k]
    return len(basis)

poly=[]
for n in (2,3,4,5):
    for R in (0,1,2,3):
        for species in (1,2):
            columns=orbit_columns(n,R,species)
            wc=[ward_column(c) for c in columns]
            r=rank_mod(wc)
            assert r==(0 if n==2 else len(columns))
            poly.append(dict(degree=n,range=R,species=species,columns=len(columns),rank_mod_1000003=r,nullity=len(columns)-r))

# Resonant Umklapp obstruction to *deforming* the conserved free momentum.
# |2_k> and |2_-k> are exact degenerate H0 states for k a=pi/2.
# The full quartic matrix element can be computed with just these two modes:
# every contributing operator must change both occupied modes twice.
umklapp=[]
dim=5
ann=np.diag(np.sqrt(np.arange(1,dim)),1)
ap=np.kron(ann,np.eye(dim)); am=np.kron(np.eye(dim),ann)
for L in (4,8,12,20):
    for a in (.5,1,2.):
        for m in (.2,1.):
            w=np.sqrt(m*m+2/(a*a))
            VE=np.zeros((dim*dim,dim*dim),complex)
            for x in range(L):
                Q=(ap*np.exp(1j*np.pi*x/2)+am*np.exp(-1j*np.pi*x/2))
                Q=(Q+Q.conj().T)/np.sqrt(2*w*L)
                VE+=np.linalg.matrix_power(Q,4)/4
            mat=VE[2,2*dim]
            expect=3/(4*w*w*L)
            residual=4*abs(mat)/a
            assert abs(mat-expect)<1e-13
            umklapp.append(dict(L=L,a=a,m=m,omega=float(w),V_element=float(mat.real),commutator_residual=float(residual)))
out=dict(umklapp_controls=len(umklapp),umklapp=umklapp,polynomial_controls=len(poly),polynomial_columns=sum(x["columns"] for x in poly),polynomial=poly,ward_controls=len(ward),ward_max=max(x["residual"] for x in ward),symmetry_max=max(x["symmetry"] for x in ward),gauge_variation_controls=len(gauge),gauge_variation_max=max(gauge),normal_bracket_controls=len(brackets),normal_bracket_max=max(brackets),plane_wave_controls=len(waves),plane_waves=waves,nonlinear_cases=nonlinear,modular_controls=len(modular),modular_max=max(x["residual"] for x in modular),modular=modular)
print(json.dumps(out,indent=2))
