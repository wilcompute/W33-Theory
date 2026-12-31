"""Relational square-root clock: locality, higher-body phases and exact time-noise codes.

Standalone: python clock.py (stdout JSON; numpy, mpmath).
All models are supplied finite systems; no claim of physical superluminal signals.
"""
from itertools import product
from math import comb, sqrt, sin, log2
import json
import numpy as np
import mpmath as mp
mp.mp.dps=70

def f(M,E):
    # rationalized to avoid subtracting two large square roots
    return 2 * sqrt(M)*E/(sqrt(M+E)+sqrt(M))

def f_mp(M,E):
    M,E=mp.mpf(M),mp.mpf(E)
    return 2*mp.sqrt(M)*E/(mp.sqrt(M+E)+mp.sqrt(M))

def delta(M,A,B):
    M,A,B=map(mp.mpf,[M,A,B])
    return float(f_mp(M,A+B)-f_mp(M,A)-f_mp(M,B))

def rho_B(v):
    a=v.reshape(2,2)
    return a.T @ a.conj()

def trace_dist(a,b):
    return np.linalg.eigvalsh(a-b).__abs__().sum()/2

def two_clock():
    X=np.array([[0,1],[1,0]])
    XA,XB=np.kron(X,np.eye(2)),np.kron(np.eye(2),X)
    plus=np.ones(4)/2
    rows=[];res=0
    for M,A,B in product((2.,8.,32.,128.,1024.),(.5,1.,3.),(.25,1.,2.)):
        e=np.array([f(M,x) for x in (0,B,A,A+B)])
        eta=delta(M,A,B)
        lower=A*B*sqrt(M)/(2*(M+A+B)**1.5)
        upper=A*B/(2*M)
        assert lower<=-eta<=upper
        for T in (0.1,1.,4.):
            U=np.diag(np.exp(-1j*T*e));psi=U@plus
            # concurrence for normalized pure two-qubit state
            concurrence=2*abs(np.linalg.det(psi.reshape(2,2)))
            b0=rho_B(U@np.array([1,1,0,0])/sqrt(2))
            b1=rho_B(U@np.array([0,0,1,1])/sqrt(2))
            distinguish=trace_dist(b0,b1)
            XA_t=U.conj().T@XA@U
            comm=np.linalg.norm(XA_t@XB-XB@XA_t,2)
            pred=abs(sin(T*eta/2))
            res=max(res,abs(concurrence-pred),abs(distinguish-pred),abs(comm-2*pred))
            assert res<2e-13
            if A==B==1 and T==1:
                rows.append(dict(M=M,eta=eta,local_distinguishability=distinguish,
                    concurrence=concurrence,commutator_norm=comm,upper=upper,lower=lower))
    return dict(cases=135,maximum_residual=res,examples=rows)

def many_body():
    # h(x)=sum_{S} c_S prod_{i in S}x_i, coefficients by exact Mobius
    # transform (computed at 70-digit precision).
    n=10; M=mp.mpf(16)
    rows=[]; max_res=mp.mpf(0); checks=0
    for r in range(1,n+1):
        coeff=sum((-1)**(r-k)*comb(r,k)*f_mp(M,k) for k in range(r+1))
        # integral over unit-hypercube of rth derivative; Laplace form
        # f(x) = sqrt(M/pi) int (1-e^-xt)e^-Mt t^-3/2 dt
        via=(-1)**(r-1)*mp.sqrt(M/mp.pi)*mp.quad(
            lambda t: mp.exp(-M*t)*(-mp.expm1(-t))**r/t**mp.mpf('1.5'),[0,1,mp.inf])
        max_res=max(max_res,abs(via-coeff));checks+=1
        assert ((-1)**(r-1))*coeff>0
        rows.append(dict(order=r,coefficient=float(coeff),number_of_terms=comb(n,r)))
    for w in range(n+1):
        a=sum(comb(w,r)*sum((-1)**(r-k)*comb(r,k)*f_mp(M,k) for k in range(r+1))
              for r in range(1,w+1))
        max_res=max(max_res,abs(a-f_mp(M,w)));checks+=1
    assert max_res<mp.mpf("1e-34")
    return dict(n=n,M=float(M),rows=rows,checks=checks,max_residual=float(max_res))

def extensive():
    # n-cell background M=mu*n. A controls n/2 independent cells in same
    # source energy eigenstate; receiver B has one unit-energy gap.
    rows=[]
    for mu in (0.5,1.,4.):
        for n in (8,32,128,512,2048,8192,32768):
            M=mu*n;A=n//2
            d=delta(M,A,1)
            local=delta(M,1,1)
            lim=(1+0.5/mu)**(-0.5)-1
            assert abs(d-lim)<1/M
            rows.append(dict(mu=mu,n=n,one_cell_eta=local,half_world_eta=d,
                half_world_distinguishability_T1=abs(sin(d/2)),
                thermodynamic_eta_limit=lim,thermodynamic_D_limit=abs(sin(lim/2))))
    return rows

def exact_clock_code():
    # Full unknown time action has Kraus span {projectors onto each distinct
    # energy sector}. KL implies dimension <= maximum sector degeneracy.
    # Example an active code with two independently resolvable sectors,
    # each carrying four logical basis states. Decoder is an isometry to a
    # two-dimensional syndrome times the logical space.
    n=4; d=2**n
    basis=list(product(range(2),repeat=n));w=np.array([sum(x) for x in basis])
    maps=[]
    for k in (1,2):
        j=np.where(w==k)[0][:4]
        maps.append(np.eye(d)[:,j])
    V0,V1=maps
    V=(V0+V1)/sqrt(2)
    W=np.column_stack((V0,V1))
    kl=[]
    for k in range(n+1):
        P=np.diag(w==k)
        z=V.T@P@V
        kl.append(float(np.linalg.norm(z-(0.5 if k in (1,2) else 0)*np.eye(4),2)))
    max_res=0
    E=np.array([f(8,x) for x in w])
    rng=np.random.default_rng(20261231)
    for t in np.linspace(-30,30,41):
        U=np.diag(np.exp(-1j*t*E))
        psi=rng.normal(size=4)+1j*rng.normal(size=4);psi/=np.linalg.norm(psi)
        out=(W.T@U@V@psi).reshape(2,4)
        recovered=out.T@out.conj()
        max_res=max(max_res,np.linalg.norm(recovered-np.outer(psi,psi.conj()),2))
    assert max(max_res,max(kl))<1e-12
    # exact integer generating function coefficients. In the equal-spacing
    # energies model, the central coefficient is the maximal dimension.
    rows=[]
    for q in (2,3):
        a=[1]
        for n in range(1,121):
            b=[0]*(len(a)+q-1)
            for i,v in enumerate(a):
                for j in range(q):b[i+j]+=v
            a=b
            if n in (4,8,16,32,40,64,120):
                c=a[len(a)//2]
                assert c==max(a) and sum(a)==q**n
                if q==2: assert c==comb(n,n//2)
                rows.append(dict(local_dimension=q,cells=n,code_dimension=c,
                    logical_bits=log2(c),lost_bits=n*log2(q)-log2(c)))
    return dict(KL_residual=max(kl),recovery_trials=41,recovered_state_max_residual=max_res,
                example_code_dimension=4,maximum_four_equal_qubit_code_dimension=6,
                equal_gap_capacity=rows)


def uncertain_clock():
    # A Gaussian error in the global time leaves conditional local beat
    # frequencies with different magnitudes and hence generally differs
    # from a common local-clock random phase.
    M=8.;A=3.;B=2.
    omega=(f(M,B),f(M,A+B)-f(M,A))
    rows=[]
    from numpy.polynomial.hermite import hermgauss
    x,w=hermgauss(80);w=w/sqrt(np.pi)
    max_res=0
    for T,sigma in product((0.,1.,4.),(0.,.1,.5,1.,2.)):
        z=np.array([np.exp(-1j*T*v-.5*sigma*sigma*v*v) for v in omega])
        # 80-node Gaussian quadrature, independently averages phases.
        quad=np.array([np.dot(w,np.exp(-1j*(T+sqrt(2)*sigma*x)*v)) for v in omega])
        max_res=max(max_res,float(np.max(abs(z-quad))))
        rows.append(dict(T=T,sigma=sigma,distinguishability=float(abs(z[0]-z[1])/2)))
    assert max_res<3e-13
    # Completely unknown time dephases total energy. Since f is injective,
    # the projectors are unchanged from those of additive H. Exact finite
    # average of shared local additive-energy rotations reproduces it.
    n=3;q=3; b=list(product(range(q),repeat=n));wgt=np.array([sum(x) for x in b])
    rng=np.random.default_rng(75); v=rng.normal(size=len(b))+1j*rng.normal(size=len(b));v/=np.linalg.norm(v)
    rho=np.outer(v,v.conj()); exact=rho*(wgt[:,None]==wgt[None,:])
    L=n*(q-1)+1
    average=np.zeros_like(rho)
    for j in range(L):
        local=np.diag(np.exp(-2j*np.pi*j*np.arange(q)/L))
        U=np.kron(np.kron(local,local),local)
        average+=U@rho@U.conj().T/L
    r=float(np.max(abs(average-exact)))
    assert r<1e-14
    return dict(conditional_frequencies=omega,quadrature_residual=max_res,examples=rows,
                full_dephasing_example_qutrits=n,shared_local_phases=L,full_dephasing_residual=r)


def clock_choice():
    # One constraint/history state, two covariant-style clock readouts.
    # On the positive branch p=sqrt(M+w), replacing p by P=p^2-M=w
    # changes the clock POVM. The finite clock uses exactly these spectral
    # labels, so Fourier measurement of P is a genuine complete basis.
    n=4;L=n+1;M=8.;d=2**n
    b=list(product(range(2),repeat=n));wgt=np.array([sum(x) for x in b])
    psi=np.ones(d,dtype=complex)/sqrt(d)
    history=np.zeros((L,d),complex)
    history[wgt,np.arange(d)]=psi
    reduced=history.T@history.conj()
    max_res=0.;linear_ent=[];volume_ent=[];probs=[]
    def schmidt_entropy(v):
        p=np.linalg.svd(v.reshape(4,4),compute_uv=False)**2
        return float(-sum(x*np.log2(x) for x in p if x>1e-26))
    for k in range(L):
        t=2*np.pi*k/L
        for label,energies in (('linear',np.arange(L)),('volume',np.array([f(M,w) for w in range(L)]))):
            ket=np.exp(1j*t*energies)/sqrt(L)
            cond=ket.conj()@history
            pr=float(np.vdot(cond,cond).real);cond/=sqrt(pr)
            target=np.exp(-1j*t*energies[wgt])*psi
            max_res=max(max_res,abs(pr-1/L),np.linalg.norm(cond-target))
            probs.append(pr)
            (linear_ent if label=='linear' else volume_ent).append(schmidt_entropy(cond))
            # Only the linear readings form a complete Fourier basis;
            # volume readings here tested as individual binary projections.
    clock_basis=np.exp(2j*np.pi*np.arange(L)[:,None]*np.arange(L)[None,:]/L)/sqrt(L)
    assert np.linalg.norm(clock_basis@clock_basis.conj().T-np.eye(L))<1e-14
    assert max(linear_ent)<1e-12 and max(volume_ent)>1e-3 and max_res<1e-13
    assert np.max(abs(reduced-np.outer(psi,psi.conj())*(wgt[:,None]==wgt[None,:])))<1e-14
    return dict(cells=n,clock_dimension=L,conditional_checks=2*L,maximum_residual=float(max_res),
                linear_clock_entropies=linear_ent,volume_clock_entropies=volume_ent,
                individual_projection_probability=probs[0])

if __name__=='__main__':
    print(json.dumps(dict(two_clock=two_clock(),higher_body=many_body(),
                         extensive=extensive(),uncertain_clock=uncertain_clock(),clock_choice=clock_choice(),clock_noise_code=exact_clock_code()),indent=2))
