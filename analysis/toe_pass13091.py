"""Pass 13091: stress test of the chosen vacuum of Passes 13077-13090, plus the five follow-up ideas.
A potential coefficients vs geometry; B one-loop gauge couplings; C the same on F1; D hidden group from alpha_U;
E parity theorem for the family number; F n_s at low scale; G monopoles; H odd colour number; I gravity in E8."""
import json, math, itertools
import numpy as np
from fractions import Fraction as F
from scipy.optimize import brentq
out = {}; MP = 2.435e18; pi = math.pi
# the 18 'natural' points: s, t, Lambda1, b, flux, W0, A (printed from toe_pass13077)
P = [(10.42,8.801,1.9e-6,5.8e-5),(13.84,25.91,3.0e-7,2.4e-5),(14.05,15.52,2.3e-8,1.4e-5),(14.30,395.8,9.5e-8,7.6e-5),(16.42,587.3,1.1e-9,2.2e-6),
     (24.49,24.51,5.9e-14,1.9e-12),(26.58,63.35,5.2e-13,4.2e-11),(27.70,2.74,2.8e-16,5.4e-15),(30.47,35.09,8.9e-17,2.3e-15),(31.95,142.5,1.2e-15,1.3e-13),
     (39.27,2.369,1.7e-20,3.3e-20),(40.65,98.47,5.3e-20,4.9e-18),(41.37,5.285,2.6e-20,1.5e-19),(42.23,238.1,1.0e-20,1.9e-18),(46.68,161.6,9.9e-26,2.4e-23),
     (47.25,1112,8.7e-26,2.5e-22),(47.32,17.52,1.1e-25,1.8e-23),(52.28,4.813,2.7e-25,9.7e-25)]
# ---- A: V = g(s)/t + L t/s^2 - b/(s t) + c/(s t^2), g = ((2 a s E + W)^2 - 2 W^2)/(4 s), E = A e^{-a s}, W = W0 + E
def g(s, a, A, W0):
    E = A*np.exp(-a*s); W = W0+E
    return ((2*a*s*E+W)**2-2*W*W)/(4*s)
def V(s, t, a, A, W0, L, b, c): return g(s,a,A,W0)/t+L*t/s**2-b/(s*t)+c/(s*t*t)
def scan(b, c, n=400000, a=2*pi/9, seed=1, box=None):
    """At random (s,t,A) solve dV/dt=0 for L and dV/ds=0 for W0 (all roots on a sign-change grid): exact stationarity."""
    r = np.random.default_rng(seed)
    if box is None: s = r.uniform(2,60,n); t = 10**r.uniform(0,4,n); A = 10**r.uniform(-1,1,n)
    else: s,t,A = [np.full(n,x) for x in box]
    E = A*np.exp(-a*s)
    Lof = lambda G: s*s*(G/t**2-b/(s*t*t)+2*c/(s*t**3))
    def F_(W0):
        h = 1e-5*s; gp = (g(s+h,a,A,W0)-g(s-h,a,A,W0))/(2*h); G = g(s,a,A,W0)
        return gp/t-2*Lof(G)*t/s**3+b/(s*s*t)-c/(s*s*t*t)
    sc = np.maximum(E*(1+2*a*s), np.sqrt((abs(b)+c)))          # natural scales of W0
    f0,f1,f2 = F_(0*s),F_(sc),F_(-sc)                         # F_ is exactly quadratic in W0
    q2=(f1+f2-2*f0)/2; q1=(f1-f2)/2; D=q1*q1-4*q2*f0
    dS=[]; stat=0
    for sg in (1,-1):
        with np.errstate(all='ignore'): W0=sc*(-q1+sg*np.sqrt(D))/(2*q2)
        G=g(s,a,A,W0); L=Lof(G); v=V(s,t,a,A,W0,L,b,c)
        hs,ht=1e-3*s,1e-3*t; f=lambda x,y:V(x,y,a,A,W0,L,b,c)
        ss=(f(s+hs,t)+f(s-hs,t)-2*v)/hs**2; tt=(f(s,t+ht)+f(s,t-ht)-2*v)/ht**2
        st=(f(s+hs,t+ht)-f(s+hs,t-ht)-f(s-hs,t+ht)+f(s-hs,t-ht))/(4*hs*ht)
        ok=np.isfinite(v); stat+=int(ok.sum()); m=ok&(v>0)&(ss>0)&(tt>0)&(ss*tt>st*st)
        dS+= [(float(s[i]),float(t[i]),float(abs(W0[i]+E[i])/(2*math.sqrt(s[i]*t[i]))*MP),float(L[i])) for i in np.flatnonzero(m)]
    return stat,dS
ctrl=[len(scan(b,c,1,box=(s,t,A))[1]) for (s,t,b,c),A in zip([P[6],P[7],P[5]],[1.36,0.28,0.15])]
print("(A) control, old free coefficients at three old points: dS recovered =",ctrl)
res={}
for nm,b,c in [("orbifold T2/Z6, no flux",0,0),("orbifold, n=1",0,2*pi**2),("orbifold, c=0.01",0,.01),("round sphere chi=2, n=0",4*pi,0),("sphere, n=1",4*pi,2*pi**2),("sphere, n=3",4*pi,18*pi**2),("sphere, n=10",4*pi,200*pi**2)]:
    st,d=scan(b,c); m=[x[2] for x in d]
    res[nm]=dict(stationary=st,dS=len(d),m32=[min(m),max(m)] if m else None)
    print("(A) %-26s stationary %7d  dS %6d  m3/2 range %s"%(nm,st,len(d),"%.1e - %.1e GeV"%(min(m),max(m)) if m else "-"))
print("(A) chosen point: b = %.0e (geometry: 0 or ~4pi), flux coeff %.0e (quantised: 0 or >~ 20)"%(P[6][2],P[6][3]))
out["A"]=dict(control=ctrl,scan=res)
# ---- B: K3 x T2, instanton numbers (12+n,12-n): f_vis = S + n/2 T, f_hid = S - n/2 T
n=15-12; beta=F(n,2)
good=[(s,t,s-float(beta)*t,s+float(beta)*t) for s,t,_,_ in P if s>float(beta)*t]
print("(B) E6 (k=15) x F4 (k=9): beta = %s. Points with positive hidden 1/alpha: %d of 18:"%(beta,len(good)),[(s,t,round(h,1),round(v,1)) for s,t,h,v in good])
print("(B) chosen point s=26.58 t=63.35: 1/alpha_hid = %.1f (NEGATIVE); axion quality t>28.3 forces 1/alpha_vis > 2 beta t = %.0f, vs ~ 36-42 needed"%(26.58-1.5*63.35,2*1.5*28.3))
out["B"]=dict(beta=str(beta),n_ok=len(good),f_hid_chosen=26.58-1.5*63.35,f_vis_min_quality=85)
# ---- C: F1 threefold: beta_i = (c2(V1) - c2(TX)/2).J_i (+ five-branes if on the visible wall)
c2TX=np.array([92,24,36]); 
for nm,c2V in (("6S+10E",[-8,6,10]),("7S+9E",[-2,7,9])):
    b0=np.array(c2V)-c2TX/2; print("(C) F1, visible %s: f_vis = S %+d t0 %+d t1 %+d t2 (branes at hidden wall)"%((nm,)+tuple(b0.astype(int))))
W=np.array([0,4,11]); b1=np.array([-8,6,10])+W-c2TX/2
print("(C)   with the genus-24 brane moved onto the visible wall: %s"%b1.astype(int)); 
gap=2*sum(-(np.array([-8,6,10])-c2TX/2)); fh=38+gap
print("(C) at t_i = 1 and 1/alpha_vis = 38: 1/alpha_hid = %.0f, so even E7 (h=18) gives e^{-2 pi f/18} = %.0e -> m3/2 ~ %.0e GeV"%(fh,math.exp(-2*pi*fh/18),MP*math.exp(-2*pi*fh/18)))
out["C"]=dict(beta_vis=(np.array([-8,6,10])-c2TX/2).tolist(),f_hid=float(fh))
# ---- D: which hidden group? m3/2 = a sqrt(s/t) A e^{-a s} at the supersymmetric point, a = 2 pi/h
MS=6.16e10; L1=math.log(MS/91.19)/(2*pi); al=[59.0-4.1*L1,29.6+19/6*L1,8.47+7*L1]
xs=[(i,j,(al[i]-al[j])/(bi-bj)) for (i,bi),(j,bj) in itertools.combinations(list(enumerate((6.6,1,-3))),2)]
aU=[al[i]-dict(enumerate((6.6,1,-3)))[i]*x for i,j,x in xs]
print("(D) 1/alpha_i at mu0 = %s; MSSM above: pairwise crossings at 1/alpha_U = %s, scales %s GeV (not one point: no exact unification)"%(np.round(al,1),np.round(aU,1),["%.0e"%(MS*math.exp(2*pi*x)) for _,_,x in xs]))
D={}
for G,h in (("SU(2)",2),("SU(3)",3),("G2",4),("F4",9),("E6",12),("E7",18),("E8",30)):
    a=2*pi/h; v=[]
    for A,t,m in itertools.product((.1,1,10),(1,2,4),(MS/3,MS,MS*3)):
        f=lambda s:math.log(a*math.sqrt(s/t)*A)-a*s-math.log(m/MP)
        try:v.append((brentq(f,1/a,2000),t))
        except ValueError:pass
    D[G]=[min(x for x,_ in v),max(x for x,_ in v)]
    print("(D) hidden %-5s: 1/alpha_hid = %.1f - %.1f ; central (A=1,t=1) %.1f"%(G,*D[G],brentq(lambda s:math.log(a*math.sqrt(s))-a*s-math.log(MS/MP),1/a,2000)))
need={t:float(np.mean(aU))-2*1.5*t for t in (1,2,4)}
print("(D) needed 1/alpha_hid = 1/alpha_U - 3t (E6 x F4 on K3 x T2):",{k:round(v,1) for k,v in need.items()}," -> F4 fits at t = %.1f"%((np.mean(aU)-26)/3))
out["D"]=dict(alphaU=aU,hidden=D)
# ---- E: family number. N = lambda D.(D + n c1), D^2 = c1.D + 2g - 2 -> D.(D+3c1) = 2(2 c1.D - 1 + g)
bad=0;cnt=0;fam=set()
for k in range(0,9):
    for v in itertools.product(range(0,5),*[range(0,3)]*min(k,4)):
        D2=v[0]**2-sum(x*x for x in v[1:]); cD=3*v[0]-sum(v[1:]); 
        if (D2-cD)%2: bad+=1;continue
        gen=(D2-cD)//2+1; I=D2+3*cD; cnt+=1
        if I!=2*(2*cD-1+gen): bad+=1
        if gen==0 and cD>0: fam|={(2*m+1)*(2*cD-1) for m in range(3)}
print("(E) identity checked on %d classes, violations %d. SU(3) bundles with a rational matter curve: N = (2m+1)(2 c1.D - 1), always ODD:"%(cnt,bad),sorted(fam)[:8])
su5={(2*m+1)*(3*k-1) for m in range(-6,6) for k in range(1,12)}
print("(E) SU(5) bundles, rational curve with c1.D>=1: N = (2m+1)(3 c1.D - 1); is |N| = 3 possible?",3 in {abs(x) for x in su5})
out["E"]=dict(violations=bad,families=sorted(fam)[:8],su5_three=3 in {abs(x) for x in su5})
# ---- F
for nm,ns,sg in (("CMB only (Planck+ACT+SPT)",.9684,.0030),("+ DESI DR2",.9728,.0027)): print("(F) plateau n_s = 0.961 vs %s: %.1f sigma"%(nm,(ns-.961)/sg))
eta=(.9728-1)/2; H=2e8; eps=H*H/(8*pi**2*MP**2*2.1e-9); print("(F) low scale: n_s - 1 = 2 eta; hybrid ending with eta = %.4f gives 0.973, needs eps = %.0e; plateau NOT required"%(eta,eps))
out["F"]=dict(eta=eta,eps=eps)
# ---- G
MG=[MS*math.exp(2*pi*x)*np.mean(aU) for _,_,x in xs]
print("(G) SU(2)R x U(1)B-L -> U(1)Y by doublets makes no monopoles; GUT-step monopoles: M ~ M_U/alpha_U = %.0e - %.0e GeV, 1 Dirac unit: far beyond MoEDAL"%(min(MG),max(MG)))
out["G"]=dict(M=[min(MG),max(MG)])
# ---- H: SU(N) x SU(2) x U(1) with (N,2),2(Nbar,1),(1,2),(1,1): Witten anomaly needs N+1 even
print("(H) colours allowed by the SU(2) Witten anomaly:",[N for N in range(2,10) if (N+1)%2==0])
json.dump(out,open("data/toe_pass13091.json","w"),indent=1,default=float)
