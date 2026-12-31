"""Time translation from opposite spatial boost echoes; finite rapidity register."""
import json
import numpy as np
from math import sinh,cosh,asinh,pi
def run():
    rows=[];maxerr=0.;matrixerr=0.;aliaserr=0.
    for n in (17,33,65,129):
        for h in (.07,.16):
            r=(np.arange(n)-n//2)*h
            for m in (.25,1.,3.):
                E=m*np.cosh(r);P=m*np.sinh(r)
                for k in (1,2,3):
                    eta=k*h
                    # U_B shifts rapidity label forward; conjugation evaluates P(r-eta).
                    pm=np.roll(P,k);pp=np.roll(P,-k)
                    Einf=(pp-pm)/(2*sinh(eta));Pinf=(pp+pm)/(2*cosh(eta))
                    mask=(np.arange(n)>=k)&(np.arange(n)<n-k)
                    maxerr=max(maxerr,float(np.max(abs(Einf[mask]-E[mask]))),float(np.max(abs(Pinf[mask]-P[mask]))))
                    a=.37
                    Cplus=np.exp(1j*a*(pm-P));Cminus=np.exp(1j*a*(pp-P))
                    Echo=Cplus*Cminus.conj()
                    target=np.exp(-2j*a*sinh(eta)*E)
                    err=float(max(abs(Echo[mask]-target[mask])))
                    matrixerr=max(matrixerr,err)
                    # compare to a generator branch shifted by 2pi per unit tick.
                    delta=2*a*sinh(eta)
                    branch=np.exp(-1j*delta*(E+2*pi))
                    assert np.max(abs(np.exp(-1j*(E+2*pi))-np.exp(-1j*E)))<1e-10
                    aliaserr=max(aliaserr,float(max(abs(abs(Echo[mask]-branch[mask])-2*abs(np.sin(pi*delta))))))
                    Eerr=max(np.max(abs(np.roll(E,k)-(cosh(eta)*E-sinh(eta)*P))),np.max(abs(np.roll(E,-k)-(cosh(eta)*E+sinh(eta)*P))))
                    assert Eerr+1e-10>=(cosh(eta)-1)*E.mean()
                    rows.append(dict(n=n,h=h,m=m,k=k,safe_basis_count=int(mask.sum()),safe_echo_error=err,global_echo_error=float(max(abs(Echo-target))),branch_error=float(max(abs(Echo[mask]-branch[mask]))),global_energy_covariance_error=float(Eerr),trace_lower=float((cosh(eta)-1)*E.mean())))
    # Group identity in homogeneous 1+1 affine matrices, arbitrary a and eta.
    rng=np.random.default_rng(201);gerr=0
    for _ in range(300):
        eta=rng.uniform(-1.2,1.2);a=rng.uniform(-3,3)
        B=np.array([[cosh(eta),sinh(eta),0],[sinh(eta),cosh(eta),0],[0,0,1]])
        T=np.eye(3);T[1,2]=a
        C=B@T@np.linalg.inv(B)@np.linalg.inv(T)
        Cm=np.linalg.inv(B)@T@B@np.linalg.inv(T)
        gerr=max(gerr,float(np.max(abs(C@np.linalg.inv(Cm)-np.array([[1,0,2*a*sinh(eta)],[0,1,0],[0,0,1]])))))
    # half-tick alias witness at eta=asinh(.25/a), using calibrated spatial displacement a.
    a=.37;eta=asinh(.25/a);delta=2*a*sinh(eta)
    assert abs(delta-.5)<1e-15
    out=dict(group_checks=300,group_error=gerr,grid_checks=len(rows),max_safe_E_P_error=maxerr,max_safe_echo_error=matrixerr,max_alias_formula_error=aliaserr,half_tick_eta=eta,half_tick_branch_distance=float(abs(1-np.exp(-2j*pi*delta))),rows=rows)
    print(json.dumps(out,indent=2))
if __name__=='__main__':run()
