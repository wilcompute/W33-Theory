"""Exact count-stopped resolvent transfer and clock-cost diagnostics."""
from fractions import Fraction as F
from math import comb, sqrt, exp, log, acosh, asinh, sinh, atan, pi, atanh
from pathlib import Path
import cmath
import json
import numpy as np
from scipy.integrate import quad
from scipy.special import i0e
from scipy.linalg import eigh

def ratio(z,d):
    # p>=q; stable at z=0 as well
    return (1+d)*z/(1+sqrt(max(0,1-(1-d*d)*z*z)))

def exponent(x,d=0.,tau=1.):
    # stable near x=0: acosh(1+y)=2asinh(sqrt(y/2)).
    if d==0:
        return 2*asinh(sqrt(tau*x/2))
    # use difference of logs via rationalization; no cancellation in 1-z^2
    y=tau*x
    root=sqrt(d*d+2*y+y*y)
    return log((1+y+root)/(1+d))

def hist_exact(n,p):
    cats=[F(comb(2*k,k),k+1) * p**(k+1)*(1-p)**k for k in range(n)]
    active={0:F(1)}
    observed=[]
    for step in range(1,2*n):
        nxt={}; hit=F(0)
        for j,a in active.items():
            for jj,pp in [(j+1,p),(j-1,1-p)]:
                if jj==1:hit+=a*pp
                else:nxt[jj]=nxt.get(jj,F(0))+a*pp
        active=nxt
        assert hit==(cats[(step-1)//2] if step%2 else 0)
        if step%2:observed.append(hit)
    return observed

def main():
    histories=[]
    for p in (F(1,2),F(3,5),F(3,4),F(7,8),F(1)):
        hist=hist_exact(17,p)
        d=2*p-1
        histories.append({'p':str(p),'exact_probabilities_first_17':[str(a) for a in hist],
                          'mean':str(1/d) if d else 'infinite',
                          'variance':str((1-d*d)/d**3) if d else 'infinite'})
    # Exact geometric-root generating identity against explicit Catalan series.
    generating=[]
    for d in (0.,.2,.5,.8,1.):
        for z in (.05,.3,.7,.95,.999):
            p=(1+d)/2;q=(1-d)/2
            term=p*z; sum_=term
            for m in range(1,12000):
                term*=p*q*z*z*(4*m-2)/(m+1);sum_+=term
                if term<1.e-18:break
            r=ratio(z,d);assert abs(r-sum_)<2.e-11
            assert abs(z*(p+q*r*r)-r)<1.e-14
            generating.append({'bias':d,'z':z,'sum':sum_,'root':r,'residual':abs(sum_-r)})
    # One positive log transfer per signed first-passage level. If x~a² k², d=a*m.
    scaling=[]
    for mass in (0.,.25,1.,2.):
        for mom in (.1,.7,2.,4.):
            tau=.7
            target=sqrt(mass*mass+2*tau*mom*mom)-mass
            errors=[]
            for a in (1/8,1/32,1/128,1/512,1/2048):
                d=a*mass
                x=4*np.sin(.5*a*mom)**2
                f=exponent(x,d,tau)/a
                errors.append(abs(f-target))
            assert errors[-1]<2e-5 and errors[-1]<errors[0]
            scaling.append({'m':mass,'k':mom,'continuum_expected':target,'errors':errors})
    # Rescaled primitive count Laplace limit, t=2, s variable.
    work=[]
    for mass in (0.,.25,1.,2.):
        for s in (.1,1.,3.):
            target=exp(-2*(sqrt(mass*mass+2*s)-mass))
            vals=[]
            for a in (1/8,1/32,1/128,1/512,1/2048):
                d=a*mass;N=int(2/a);x=np.expm1(s*a*a)
                vals.append(exp(-N*exponent(x,d)))
            assert abs(vals[-1]-target)<2e-6
            work.append({'m':mass,'s':s,'limit':target,'finite':vals,
                         'mean_limit':2/mass if mass else 'infinite',
                         'variance_limit':2/mass**3 if mass else 'infinite'})
    # Finite cutoff removes square-root behavior at sufficiently small argument.
    cutoff=[]
    for M in (15,63,255,1023,4095):
        terms=[.5]
        for m in range(1,(M+1)//2):terms.append(terms[-1]*.25*(4*m-2)/(m+1))
        dist=np.array(terms);dist/=dist.sum()
        counts=2*np.arange(len(dist))+1;mean=float(dist@counts)
        x=1e-9
        # stable log mixture
        y=-np.log1p(dist@np.expm1(-counts*np.log1p(x)))
        assert abs(y/x-mean)/mean<1e-5
        cutoff.append({'cutoff':M,'conditional_mean':mean,'small_x_slope':float(y/x)})
    # Lévy representation for generator f(A), proof from integral of I0 Laplace transform.
    levy=[]
    for d in (0.,.2,.7,1.):
        tau=.7;rho=sqrt(1-d*d)
        def nu(s): return exp(-(1-rho)*s/tau)*i0e(rho*s/tau)/s
        for x in (.01,.1,1.,10.):
            val=quad(lambda s:-np.expm1(-s*x)*nu(s),0,np.inf,epsabs=1e-10,limit=300)[0]
            reference=exponent(x,d,tau)
            assert abs(val-reference)<2.e-8
            levy.append({'bias':d,'x':x,'integral':val,'exact':reference,'residual':abs(val-reference)})
    # Finite connected graph generator all-range. Independently integrate one coefficient.
    rng=np.random.default_rng(1241);graphs=[]
    for n,kind in [(8,'path'),(12,'cycle'),(10,'branched')]:
        L=np.zeros((n,n))
        edges=[(j,j+1)for j in range(n-1)] if kind!='branched' else [(j,(j-1)//2) for j in range(1,n)]
        if kind=='cycle':edges.append((0,n-1))
        for i,j in edges:
            w=float(rng.uniform(.5,1.5));L[i,i]+=w;L[j,j]+=w;L[i,j]-=w;L[j,i]-=w
        lam,V=eigh(L);lam=np.maximum(lam,0);lam[0]=0.
        for d in (0.,.3):
            f=np.array([exponent(x,d,.6)for x in lam]);H=(V*f)@V.T
            off=H[~np.eye(n,dtype=bool)]
            assert off.max()<0 and np.max(abs(H.sum(1)))<1.e-10
            i,j=0,n-1;rho=sqrt(1-d*d)
            coeff=V[i]*V[j]
            z=quad(lambda s:float(coeff@np.expm1(-s*lam))*(-exp(-(1-rho)*s/.6)*i0e(rho*s/.6)/s),0,np.inf,epsabs=1.e-11,limit=200)[0]
            assert abs(z-H[i,j])<2.e-8
            graphs.append({'n':n,'graph':kind,'bias':d,'minimum_offdiag':float(off.min()),'maximum_offdiag':float(off.max()),
                           'far_entry':float(H[i,j]),'levy_integral':z})
    # Massless 1D Fourier tails (I0 Levy density gives nonlocality; cusp yields r^-2).
    n=2**19;k=2*pi*np.arange(n)/n;tau=.7
    h=2*np.arcsinh(np.sqrt(2*tau)*np.abs(np.sin(k/2)));coeff=np.fft.rfft(h).real/n
    target=-sqrt(2*tau)/pi
    tails=[]
    for r in (4,16,64,256,1024):
        tails.append({'distance':r,'r2_coefficient':float(r*r*coeff[r])})
    assert abs(tails[-1]['r2_coefficient']-target)<5.e-5
    # Three recurrence checks and finite-step branch mismatch. Both zero at lambda=0;
    # local real-time recurrence requires sign change, is stable only x<2.
    branches=[]
    from math import asin
    for x in (.001,.01,.1,.5,1.,1.9):
        hE=2*asinh(sqrt(x/2));hL=2*asin(sqrt(x/2));r=exp(-hE)
        assert abs(.5*(r+1/r)-1-x)<1e-14
        assert hE<hL
        branches.append({'tau_lambda':x,'E_euclidean':hE,'omega_lorentzian':hL,
                         'mismatch':hL-hE,'scaled_mismatch':(hL-hE)/x**1.5})
    # Genuine unitary primitive instead of Euclidean T: discarded count dephases.
    def char(delta,bias):
        z=cmath.exp(-1j*delta)
        return (1+bias)*z/(1+cmath.sqrt(1-(1-bias*bias)*z*z))
    decoherence=[]
    for bias in (0.,.3,.8):
        for d in (.001,.01,.2,1.,2.):
            r=char(d,bias);assert abs(r)<1
            # explicit 2x2 state after averaging over first hit durations
            rho=np.array([[.5,r/2],[r.conjugate()/2,.5]])
            purity=float(np.trace(rho@rho).real)
            assert abs(purity-.5*(1+abs(r)**2))<1.e-13
            decoherence.append({'bias':bias,'phase_gap':d,'coherence_magnitude':abs(r),'phase':cmath.phase(r),'purity':purity})
        assert abs(abs(char(0.,bias))-1)<1.e-12
        assert abs(abs(char(pi,bias))-1)<1.e-7
    cusp=[]
    for d in (1e-2,1e-4,1e-6,1e-8,1e-10):
        scaled=(1-abs(char(d,0.)))/sqrt(d)
        cusp.append({'gap':d,'scaled_loss':scaled})
    assert abs(cusp[-1]['scaled_loss']-1)<2.e-5
    unitary_scaling=[]
    for mass in (0.,.25,1.,2.):
        for phase in (.2,1.,3.):
            expected=cmath.exp(-2*(cmath.sqrt(mass**2+2j*phase)-mass));vals=[]
            assert abs(expected)<1
            for a in (1/8,1/32,1/128,1/512,1/2048):
                v=char(phase*a*a,mass*a)**int(2/a)
                vals.append(abs(v-expected))
            assert vals[-1]<3.e-6
            unitary_scaling.append({'m':mass,'phase':phase,'continuum_coherence_abs':abs(expected),'continuum_phase':cmath.phase(expected),'errors':vals})
    data={'history_exact':histories,'generating_checks':generating,'relativistic_scaling':scaling,'primitive_work_scaling':work,
          'finite_cutoff':cutoff,'levy_checks':levy,'connected_graphs':graphs,'fourier_tail_target':target,'fourier_tail':tails,
          'finite_step_branches':branches,'random_unitary_decoherence':decoherence,'critical_dephasing_cusp':cusp,'unitary_scaling':unitary_scaling}
    # reset Fourier target overwritten? local target above is intended Fourier value
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
    print('PASS',len(generating),'generating,',len(scaling),'scalings,',len(work),'work,',len(levy),'Levy,',len(graphs),'graph controls')
if __name__=='__main__':main()
