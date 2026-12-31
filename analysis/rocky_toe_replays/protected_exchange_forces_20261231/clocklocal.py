"""Counterflow test for the preceding finite-lock constitutive model."""
import math,json
import numpy as np
from numpy.polynomial import Polynomial as Poly

def coefficients(T,n,p,lock):
    B=.7+.4*math.cos(p); Delta=.5+.05*T**4
    om=math.hypot(Delta,B); d=-B*B/(om+Delta)
    dt=.2*T**3*(-d/om); dtt=.6*T*T*(-d/om)-(.2*T**3)**2*B*B/om**3
    a=n/(1+n); ap=1/(1+n)**2; app=-2/(1+n)**3
    if lock is None:
        Ea=d; Eaa=0; Ed=a; Edd=0; Ead=1
    else:
        W=math.sqrt((lock+d)**2-4*lock*d*a); Z=lock+d-2*lock*a
        Ea=lock*d/W; Eaa=2*lock**2*d*d/W**3
        Ed=2*lock**2*a*(1-a)/(W*(W+Z)) if Z>0 else (1-Z/W)/2
        Edd=-2*lock**2*a*(1-a)/W**3
        Ead=lock**2*(lock+d*(1-2*a))/W**3
    UT=Ed*dt; UTT=Edd*dt*dt+Ed*dtt; mu=3.2+Ea*ap
    Urr=Eaa*ap*ap+Ea*app; Urt=Ead*ap*dt
    G=T*T-UT/T; K=3*T*T-UTT
    # Legendre transform at fixed clock momentum: P=T^4/4+n mu-U.
    A=K+Urt**2/Urr; D=1/Urr; E=n/mu; C=-Urt/Urr
    assert min(A,G,D,E)>0 and A>G and D>E and (A-G)*(D-E)>C*C
    return A,G,D,E,C

def dispersion(a,g,d,e,c,v):
    x=Poly([0,1]); q=(x-v)**2/(1-v*v)
    diag1=a*x*x-g; diag2=e*(x*x-1)+(d-e)*q
    return diag1*diag2-c*c*x*x*q

def experiment():
    cases=0; complex_pairs=0; maxres=0; maxgrowth=0
    sample=[]
    for lock in (None,100.):
      for T in (.2,.5,1.,2.,4.):
       for n in (.01,.1,1.,10.,100.):
        for p in (.05,.15,.3):
         a,g,d,e,c=coefficients(T,n,p,lock)
         ca=math.sqrt(g/a); cb=math.sqrt(e/d)
         vs=(ca+cb)/(1+ca*cb)
         pol=dispersion(a,g,d,e,c,vs)
         rr=pol.roots()
         assert sum(abs(r.imag)>1e-10 for r in rr)==2, (T,n,p,lock,rr)
         assert all(abs(r.real)<1 for r in rr if abs(r.imag)<1e-10)
         assert pol(ca)<0 and pol(-1)>0 and pol(1)>0
         cg=max(abs(r.imag) for r in rr)
         cases+=1;complex_pairs+=1;maxgrowth=max(cg,maxgrowth)
         maxres=max(maxres,max(abs(pol(r))/sum(abs(pol.coef)) for r in rr))
         if T==1 and n==1 and p==.15:
            at_rest=dispersion(a,g,d,e,c,0).roots()
            assert all(abs(r.imag)<1e-12 for r in at_rest)
            # Determine unstable interval by scan and bisection (numerical only).
            def growth(v):return max(abs(r.imag) for r in dispersion(a,g,d,e,c,v).roots())
            grid=np.linspace(0,.9999,10001)
            selected=[v for v in grid if growth(v)>1e-8]
            assert selected
            sample.append(dict(lock=lock,scalar_diagonal_speed=ca,fluid_diagonal_speed=cb,
                 crossing_velocity=vs,roots=[[r.real,r.imag] for r in rr],
                 rest_roots=at_rest.tolist(),first_last_unstable_grid=[float(selected[0]),float(selected[-1])]))
    return dict(crossing_cases=cases,complex_pairs=complex_pairs,max_growth_per_k=maxgrowth,max_scaled_polynomial_residual=maxres,sample=sample)
def local_lock():
    # x-dependent configurations on a cubic L^3 nearest-neighbor lock
    # reduce exactly to a one-dimensional ring at transverse momentum zero.
    out=[]
    for L in (8,16,32,64,128,256):
        eig=4*np.sin(np.pi*np.arange(L)/L)**2
        shift=np.eye(L)-np.roll(np.eye(L),1,axis=0)
        H=shift.T@shift
        delta=-.5
        settings={}
        for name,occ in [("alternating",np.arange(L)%2==0),("slab",np.arange(L)<L//2)]:
            f=np.fft.fft(occ)/L
            response=float(np.sum(abs(f[1:])**2/eig[1:]))
            en=float(np.linalg.eigvalsh(H+delta*np.diag(occ))[0])
            if name=="alternating":
                assert abs(response-1/16)<1e-12
                assert abs(en-(2+delta/2-math.sqrt(4+(delta/2)**2)))<1e-12
            else:
                assert abs(response-(L*L+8)/192)<1e-10
                assert delta-1e-12<=en<=delta+4*math.sin(math.pi/(2*(L//2+1)))**2+1e-12
            settings[name]=dict(second_order_susceptibility=response,energy=en)
        out.append(dict(L=L,gap=eig[1],settings=settings))
    return out
if __name__=='__main__':print(json.dumps(dict(counterflow=experiment(),local_lock=local_lock()),indent=2,sort_keys=True))
