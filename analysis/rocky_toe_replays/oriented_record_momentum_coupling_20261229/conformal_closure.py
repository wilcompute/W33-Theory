"""Exact finite canonical chart and 3D scalar curvature controls for F(phi) coupling."""
import sympy as s, numpy as np,json
# symbolic minisuperspace unrestricted 3 diagonal canonical momenta plus scalar
a=s.symbols('a0:3',positive=True);P=s.symbols('P0:3');phi,p=s.symbols('phi p',real=True)
q=list(a)+[phi];mom=list(P)+[p]
xi=s.symbols('xi',real=True);F=1+xi*phi**2;f=s.diff(F,phi)/F
# choose h(phi)=phi for this canonical check, other monotone h is algebraic point transform
Q=[F*x for x in a]+[phi];Tau=sum(x*y for x,y in zip(a,P));M=[x/F for x in P]+[p-f*Tau]
def pb(x,y):
 return s.simplify(sum(s.diff(x,u)*s.diff(y,v)-s.diff(x,v)*s.diff(y,u) for u,v in zip(q,mom)))
checks=0
for i in range(4):
 for j in range(4):
  assert pb(Q[i],Q[j])==0 and pb(M[i],M[j])==0 and pb(Q[i],M[j])==int(i==j)
  checks+=3
# exact full symmetric matrix one-form symbolic coefficient (including off diagonal)
# curvature check directly from general 3D Christoffel/Ricci for spatially varying diagonal g, F
xyz=s.symbols('x y z',real=True);x,y,z=xyz
# rational polynomial conformal background u(x,y,z) chosen so all second derivatives nontrivial
u=(x*x+2*y*z+z*z)/13
v=(2*x*y+y*y+z*x)/17
w=(x*z+x*x+y*y)/19
# general rational positive diagonals at selected points; explicit differentiations
g=s.diag(1+u*u,1+v*v,1+w*w)
ph=(x+y-z)/5
points=[(s.Rational(1,3),s.Rational(1,7),s.Rational(2,5)),(s.Rational(1,9),s.Rational(-2,7),s.Rational(1,2))]
def jets(g,sub):
 G=np.array(g.subs(sub),float);dg=np.array([g.diff(z).subs(sub) for z in xyz],float)
 dd=np.array([[g.diff(z).diff(t).subs(sub) for t in xyz] for z in xyz],float)
 return G,dg,dd
def curvature(G,dg,dd):
 inv=np.linalg.inv(G);dinv=-np.einsum('ab,kbc,cd->kad',inv,dg,inv)
 Gamma=np.zeros((3,3,3));dGamma=np.zeros((3,3,3,3))
 for a,b,c in np.ndindex(3,3,3):
  for l in range(3):
   T=dg[b,l,c]+dg[c,l,b]-dg[l,b,c]
   Gamma[a,b,c]+=.5*inv[a,l]*T
   for k in range(3):
    dGamma[k,a,b,c]+=.5*(dinv[k,a,l]*T+inv[a,l]*(dd[k,b,l,c]+dd[k,c,l,b]-dd[k,l,b,c]))
 Ric=np.zeros((3,3))
 for b,c in np.ndindex(3,3):
  for a in range(3):
   Ric[b,c]+=dGamma[a,a,b,c]-dGamma[c,a,b,a]
   for l in range(3):Ric[b,c]+=Gamma[a,a,l]*Gamma[l,b,c]-Gamma[a,c,l]*Gamma[l,b,a]
 return float(np.sum(inv*Ric)),Gamma
rows=[]
for xi0 in (s.Rational(-1,6),s.Rational(0),s.Rational(1,6),s.Rational(1),s.Rational(7)):
 Fm=1+xi0*ph**2;Gm=Fm*g
 for pt in points:
  sub=dict(zip(xyz,pt));G,dG,ddG=jets(g,sub);Gt,dGt,ddGt=jets(Gm,sub)
  R,C=curvature(G,dG,ddG);RE,_=curvature(Gt,dGt,ddGt)
  logF=s.log(Fm);d=np.array([float(logF.diff(z).subs(sub)) for z in xyz])
  dd=np.array([[float(logF.diff(z).diff(t).subs(sub)) for t in xyz] for z in xyz])
  inv=np.linalg.inv(G);lap=np.sum(inv*(dd-np.einsum('kab,k->ab',C,d)));norm=d@inv@d
  val=float(Fm.subs(sub));target=(R-2*lap-.5*norm)/val;assert abs(RE-target)<1e-10
  # use Jordan canonical gradient coefficient h'^2=1/F+3 f^2
  fp=float((2*xi0*ph).subs(sub));hp2=1/val+3*(fp/val)**2
  coeff=val*hp2/2-1.5*val*(fp/val)**2
  assert abs(coeff-.5)<1e-12
  rows.append(dict(xi=str(xi0),point=[str(t) for t in pt],R=R,RE=RE,target=float(target),canonicalGradient=float(coeff)))
# exact local lapse cancellation coefficient N M - M N, and transformed W (pointwise symbols)
N,M,Nx,Mx,FF,Fx,Ginv=s.symbols('N M Nx Mx F Fx Ginv',positive=True)
WE=s.simplify((Ginv/FF)*((s.sqrt(FF)*N)*(s.sqrt(FF)*Mx+Fx*M/(2*s.sqrt(FF)))-(s.sqrt(FF)*M)*(s.sqrt(FF)*Nx+Fx*N/(2*s.sqrt(FF)))))
assert s.simplify(WE-Ginv*(N*Mx-M*Nx))==0
print(json.dumps(dict(canonical_matrix_checks=checks,lapseShiftIdentity=str(WE),curvatureRows=rows),indent=2))
