"""A15 acoustic structural defect Casimir vs linear-source interaction.
Finite Bloch integration (antiperiodic sampling); direct finite volume determinant check.
"""
import json,itertools
import numpy as np
from scipy.special import roots_legendre
import sympy as S
A=np.array([(0,0,0),(2,2,2),(1,2,0),(3,2,0),(0,1,2),(0,3,2),(2,0,1),(2,0,3)])
B=[]
for i,j in itertools.product(range(8),repeat=2):
 for g in itertools.product([-1,0,1],repeat=3):
  d=A[j]+4*np.array(g)-A[i]
  if 0<d@d<.65**2*16:B.append((i,j,d/4))
assert len(B)==108
D=.75;c=np.sqrt(D)
# Two same-sublattice-axis short bonds (basis 2->3, d=(1/2,0,0)).
i,j=2,3;d=(A[j]-A[i])/4
assert any(a==i and b==j and np.all(v==d) for a,b,v in B)
x,t=S.symbols('x t',real=True)
poly=S.expand(((x*x+3*x+3)*t-(x+1))**2)
I=S.factor(sum(co*S.factorial(m[0])/2**(m[0]+1) for m,co in S.Poly(poly,x).terms()))
assert S.expand(I-(63*t*t-35*t+5)/4)==0
assert I.subs(t,S.Rational(5,18))==S.Rational(5,144)
assert S.diff(I,t).subs(t,S.Rational(5,18))==0
assert (I.subs(t,1)+2*I.subs(t,0))/9==S.Rational(43,36)
def bloch(N):
 k=2*np.pi*(np.arange(N)+.5-N/2)/N
 p=np.stack(np.meshgrid(k,k,k,indexing='ij'),axis=-1).reshape(-1,3)
 H=np.zeros((len(p),8,8),complex)
 for a,b,v in B:
  H[:,a,a]+=1;H[:,a,b]-=np.exp(1j*(p@v))
 lam,V=np.linalg.eigh(H)
 assert lam.min()>0
 # bond column in physical gauge; relative phase of site j.
 u=np.zeros((len(p),8),complex);u[:,i]=1;u[:,j]=-np.exp(-1j*(p@d))
 # <v|b> coefficients
 W=np.abs(np.einsum('nki,nk->ni',V.conj(),u))**2
 P=np.abs(V[:,i,:])**2
 assert np.max(np.abs(W.sum(1)-2))<1e-12
 return p,lam,W,P
def run(N,rs):
 p,lam,W,P=bloch(N)
 out=[]
 dirs=[0,1]
 q=np.array([(axis,R) for axis in dirs for R in rs])
 # evaluate xi by common fixed x scaled by R; mesh 0..28 by gauss quadrature
 y,w=roots_legendre(48);xx=(y+1)*14;ww=w*14
 for axis,R in q:
  co=np.cos(p[:,axis]*R)
  bond=pin=0.
  BB=float(np.mean(np.sum(W/lam,axis=1)));PP=float(np.mean(np.sum(P/lam,axis=1)))
  for z,wt in zip(xx,ww):
   den=lam+(z*c/R)**2
   vb=np.sum(W/den,axis=1);vp=np.sum(P/den,axis=1)
   gb=vb.mean();gp=vp.mean();hb=np.mean(co*vb);hp=np.mean(co*vp)
   bond+=wt*np.log1p(-(hb/(1+gb))**2)
   pin+=wt*np.log1p(-(hp/(1+gp))**2)
  ub=bond*c/R/(2*np.pi);up=pin*c/R/(2*np.pi)
  # low-q acoustic Green coefficient 1/(8*4 pi D)
  C=1/(32*np.pi*D);angular=float(I.subs(t,1 if axis==0 else 0))
  predB=-(C*(d@d)/(1+BB))**2*c/(2*np.pi)*angular
  predP=-(C/(1+PP))**2*c/(4*np.pi)
  out.append(dict(N=N,axis=int(axis),r=int(R),bond=float(ub),pin=float(up),bond_scaled=float(ub*R**7),pin_scaled=float(up*R**3),pred_bond=float(predB),pred_pin=float(predP),bond_ratio=float(ub*R**7/predB),pin_ratio=float(up*R**3/predP),linear_source_G=float(np.mean(co*np.sum(P/lam,axis=1))),local_bond=BB,local_pin=PP))
 return out
def small():
 # exact finite signed antiperiodic torus with N=3; positivity assured.
 N=3; cells=list(itertools.product(range(N),repeat=3));ix={g:n for n,g in enumerate(cells)}
 H=np.zeros((8*N**3,8*N**3))
 for g in cells:
  for a,b,v in B:
   shift=np.rint(v-(A[b]-A[a])/4).astype(int);dest=np.array(g)+shift
   phase=(-1.)**(np.floor_divide(dest,N).sum());k=ix[tuple(dest%N)]
   H[8*ix[g]+a,8*ix[g]+a]+=1;H[8*ix[g]+a,8*k+b]-=phase
 assert np.max(abs(H-H.T))<1e-12
 b1=np.zeros(len(H));b2=b1.copy();b1[i]=1;b1[j]=-1;k=8*ix[(1,0,0)];b2[k+i]=1;b2[k+j]=-1
 U=np.stack([b1,b2],axis=1);ev,V=np.linalg.eigh(H);W=V.T@U
 def ze(H):return np.sqrt(np.linalg.eigvalsh(H)).sum()/2
 def calc(a,b):
  H1=H+a*np.outer(b1,b1);H2=H+b*np.outer(b2,b2);H12=H1+H2-H
  exact=ze(H12)-ze(H1)-ze(H2)+ze(H)
  from scipy.integrate import quad
  def integr(z):
   G=W.T@(W/(ev+z*z)[:,None]);r=a*b*G[0,1]**2/((1+a*G[0,0])*(1+b*G[1,1]))
   return np.log1p(-r)/(2*np.pi)
  v,err=quad(integr,0,np.inf,epsabs=1e-13)
  assert abs(v-exact)<1e-10
  return dict(a=a,b=b,exact=exact,determinant=v,residual=abs(v-exact))
 return [calc(a,b) for a,b in [(1,1),(1,-.5),(-.5,-.5),(3,2)]]
def main():
 rows=[]
 for N,rs in [(24,[2,3,4]),(48,[3,4,6,8]),(64,[4,6,8,10])]:
  rows.extend(run(N,rs))
 print(json.dumps(dict(angular_integral=str(I),angular_minimum='5/144 at t=5/18',isotropic_independent_dipoles='43/36',bond=d.tolist(),speed=c,finite_checks=small(),rows=rows),indent=2))
if __name__=='__main__':main()
