"""Absolute Dimer vacuum stress via local supersymmetric completion.
Tests exact gaussian covariance derivatives, soft boson mismatch, complex realification,
gap regulator, and frequency-dependent dimer strain. Dimensionless supplied models.
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigh

HERE=Path(__file__).resolve().parent
RNG=np.random.default_rng(20270102)

def parent(A,N,t,K=1.):
    n=len(N); O=np.zeros_like(A); T=np.diag(t*N); D=np.diag(K*N)
    B=t*A*np.add.outer(N,N)/2
    return np.block([[O,T,O],[T,O,D],[O,D,B]])

def paired(A,N,t,soft=0.):
    H=parent(A,N,t); m=np.tile(N,3)
    s=np.sqrt(m); W=H/np.outer(s,s)
    P=W@(m[:,None]*W)
    # Optional positive stiffness on central coordinates only.
    P+=np.diag(np.r_[soft**2*N, np.zeros(2*len(N))])
    M=np.diag(m)
    val,U=eigh(H); absH=(U*abs(val))@U.T
    lam,V=eigh(P*np.outer(s,s))
    wb=np.sqrt(np.maximum(lam,0))
    return H,M,P,val,U,absH,wb

def linear():
    results=[]; maxima=np.zeros(5)
    for n in (2,4,6,8):
      for t in (.1,.03,.01):
        R=RNG.normal(size=(n,n)); A=(R+R.T)/2; np.fill_diagonal(A,0)
        # arbitrary trace-zero target and local lapse, plus symmetric off-diagonal strain
        N=RNG.uniform(.7,1.3,n); R=RNG.normal(size=(n,n)); G=(R+R.T)/2;np.fill_diagonal(G,0)
        H,M,P,val,U,absH,wb=paired(A,N,t)
        # eigenvalues of H^2 may lose relative accuracy for tiny gaps: test matrix identity and use exact |H|.
        s=np.sqrt(np.diag(M)); invM=np.diag(1/s)
        X=np.diag(s)@np.linalg.solve(absH,np.diag(s))/2
        C=invM@absH@invM/2
        # occupancy and actual vacuum energy
        neg=U[:,val<0]; F=neg@neg.T; Zf=float(sum(val[val<0])); Zb=float(sum(abs(val))/2)
        assert abs(np.trace(H))<1e-12
        # dM, dP in actual physical coordinates (analytical expression, not FD cancellation)
        Dm=[]; Dp=[]; Dh=[]
        for i in range(n+1):
            dN=np.zeros(n); dA=np.zeros_like(A)
            if i<n: dN[i]=1.
            else: dA=G
            dH=parent(A,dN,t)+parent(dA,N,t)-parent(np.zeros_like(A),N,t)
            dM=np.diag(np.tile(dN,3)); W=H/np.outer(s,s)
            ds=np.diag(dM)/np.diag(M)
            dW=dH/np.outer(s,s)-W*np.add.outer(ds,ds)/2
            dP=dW@M@W+W@dM@W+W@M@dW
            Dm.append(dM);Dp.append(dP);Dh.append(dH)
        dF=np.array([np.trace(F@q)-np.trace(q)/2 for q in Dh])
        dB=np.array([(np.trace(C@r)+np.trace(X@q))/2 for r,q in zip(Dm,Dp)])
        eidx=np.where(val>0)[0][0]; u=U[:,eidx]; E=val[eidx]
        # Boson excitation covariance increases by exactly one quantum amplitude.
        dx=np.outer(s*u,s*u)/E; dp=np.outer(u/s,u/s)*E
        deB=np.array([(np.trace(dp@r)+np.trace(dx@q))/2 for r,q in zip(Dm,Dp)])
        deF=np.array([u@r@u for r in Dh])
        # analytic cancellation residual suffers conditioning for tiny gaps; exact expressions derived in README.
        err=np.array([abs(Zf+Zb), np.max(abs(dF+dB)), np.max(abs(deF-deB)), abs(N@deF[:-1]-E),
                      np.max(abs(P*np.outer(s,s)-H@H))])
        maxima=np.maximum(maxima,err)
        assert err[0]<1e-11 and err[1]<2e-6 and err[2]<2e-8 and err[3]<1e-11 and err[4]<1e-12,err
        results.append(dict(n=n,t=t,unpaired_vacuum_energy=Zf,paired_vacuum_energy=float(Zf+Zb),
              fermion_vacuum_stress=dF.tolist(),boson_vacuum_stress=dB.tolist(),gap=float(E),
              fermion_excitation_stress=deF.tolist(),boson_excitation_stress=deB.tolist(),residuals=err.tolist()))
    return dict(cases=results,max_residuals=maxima.tolist())

def soft():
    rows=[]
    # Real trace-zero paired target, cubic modes ±a. Soft stiffness only central coordinates.
    A=np.array([[0.,1.],[1.,0.]])
    for t in (.2,.1,.05,.02):
      for soft in (0.,.02,.08,.2):
        H,M,P,val,U,absH,wb=paired(A,np.ones(2),t,soft)
        wf=np.sort(abs(val)); shift=float((sum(wb)-sum(wf))/2)
        hgap=float(wf[0]); bgap=float(wb[0]); low2=float(sum(wb[:2]-wf[:2])/2)
        # Eigenvalue monotonicity by PSD perturbation (finite precision of squared low modes).
        assert min(wb-wf)>-2e-10 and shift>=low2-2e-10
        rows.append(dict(t=t,soft=soft,fermion_gap=hgap,boson_gap=bgap,unpaired_vacuum_response=shift,
             low_mode_lower_bound=low2,source_to_gap_ratio=shift/hgap))
    return rows

def realification():
    rows=[]
    for n in (2,4,6):
        z=RNG.normal(size=(n,n))+1j*RNG.normal(size=(n,n)); H=(z+z.conj().T)/2
        real=np.block([[H.real,-H.imag],[H.imag,H.real]])
        er=eigh(real,eigvals_only=True);ec=eigh(H,eigvals_only=True)
        # In the complexification real representation splits H and H*.
        I=np.eye(n);U=np.block([[I,I],[-1j*I,1j*I]])/np.sqrt(2)
        comp=U.conj().T@real@U
        err=max(np.max(abs(er-np.repeat(ec,2))),np.max(abs(comp[:n,:n]-H)),
              np.max(abs(comp[n:,n:]-H.conj())),np.max(abs(comp[:n,n:])))
        assert err<1e-12
        rows.append(dict(n=n,multiplicity=2,max_residual=float(err),original_signed_spectrum=ec.tolist()))
    return rows

def regulator():
    rows=[]
    for mu in (1.,.1,.01,.001):
        A=np.diag([mu,-mu]); H=parent(A,np.ones(2),.1)
        val=eigh(H,eigvals_only=True);g=min(abs(val))
        rows.append(dict(mu=mu,gap=float(g),zero_mode_coordinate_variance=float(.5/g),
             paired_energy=float(sum(val[val<0])+sum(abs(val))/2)))
    return rows

def dynamic():
    # Use the prior matched-parent full-frequency uniform strain identity from
    # physical_discriminators_20261230/vacuum.md on actual dimer spectrum.
    rows=[]; A=np.diag([.000744908134518,.084021315067712,.405202322096089,
                          -.000744908134518,-.084021315067712,-.405202322096089])
    for t in (.2,.1,.05,.02):
        H=parent(A,np.ones(6),t); w=np.sort(abs(eigh(H,eigvals_only=True)))[:6]
        inertia=float(sum(1/w)/8)
        def kernel(nu): return float(nu**2*sum(w/(4*w*w+nu*nu))/2)
        nu0=.01*w[0]
        small=kernel(nu0)/nu0**2
        assert abs(small/inertia-1)<2.6e-5
        fixed=kernel(.01);scaled=float(t**3*inertia)
        rows.append(dict(t=t,light_branch_gaps=w.tolist(),adiabatic_inertia=inertia,
            cubic_scaled_inertia=scaled,fixed_frequency_kernel=fixed,small_frequency_inertia=small))
    return rows

def main():
    out=dict(linear=linear(),soft=soft(),realification=realification(),regulator=regulator(),dynamic=dynamic(),
       scope="Supplied local SUSY oscillator completion; no dynamical gravity, observed supersymmetry, interacting gauge theory, or chiral single-copy construction.")
    (HERE/'susy_dimer.json').write_text(json.dumps(out,indent=2)+'\n')
    print('linear max residuals',out['linear']['max_residuals'])
    for x in out['soft']:
        if x['soft']==.08: print('soft',x)
    print('fixed-frequency vs inertia',out['dynamic'][-1])

if __name__=='__main__':main()
