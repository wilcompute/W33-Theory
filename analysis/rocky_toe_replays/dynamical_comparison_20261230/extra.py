"""Cosmological entropy non-identifiability and finite-birth frame test.
Run: python extra.py  (requires numpy scipy sympy)
"""
import numpy as np
from scipy.special import hankel1,h1vp,gamma
import sympy as s
import json

# Covariant P(X,phi) completion: arbitrary second/third kinetic jets.
X,Y,V,A,B = s.symbols("X Y V A B", real=True)
P = X-V+A*(X-Y)**2+B*(X-Y)**3
jets=[s.simplify(s.diff(P,X,j).subs(X,Y)) for j in range(4)]
assert jets==[Y-V,1,2*A,6*B]
assert s.simplify(2*X*s.diff(P,X)-P).subs(X,Y).expand()==Y+V
# Along X0(phi), extra jets' total time derivative in P_X and partial phi derivative vanish.
phi=s.symbols("phi",real=True)
Yf,Vf,Af,Bf=[s.Function(n)(phi) for n in ["Y","V","A","B"]]
Pf=X-Vf+Af*(X-Yf)**2+Bf*(X-Yf)**3
assert s.simplify(s.diff(Pf,phi).subs(X,Yf))==-s.diff(Vf,phi)
assert s.simplify(s.diff(Pf,X,phi).subs(X,Yf)+s.diff(Pf,X,2).subs(X,Yf)*s.diff(Yf,phi))==0
cs=s.symbols("c_s",positive=True)
assert s.simplify((1/(1+4*A*Y)).subs(A,(cs**-2-1)/(4*Y)))==cs**2

def nu(e): return (3-e)/(2*(1-e))
def C(e): 
    n=nu(e)
    return (2**(n-1.5)*gamma(n)/gamma(1.5))**2*(1-e)**(2*n-1)

# Independent direct Bunch-Davies evaluation at late x = 1e-5,
# H(a)=a^-epsilon, M=k=1. h=canonical scalar mode in conformal time.
rows=[]; maxrel=0.
for e in [.003,.017199017199,.05,.2]:
  n=nu(e)
  for c in [.1,.35,.7,1.]:
    x=1e-5
    k=1.
    a=(c*k/((1-e)*x))**(1/(1-e))
    tau=-x/(c*k)
    v=np.sqrt(-np.pi*tau)/2*hankel1(n,x)
    z=a*np.sqrt(2*e)/c
    PS=float(k**3/(2*np.pi**2)*abs(v/z)**2)
    a_s=(c*k)**(1/(1-e))
    Hs=a_s**(-e)
    S_s=8*np.pi**2/Hs**2
    PS_exact=2*C(e)/(c*2*e*S_s)
    pt=16*C(e)/(8*np.pi**2)
    r=pt/PS_exact
    r_check=16*e*c**((1+e)/(1-e))
    err=abs(PS/PS_exact-1)
    maxrel=max(maxrel,err)
    assert err<1e-8 and abs(r/r_check-1)<1e-12
    rows.append({"epsilon":e,"sound_speed":c,"C":C(e),"scalar_ps":PS_exact,"tensor_ps":pt,"r":r,"Ps_times_entropy_gain":PS_exact*2*e*S_s,"direct_hankel_relerr":err})
# Compare two canonically legitimate finite-slice ground definitions,
# same linear Mukhanov-Sasaki equation and same cutoff x.
mrows=[]; maxwr=0.
for e in [.003,.017199017199,.05,.2]:
 n=nu(e); b=1/(1-e)
 for x in [10.,30.,100.,300.,1000.,3000.]:
    h=np.sqrt(np.pi*x)/2*hankel1(n,x)
    hx=h/(2*x)+np.sqrt(np.pi*x)/2*h1vp(n,x)
    mat=np.array([[h,h.conjugate()],[hx,hx.conjugate()]])
    assert abs(np.linalg.det(mat)+1j)<1e-10
    om=np.sqrt(1-(n*n-.25)/x**2)
    for name,omega,shift in [("curvature_ground",1.,-b/x),("MS_ground",om,0.),("alternate_boundary_ground",.8,0.)]:
      v0=1/np.sqrt(2*omega)
      alpha,beta=np.linalg.solve(mat,[v0,(1j*omega+shift)*v0])
      err=abs(abs(alpha)**2-abs(beta)**2-1)
      maxwr=max(maxwr,err)
      assert err<1e-10
      mrows.append({"epsilon":e,"x":x,"prescription":name,"beta_abs":abs(beta),"beta_times_x":abs(beta)*x,"beta_times_x3":abs(beta)*x**3,"power_ratio":abs(alpha-beta)**2})
# Large x envelope: curvature instantaneous ground has beta ~ b/(2x)
# and MS instantaneous ground beta ~ (nu^2-1/4)/(4x^3).
for row in mrows:
 if row["x"]==1000.:
    e=row["epsilon"]
    if row["prescription"]=="curvature_ground":
      assert abs(row["beta_times_x"]/(1/(2*(1-e)))-1)<.001
    elif row["prescription"]=="MS_ground":
      assert abs(row["beta_times_x3"]/((nu(e)**2-.25)/4)-1)<.01
ns=.965; rmax=.036; eps=(1-ns)/(3-ns)
out={"jet_test":True,"exact_power_law_spectrum_cases":len(rows),"spectrum_max_relerr":maxrel,"spectrum_rows":rows,"finite_birth_cases":len(mrows),"max_wronskian_residual":maxwr,"finite_birth_rows":mrows,"illustrative_constant_epsilon_tilt": {"ns":ns,"epsilon":eps,"r_canonical":16*eps,"cs_for_rmax":(rmax/(16*eps))**((1-eps)/(1+eps))}}
print(json.dumps(out,indent=2))
