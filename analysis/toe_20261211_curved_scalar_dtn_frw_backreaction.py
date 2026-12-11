"""4D curved scalar boundary kernels on S4 and closed de Sitter,
plus nonlinear Lorentzian Einstein-scalar FRW constraint and lapse
reparametrization control. Radial/m minisuperspace only, not full HDA."""
import numpy as np
from scipy.integrate import solve_ivp
from math import sin,cos,tan,sinh,cosh
def symplectic(M):return abs(np.linalg.det(M)-1)
def K(T):
 # (q_b,p_b)=T(q_a,p_a). Boundary variation (-p_a,p_b).
 a,b,c,d=T.ravel();return np.array([[a,-1],[-1,d]])/b
def glue(A,B):
 M=np.zeros((3,3));M[:2,:2]+=A;M[1:,1:]+=B
 i=[0,2];return M[np.ix_(i,i)]-np.outer(M[i,1],M[1,i])/M[1,1]
# Unit S4, conformal scalar m_eff²=2=R/6; S3 harmonics l(l+2).
# t=tan(r/2), conformal factor Omega=2/(1+t²).
# Solutions phi=Omega^-1 t^l, Omega^-1 t^(-l-2).
def basis(r,l):
 t=tan(r/2);dt=(1+t*t)/2;cols=[]
 for k in [l,-l-2]:
  q=dt*t**k
  p=sin(r)**3*dt*(t*t**k+dt*k*t**(k-1))
  cols.append([q,p])
 return np.array(cols).T
def sphere(l,a,b,m):
 def rhs(r,y):
  z=sin(r);A=np.array([[0,1/z**3],[z**3*(m*m+l*(l+2)/z**2),0]])
  return (A@y.reshape(2,2)).ravel()
 return solve_ivp(rhs,(a,b),np.eye(2).ravel(),rtol=2e-12,atol=2e-13,method='DOP853').y[:,-1].reshape(2,2)
for l in range(5):
 a,b,c=.35,.8,1.3
 T=basis(c,l)@np.linalg.inv(basis(a,l));T1=basis(b,l)@np.linalg.inv(basis(a,l));T2=basis(c,l)@np.linalg.inv(basis(b,l))
 assert np.allclose(T,sphere(l,a,c,np.sqrt(2)),rtol=1e-9,atol=1e-9)
 assert np.allclose(T,T2@T1) and symplectic(T)<1e-7
 assert np.allclose(K(T),glue(K(T1),K(T2)),rtol=1e-9,atol=1e-9)
 assert np.min(np.linalg.eigvalsh(K(T)))>0
 print('S4 conformal mode',l,'boundary Hessian',K(T).tolist())
 for m in [.3,1.7]:
  A=sphere(l,a,b,m);B=sphere(l,b,c,m);C=sphere(l,a,c,m)
  assert np.allclose(K(C),glue(K(A),K(B)),rtol=1e-8,atol=1e-9)
# Closed Lorentzian de Sitter a=cosh(t), conformal eta=atan(sinh t).
# phi=chi/a, chi''+(l+1)^2 chi=0. p=a chi'-a dot(a)chi.
def dS(t,l):
 a=cosh(t);eta=np.arctan(sinh(t));w=l+1
 return np.array([[1/a,0],[-a*sinh(t),a]])@np.array([[cos(w*eta),sin(w*eta)/w],[-w*sin(w*eta),cos(w*eta)]])
for l in range(5):
 a,b,c=.1,.25,.47
 A=dS(b,l)@np.linalg.inv(dS(a,l));B=dS(c,l)@np.linalg.inv(dS(b,l));C=dS(c,l)@np.linalg.inv(dS(a,l))
 assert symplectic(C)<1e-10 and np.allclose(K(C),glue(K(A),K(B)))
 def rhs(t,y):
  z=cosh(t);M=np.array([[0,z**-3],[-z**3*(2+l*(l+2)/z**2),0]])
  return (M@y.reshape(2,2)).ravel()
 Q=solve_ivp(rhs,(a,c),np.eye(2).ravel(),rtol=1e-11,atol=1e-12).y[:,-1].reshape(2,2)
 assert np.allclose(C,Q,rtol=1e-9,atol=1e-10)
 print('dS conformal mode',l,'boundary Hessian',K(C).tolist())
# Closed FRW gravity with homogeneous MINIMALLY coupled scalar,
# 8piG=1, divide action by unit S3 volume. Constraint
# C=-p_a²/(12a)+p_phi²/(2a³)-3a+Lambda a³+a³m²phi²/2.
Lam=3.;m=.7
def H(y):
 a,q,p,s=y[:4];return -p*p/(12*a)+s*s/(2*a**3)-3*a+Lam*a**3+a**3*m*m*q*q/2
def flow(y):
 a,q,p,s=y[:4]
 v=-p/(6*a);w=s/a**3
 dp=-p*p/(12*a*a)+3*s*s/(2*a**4)+3-3*Lam*a*a-1.5*a*a*m*m*q*q
 ds=-a**3*m*m*q
 return np.array([v,w,dp,ds,p*v+s*w-H(y)])
def initial(phi,pp):
 a=1.2;y=np.array([a,phi,0.,pp,0.]);y[2]=-np.sqrt(12*a*H(y));assert abs(H(y))<1e-13;return y
def evolve(y,T,lapse):
 Q=solve_ivp(lambda t,y:lapse(t)*flow(y),(0,T),y,rtol=2e-12,atol=2e-13,method='DOP853')
 assert max(abs(H(v)) for v in Q.y.T)<1e-8
 return Q.y[:,-1]
T=.8;y=initial(.3,.2)
a=evolve(y,T,lambda t:1);b=evolve(y,T,lambda t:1+.4*sin(2*np.pi*t/T))
c=evolve(evolve(y,.3,lambda t:1),T-.3,lambda t:1)
assert np.allclose(a,b,rtol=1e-10,atol=1e-10) and np.allclose(a,c,rtol=1e-10,atol=1e-10)
vac=evolve(initial(0,0),T,lambda t:1)
assert not np.isclose(a[0],vac[0])
# Hamiltonian constraint implies Friedmann: (adot/a)²+1/a²
# =Lambda/3+(phidot²+m²phi²)/6.
for Y in [y,a,b,c,vac]:
 z,q,p,s=Y[:4];v,w=flow(Y)[:2]
 assert abs((v/z)**2+1/z**2-Lam/3-(w*w+m*m*q*q)/6)<1e-9
print('FRW initial',y.tolist(),'backreacted final',a.tolist(),'vacuum final',vac.tolist())
print('FRW lapse-gauge and subdivision differences',np.max(abs(a-b)),np.max(abs(a-c)),'constraint',H(a))
print('PASS 4D radial scalar exact composition and nonlinear constrained FRW backreaction; no generic simplicial HDA or coupling selection')
