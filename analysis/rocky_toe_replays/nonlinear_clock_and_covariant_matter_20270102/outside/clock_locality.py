#!/usr/bin/env python3
"""Exact all-branch logarithm/fractional-clock locality tradeoff for a Dirac QCA."""
import json, math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import k0

PI = math.pi

def kappa(a):
    return math.asinh(math.tan(a))

def rescaled_integral(a,n,t=0):
    """Scale out exp(-n*kappa(a)) to evaluate J_{n,t} without underflow."""
    s,c=math.sin(a),math.cos(a)
    kap=kappa(a)
    # t < 1; tail beyond u=180 negligible even for n=0 here.
    # Stable kappa(u)-kappa(0) via cosh(u)-1 and asinh.
    def integrand(u):
        A=math.cosh(u)
        gap=math.hypot(s, math.sinh(u))
        delta=math.log1p((2*math.sinh(u/2)**2 + math.sinh(u)**2/(gap+s))/(1+s))
        return math.cosh(t*u)*math.exp(-n*delta)/gap
    val,err=quad(integrand,0,180,epsabs=2e-11,epsrel=2e-11,limit=300,points=[.0001,.001,.01,.03,.1,.3,1.,3.,10.,30.])
    return val

def coeff(a,n,t=0):
    return math.exp(-n*kappa(a))*rescaled_integral(a,n,t)

def check_integral(a,t):
    for k in (0.,.14,1.23,2.99,PI):
        x=math.cos(a)*math.cos(k)
        E=math.acos(x)
        integral=quad(lambda u: math.cosh(t*u)/(math.cosh(u)+x),0,180,epsabs=1e-11,epsrel=1e-11)[0]
        target=(E if t==0 else PI*math.sin(t*E)/math.sin(PI*t))/math.sin(E)
        assert abs(integral-target)<2e-9, (a,t,k,integral,target)

def replay():
    angles=(.02,.05,.1,.2,.4,.7,1.1,1.4)
    times=(0.,.125,1/3,.5,.8)
    ks=np.arange(65536)*2*PI/65536
    rows=[]
    worst_fft=worst_frac=worst_unitary=worst_speed=worst_integer_tail=0.
    for a in angles:
        s,c=math.sin(a),math.cos(a)
        E=np.arccos(c*np.cos(ks)); D=s/np.sin(E)
        v=c*np.sin(ks)/np.sin(E)
        assert np.max(abs(v*v+D*D-1))<1e-10
        worst_speed=max(worst_speed,abs(np.max(abs(v))-c))
        assert abs(c-1/math.cosh(kappa(a)))<1e-14
        for tick in range(1,9):
            for sample in (np.cos(tick*E),D*np.sin(tick*E),v*np.sin(tick*E)):
                f=np.fft.fft(sample)/len(ks)
                tail=float(np.max(abs(f[tick+1:len(ks)-tick])))
                worst_integer_tail=max(worst_integer_tail,tail)
                assert tail<2e-10

        for t in times:
            check_integral(a,t)
        dfft=np.fft.fft(D)/len(ks)
        hx=E*D
        hx_fft=np.fft.fft(hx)/len(ks)

        # Independently obtain Fourier coefficients on the real axis, for all tested branches.
        for d in range(-3,4):
            Hx=(E+PI*d)*D
            f=np.fft.fft(Hx)/len(ks)
            wz=np.cos(E+PI*d)*((-1)**d)
            wsin=np.sin(E+PI*d)*((-1)**d)
            # Choosing n_plus=d, n_minus=0: global phase (-1)^d.
            worst_unitary=max(worst_unitary,float(max(np.max(abs(wz-c*np.cos(ks))),np.max(abs(wsin-np.sin(E))))))
            for n in range(33):
                integral=coeff(a,n)
                expected=s*(-1)**n*integral*(1+d*(1+(-1)**n))
                err=abs(f[n]-expected)
                worst_fft=max(worst_fft,float(err))
                assert err<2e-10
                if d==0:
                    assert abs(dfft[n] - s*(1+(-1)**n)*((-1)**n)*integral/PI)<2e-10

            for t in times[1:]:
                # Remove branch's immaterial global phase before isolating Pauli X.
                Gx=D*np.sin(t*(E+PI*d))
                g=np.fft.fft(Gx)/len(ks)
                for n in range(25):
                    integral=coeff(a,n,t)
                    expected=s*((-1)**n*math.sin(PI*t*(d+1))+math.sin(PI*t*d))*integral/PI
                    err=abs(g[n]-expected)
                    worst_frac=max(worst_frac,float(err))
                    assert err<2e-10
                assert max(abs(math.sin(PI*t*(d+1))+math.sin(PI*t*d)),abs(-math.sin(PI*t*(d+1))+math.sin(PI*t*d)))>1e-6

        asymptotic=[]
        for n in (32,128,512,2048):
            r=s*rescaled_integral(a,n)/math.sqrt(PI*s/(2*n))
            t=.5
            rt=s*rescaled_integral(a,n,t)/math.sqrt(PI*s/(2*n))
            asymptotic.append({"n":n,"log_to_asymptotic":r,"half_tick_to_asymptotic":rt})
        assert abs(asymptotic[-1]["log_to_asymptotic"]-1)<.015, (a,asymptotic)

        # Norm error on dense real momentum grid of truncating the principal logarithm.
        hz=E*c*np.sin(ks)/np.sin(E)
        hz_fft=np.fft.fft(hz)/len(ks)
        trunc=[]
        for R in (1,4,8,16,32,64,128,256,512):
            mask=np.arange(len(ks)); mask=np.minimum(mask,len(ks)-mask)<=R
            hxR=np.fft.ifft(hx_fft*mask*len(ks)).real
            hzR=np.fft.ifft(hz_fft*mask*len(ks)).real
            eps=float(np.max(np.hypot(hxR-hx,hzR-hz)))
            # U_H and U_R by analytic exponentiation of their Pauli vectors.
            er=np.hypot(hxR,hzR)
            sinc=np.sinc(er/PI)
            uerr=float(np.max(np.sqrt((np.cos(er)-np.cos(E))**2+
                       (sinc*hxR-s)**2+(sinc*hzR-c*np.sin(ks))**2)))
            bound=2*coeff(a,0)*(1+s)*math.exp(-(R+1)*kappa(a))/(1-math.exp(-kappa(a)))
            assert eps<=bound+2e-11
            assert uerr<=eps+2e-11
            # Every H approximation by range-R polynomial is bounded below
            # by the n=R+1 Pauli-X coefficient in sup operator norm.
            lower=s*coeff(a,R+1)
            assert eps>=lower-2e-11
            trunc.append({"range":R,"hamiltonian_error_sampled":eps,"one_tick_error_sampled":uerr,
                          "hamiltonian_error_upper_bound":bound,"universal_branch_coefficient_lower_bound":lower})
        # Bernstein inequality for approximating the principal generator uniformly.
        eps=.1
        lower_R=(math.acos(-c*c)*c/math.sqrt(1+c*c)-eps)/(a*(PI+eps))
        threshold=next((r['range'] for r in trunc if r['hamiltonian_error_sampled']<=eps),None)
        assert threshold is None or threshold>=lower_R-1e-10
        rows.append({"angle":a,"v_max":c,"gap":a,"decay_exponent":kappa(a),"locality_length":1/kappa(a),
                     "asymptotic":asymptotic,"truncations":trunc,"bernstein_range_lower_bound_at_error_0p1":max(0,lower_R),
                     "first_tested_range_at_error_0p1":threshold})
    # Physical refinement, fixed physical displacement r and rest mass parameter m.
    # Set lattice spacing=tick duration=r/n.  The staggered tail derives from
    # the UV quasienergy branch, not the smooth low-momentum Dirac limit.
    # A finite clock dilation supplies an exact local q-th root, while
    # the undilated two-channel automaton has none by the analytic theorem.
    roots=[]
    for q in range(2,10):
        res=0.0; unitarity=0.0
        a=.2; s,c=math.sin(a),math.cos(a)
        for k in np.linspace(-PI,PI,49):
            U=np.array([[c*np.exp(-1j*k),-1j*s],[-1j*s,c*np.exp(1j*k)]])
            W=np.zeros((2*q,2*q),complex)
            for j in range(q-1): W[2*(j+1):2*(j+2),2*j:2*(j+1)]=np.eye(2)
            W[:2,-2:]=U
            res=max(res,float(np.max(abs(np.linalg.matrix_power(W,q)-np.kron(np.eye(q),U)))))
            unitarity=max(unitarity,float(np.max(abs(W.conj().T@W-np.eye(2*q)))))
        assert res<1e-12 and unitarity<1e-12
        roots.append({"q":q,"internal_dimension":2*q,"root_residual":res,"unitarity_residual":unitarity})
    continuum=[]
    for m in (.5,1.,2.):
        for r in (.25,1.,3.):
            expected=m*k0(m*r)
            vals=[]
            for n in (16,64,256,1024):
                ell=r/n; a=m*ell
                if a>=PI/2: continue
                s=math.sin(a)
                val=s*coeff(a,n)/ell
                half=s*coeff(a,n,.5)/ell/PI
                vals.append({"n":n,"spacing":ell,"static_envelope":val,
                             "half_tick_envelope_per_spacing":half,
                             "relative_error":abs(val/expected-1),
                             "half_tick_relative_error":abs(half/(expected/PI)-1)})
            assert vals[-1]['relative_error']<.002 and vals[-1]['half_tick_relative_error']<.002, (m,r,vals)
            continuum.append({"m":m,"r":r,"bessel_limit":expected,"rows":vals})
    return {"status":"PASS","angles":len(angles),"momentum_samples_each":len(ks),
            "branches_tested":7,"fractional_times_tested":list(times[1:]),
            "max_branch_fft_residual":worst_fft,"max_fractional_fft_residual":worst_frac,
            "max_stroboscopic_phase_residual":worst_unitary,"max_group_speed_residual":worst_speed,
            "max_integer_tick_out_of_range_fft":worst_integer_tail,"continuum_refinement":continuum,"clock_dilations":roots,
            "rows":rows}
if __name__=="__main__":
    result=replay()
    outfile=Path(__file__).with_suffix(".json")
    outfile.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k not in ("rows","continuum_refinement","clock_dilations")}))
