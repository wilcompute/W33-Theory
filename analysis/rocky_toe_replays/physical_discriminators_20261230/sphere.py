#!/usr/bin/env python3
"""Exact weighted Hopf-quadrature S3 McKay chain, soft kernel locality and UV obstruction."""
import itertools as it
import json, math
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigvalsh
from scipy.special import betaln

def hopf(p):
    # integrates real coordinate polynomials of degree 2p+3 exactly
    n=(p+3)//2
    m=2*p+4
    t,w=leggauss(n);t=(1+t)/2;w=w/2
    ph=2*np.pi*np.arange(m)/m
    f,g=np.meshgrid(ph,ph,indexing='ij')
    v=np.array([np.stack([np.sqrt(z)*np.cos(f),np.sqrt(z)*np.sin(f),
                np.sqrt(1-z)*np.cos(g),np.sqrt(1-z)*np.sin(g)],axis=-1)
                for z in t]).reshape(-1,4)
    w=np.repeat(w/m**2,m*m)
    alpha=np.sort(np.arcsin(np.sqrt(t)))
    rad=max(alpha[0],np.pi/2-alpha[-1],np.max(np.diff(alpha),initial=0)/2)+np.pi/m
    return v,w,rad

def rho(v):
    a,b,c,d=v.T
    return np.stack([a-1j*d,-c-1j*b,c-1j*b,a+1j*d],axis=-1).reshape(-1,2,2)

def ico():
    phi=(1+np.sqrt(5))/2
    v=[s*np.eye(4)[i] for s in [-1,1] for i in range(4)]
    v += [np.array(s)/2 for s in it.product([-1,1],repeat=4)]
    base=np.array([0,1,phi,1/phi])/2
    for p in it.permutations(range(4)):
        if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2: continue
        for s in it.product([-1,1],repeat=3):
            x=np.array([0,*s])*base
            v.append(x[list(p)])
    return np.asarray(v)

def qleft(a,b):
    return np.column_stack((a[0]*b[:,0]-b[:,1:]@a[1:],a[0]*b[:,1:]+b[:,0,None]*a[1:]+np.cross(a[1:],b[:,1:])))

def lams(p):
    out=[1.]
    for l in range(p):
        out.append(out[-1]*(p-l)/(p+l+3))
    return np.array(out+[0.])

def twist(M,v):
    U=rho(v)
    blocks=np.einsum('nai,maj->nmij', U.conj(),U)
    return (M[:,:,None,None]*blocks).transpose(0,2,1,3).reshape(2*len(M),2*len(M))

def dotcalc(p):
    q,w,cover=hopf(p);N=len(q)
    X=np.clip(q@q.T,-1,1);sw=np.sqrt(w[:,None]*w[None,:])
    # normalized polynomial zonal kernel, independent normalization
    norm=np.exp(betaln(p+1.5,1.5)-betaln(1.5,1.5))
    raw=((1+X)/2)**p/norm
    A=sw*raw
    # Haar-moment normalization no row fitting
    rows=raw@w
    assert np.max(abs(rows-1))<1e-11
    lam=lams(p)
    # projectors via S3 Gegenbauer C_l^1 = Chebyshev U_l
    U0=np.ones_like(X);U1=2*X
    P=[sw]
    for l in range(1,p+2):
        P.append((l+1)*sw*U1)
        U0,U1=U1,2*X*U1-U0
    pp=max(np.linalg.norm(Pl@Pl-Pl) for Pl in P)
    pe=max(np.linalg.norm(P[i]@P[j]) for i in range(len(P)) for j in range(i))
    reconstruct=np.max(abs(A-sum(a*B for a,B in zip(lam,P))))
    assert max(pp,pe,reconstruct)<1e-8
    overlaps=np.array([[np.sum(a*b*2*X) for b in P] for a in P])
    mult=np.array([[(i+1)*(j+1) if abs(i-j)==1 else 0 for j in range(p+2)] for i in range(p+2)])
    joint=np.max(abs(overlaps-mult));assert joint<1e-8
    K=np.kron(A,np.eye(2));B=twist(A,q)
    comm=np.linalg.norm(K@B-B@K)
    D=(p+3)*(B-K)/2
    es=eigvalsh(D)
    energies=(p+3)/2*(lam[:-1]-lam[1:])
    # finite support active dimensions even when individual low/high energies coincide
    expected=np.concatenate([np.repeat([e,-e],(l+1)*(l+2)) for l,e in enumerate(energies)])
    null=2*N-len(expected)
    expected=np.sort(np.r_[expected,np.zeros(null)])
    spec=np.max(abs(es-expected));assert comm<1e-8 and spec<1e-8
    # exact spectral repair: interpolation value F(λ_l)=l(l+2)/2 (incl λ_{p+1}=0).
    # build scalar function from known exact projectors, f(0) on ambient null.
    Le=np.arange(p+1)*(np.arange(p+1)+2)/2
    Lout=(p+1)*(p+3)/2
    F=Lout*np.eye(N)+sum((r-Lout)*a for r,a in zip(Le,P[:p+1]))
    repaired=twist(F,q)-np.kron(F,np.eye(2))
    norm_spec=eigvalsh(repaired)
    target=np.concatenate([np.repeat([l+1.5,-l-1.5],(l+1)*(l+2)) for l in range(p+1)])
    normspec=np.max(abs(norm_spec-np.sort(np.r_[target,np.zeros(null)])))
    assert normspec<1e-8
    # joint null projector (K,B both zero) exactly from their range projectors
    R=sum(P[:p+1]);Rk=np.kron(R,np.eye(2));Rb=twist(R,q)
    nullP=np.eye(2*N)-Rk-Rb+Rk@Rb
    assert abs(nullP.trace().real-null)<1e-7 and np.linalg.norm(nullP@nullP-nullP)<1e-7
    # lift only unphysical joint-null modes; this is explicitly nonlocal
    repaired+= (p+5)*nullP
    repaired_es=eigvalsh(repaired)
    gaprepair=np.max(abs(repaired_es-np.sort(np.r_[target,np.full(null,p+5)])));assert gaprepair<1e-8
    # Local doubled Wilson comparator: intentionally doubles the spinor species.
    Wop=(p+3)/2*((1+lam[1])*np.eye(2*N)-K-B)
    Wl=(p+3)/2*(1+lam[1]-lam[:-1]-lam[1:])
    doubled_branch=np.sqrt(energies**2+Wl**2/p)
    doubled_null=(p+1.5)/np.sqrt(p)
    doubled_spec=None
    if p<=3:
        Hd=np.kron(D,np.diag([1.,-1.]))+np.kron(Wop/np.sqrt(p),np.array([[0.,1.],[1.,0.]]))
        d_expected=np.concatenate([np.repeat([e,-e],2*(l+1)*(l+2)) for l,e in enumerate(doubled_branch)])
        d_expected=np.sort(np.r_[d_expected,np.full(null,doubled_null),np.full(null,-doubled_null)])
        doubled_spec=float(np.max(abs(eigvalsh(Hd)-d_expected)))
        assert doubled_spec<1e-8
    tailraw=max(np.sum(raw*(X<np.cos(np.pi/3))*w[None,:],axis=1))
    tailbound=(.75)**p/norm
    assert tailraw<=tailbound+1e-10
    return dict(p=p,sites=N,quadrature_degree=2*p+3,cover_upper=float(cover),
      row_error=float(np.max(abs(rows-1))),projector_error=float(pp),orthogonality_error=float(pe),
      scalar_reconstruct_error=float(reconstruct),joint_trace_error=float(joint),commutator_norm=float(comm),
      full_spin_spectrum_error=float(spec),kernel_eigenvalues=lam.tolist(),signed_branch_abs=energies.tolist(),
      total_joint_null=int(null),uv_branch_multiplicity=2*(p+1)*(p+2),
      spectral_repair_error=float(normspec),complete_repair_error=float(gaprepair),
      bare_smallest_nonzero=float(min(energies)),tail_pi3=float(tailraw),tail_bound_pi3=float(tailbound),
      doubled_branch_abs=doubled_branch.tolist(),doubled_null_abs=float(doubled_null),
      doubled_full_spectrum_error=doubled_spec)

def equivariant_check(p):
    # actually form the symmetrized cloud with orbit weights; retain duplicates as labelled ports
    v,w,cover=hopf(p);G=ico()
    Q=np.vstack([qleft(g,v) for g in G]); W=np.tile(w/120,120)
    rng=np.random.default_rng(600)
    C=rng.normal(size=(16,4));C/=np.linalg.norm(C,axis=1)[:,None]
    X=np.clip(C@Q.T,-1,1)
    norm=np.exp(betaln(p+1.5,1.5)-betaln(1.5,1.5))
    raw=((1+X)/2)**p/norm
    rows=raw@W
    # on the defining (l=1) harmonic, exact eigenvalue from quadrature
    first=raw@(W[:,None]*Q)
    err=max(np.max(abs(rows-1)),np.max(abs(first-(p/(p+3))*C)))
    # full U_l integral for degrees l<=2p+2 (exact spherical moments)
    U0=np.ones_like(X);U1=2*X;momerr=0
    for l in range(1,2*p+3):
        momerr=max(momerr,np.max(abs(U1@W)))
        U0,U1=U1,2*X*U1-U0
    assert max(err,momerr)<1e-9
    base=np.max(v@C.T,axis=0)
    after=np.max(Q@C.T,axis=0)
    assert np.min(after-base)>-1e-10
    return dict(p=p,orbit_count=len(v),labelled_sites=len(Q),degree=2*p+3,
      random_center_row_and_first_harmonic_error=float(err),higher_moment_error=float(momerr),
      largest_sampled_nearest_angle_before=float(np.arccos(np.clip(base,-1,1)).max()),
      largest_sampled_nearest_angle_after=float(np.arccos(np.clip(after,-1,1)).max()))

def asymptotics():
    out=[]
    for p in [8,16,32,64,128,256]:
        lam=lams(p)
        es=(p+3)/2*(lam[:-1]-lam[1:])
        # λ_p is reciprocal binomial, use logs to avoid underflow if expanded
        loglam=-math.log(math.comb(2*p+2,p))
        assert abs(loglam-math.log(lam[p]))<1e-10
        # Lower derivative for exact spectral repair f: f(0)−f(λ_p)=p+3/2.
        logder=math.log(p+1.5)-loglam
        Wl=(p+3)/2*(1+lam[1]-lam[:-1]-lam[1:])
        Wbranch=np.sqrt(es**2+Wl**2/p)
        ultraviolet_cut=max(1,int(p**.25))
        ubound=min((ultraviolet_cut+1.5)/4,np.sqrt(p)/2)
        high_min=float(min(Wbranch[ultraviolet_cut:].min(),(p+1.5)/np.sqrt(p)))
        assert high_min>=ubound-1e-9
        out.append(dict(p=p,doubled_low_energies=Wbranch[:4].tolist(),
                        doubled_uv_energy=float(Wbranch[-1]),
                        doubled_null_abs=float((p+1.5)/np.sqrt(p)),
                        doubled_high_min=high_min,
                        doubled_cut=ultraviolet_cut,doubled_high_bound=float(ubound),
                        low_exact_energies=(np.arange(4)+1.5).tolist(),
                        low_bare_energies=es[:4].tolist(),uv_energy=float(es[-1]),
                        log10_lambda_p=loglam/math.log(10),log10_required_repair_slope=logder/math.log(10),
                        uv_signed_multiplicity=2*(p+1)*(p+2)))
    return out

if __name__=='__main__':
    out=dict(mesh=[dotcalc(p) for p in [1,2,3,4,5]],equivariant_mesh=[equivariant_check(p) for p in [2,6]],
      large_p=asymptotics())
    print(json.dumps(out,indent=2))
