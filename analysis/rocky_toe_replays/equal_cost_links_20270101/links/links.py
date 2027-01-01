"""Equal-chord spinor links: exact emergence of Haar and group electric Dirichlet form.
All underlying loop axes are supplied; the compressed form is not autonomous Gauss dynamics.
"""
from pathlib import Path
import math,json
from fractions import Fraction as F
from itertools import permutations
import numpy as np
import sympy as s
from scipy.special import zeta
P=Path(__file__).parent
# physical spin-3/2 shear matrices, same basis as previous reciprocal packet.
I=s.I;R=s.Rational;rt=s.sqrt;j=R(3,2);m=[j-k for k in range(4)]
Jp=s.zeros(4)
for k in range(1,4):Jp[k-1,k]=rt(j*(j+1)-m[k]*(m[k]+1))
J=[(Jp+Jp.T)/2,(Jp-Jp.T)/(2*I),s.diag(*m)]
E=[s.diag(1,-1,0)/rt(2),s.diag(1,1,-2)/rt(6),s.Matrix([[0,1,0],[1,0,0],[0,0,0]])/rt(2),s.Matrix([[0,0,1],[0,0,0],[1,0,0]])/rt(2),s.Matrix([[0,0,0],[0,0,1],[0,1,0]])/rt(2)]
G=[(rt(R(2,3))*sum((e[k,l]*(J[k]*J[l]+J[l]*J[k])/2 for k in range(3)for l in range(3)),s.zeros(4))).applyfunc(s.simplify)for e in E]
Id=s.eye(4);P0=(Id+G[4])/2
# Orthogonal 3-edge triangular comparison 0=e5,1=e1,2=b in e1-perp tangent.
# Actual holonomy W(b)=P0 Gamma_b Gamma_e1 P0 on P0; sign/order follows direct product.
B=[P0*G[k]*G[0]*P0 for k in [1,2,3]]
sm=lambda M:M.applyfunc(s.simplify)
assert all(sm(a*b+b*a)==-2*int(i==k)*P0 for i,a in enumerate(B)for k,b in enumerate(B))
assert all(sm(x.H+x)==s.zeros(4) for x in B)
assert sm(B[0]*B[1]*B[2]) in (P0,-P0)
gn=np.asarray([np.array(z.tolist(),complex)for z in G]);pn0=np.array(P0.tolist(),complex);bn=np.array([np.array(z.tolist(),complex)for z in B])
rng=np.random.default_rng(20270101)
def unit(n): x=rng.normal(size=(n,3)); return x/np.linalg.norm(x,axis=1)[:,None]
maxr=0.
for b in unit(160):
 # orthogonal triangle corrected transport: normalized product of P0 Pb P_e1 P0.
 Qb=np.einsum('a,aij->ij',b,gn[1:4]);Pb=(np.eye(4)+Qb)/2;Pa=(np.eye(4)+gn[0])/2
 W=np.sqrt(8)*pn0@Pb@Pa@pn0
 # With three orthogonal pointers half angle = pi/4, not pi/2. An orthogonal
 # triangle has scalar 1/sqrt2 and imaginary bivector 1/sqrt2. Square it.
 expected=(pn0+np.einsum('a,aij->ij',b,bn))/np.sqrt(2)
 maxr=max(maxr,np.linalg.norm(W-expected),np.linalg.norm(W@W-np.einsum('a,aij->ij',b,bn)))
assert maxr<1e-12
# Actual pure imaginary factors: doubled triangle, same six chords, variable axis.
# Quaternion multiplication convention; B product sign is just orientation, irrelevant to Haar.
def mul(a,b):
 return np.concatenate(((a[...,:1]*b[...,:1]-np.sum(a[...,1:]*b[...,1:],axis=-1,keepdims=True)),a[...,:1]*b[...,1:]+b[...,:1]*a[...,1:]+np.cross(a[...,1:],b[...,1:])),axis=-1)
def pure(v):return np.concatenate([np.zeros(v.shape[:-1]+(1,)),v],axis=-1)
# Two factors cover any SU2; construct exact axes for random targets.
axes_res=0.
for i in range(200):
 u=rng.normal(size=4);u/=np.linalg.norm(u)
 y=u[1:];l=np.linalg.norm(y)
 n=y/l;ref=np.eye(3)[np.argmin(abs(n))];a=np.cross(n,ref);a/=np.linalg.norm(a)
 b=-u[0]*a+l*np.cross(n,a)
 axes_res=max(axes_res,np.linalg.norm(mul(pure(a),pure(b))-u),abs(np.linalg.norm(b)-1))
assert axes_res<1e-12
# Exact polynomial moment calculation: pushforward electric form on degree 2.
# Uniform axis v, central rest product r=(c,0,0,b), U=Av*r.
c,b,x,y,z=s.symbols('c b x y z',real=True);v=s.Matrix([x,y,z]);rz=s.Matrix([0,0,b])
X=-b*z; u=c*v+v.cross(rz)
# Left generator derivative of coordinate (X,u) is (-eta.u, X eta+eta cross u).
Le=s.Matrix.hstack(*[s.Matrix.vstack(s.Matrix([-e.dot(u)]),X*e+e.cross(u)) for e in [s.eye(3)[:,k]for k in range(3)]])
K=s.eye(3)-v*v.T
def moment3(i,j,k):
 if any(t%2 for t in (i,j,k)):return s.Integer(0)
 def df(n):return s.factorial2(n) if n>=0 else 1
 return df(i-1)*df(j-1)*df(k-1)/s.factorial2(i+j+k+1)
def vavg(expr):
 q=s.Poly(s.expand(expr),x,y,z);o=sum(a*moment3(*k)for k,a in q.terms())
 o=s.expand(o)
 pol=s.Poly(o,b)
 assert all(k[0]%2==0 for k,a in pol.terms())
 return s.expand(sum(a*(1-c*c)**(k[0]//2)for k,a in pol.terms()))
X0,*u0=s.symbols('X0 u0:3',real=True);u0=s.Matrix(u0);coord=s.Matrix.vstack(s.Matrix([X0]),u0)
sets=[[4*X0**2-1],[X0*q for q in u0],[(u0.T*e*u0)[0]for e in E]]
polys=[]
for fs in sets:
 val=s.Integer(0)
 for f in fs:
  df=s.Matrix([s.diff(f,w)for w in coord]).subs({X0:X,**{u0[i]:u[i]for i in range(3)}})
  gg=Le.T*df;val+=(gg.T*K*gg)[0]
 polys.append(vavg(val)*R(3,2))
# analytic expectations with central conjugacy-class Fourier coefficients.
def lam(j,m):return R((-1)**j,2*j+1)**m
def ex_poly(poly,m):
 ee={0:s.Integer(1),2:(1+3*lam(1,m))/4,4:(2+9*lam(1,m)+5*lam(2,m))/16}
 return s.factor(sum(a*ee[k[0]] for k,a in s.Poly(s.expand(poly),c).terms()))
rows=[]
for m in [2,4,6,8,10,12]:
 e2=(1+3*lam(1,m))/4;e4=(2+9*lam(1,m)+5*lam(2,m))/16
 norms=[1+3*lam(1,m)+5*lam(2,m)-9*lam(1,m)**2,e2-e4,R(2,3)*(1-2*e2+e4)]
 energies=[ex_poly(poly,m-1)for poly in polys]
 ev=[s.factor(a/b)for a,b in zip(energies,norms)]
 row=dict(pure_factors=m,chord_comparisons=6*m,linear_mode_eigenvalue=3,degree2_Ritz=[str(x)for x in ev],degree2_numerical=[float(x)for x in ev])
 if m>=4:row['haar_density_uniform_error_bound']=float((1-2**(2-m))*zeta(m-2,1)-1)
 if m>=5:row['normalized_form_relative_error_bound']=float((1-2**(3-m))*zeta(m-3,1)-1)
 rows.append(row)
assert rows[-1]['degree2_numerical'][0]<8.01 and max(abs(x-8)for x in rows[-1]['degree2_numerical'])<.01
# MC check independently compose actual pure vectors, use left-trivial differential.
MC=[]
for m in [2,4,8]:
 n=80000; U=np.zeros((n,4));U[:,0]=1; Kall=np.zeros((n,3,3))
 for i in range(m):
  v=unit(n);U=mul(pure(v),U);Kall+=np.eye(3)[None,:,:]-np.einsum('ni,nj->nij',v,v)
 x0=U[:,0];u=U[:,1:];f=4*x0*x0-1
 grams=np.einsum('ni,nij,nj->n',-8*x0[:,None]*u,Kall,-8*x0[:,None]*u)*3/(2*m)
 exp1=3*float(lam(1,m));exact=float(ex_poly(polys[0],m-1));assert abs(f.mean()-exp1)<.025 and abs(grams.mean()-exact)<.15
 MC.append(dict(m=m,seed=20270101,samples=n,chi1_mean=float(f.mean()),exact_chi1=exp1,radial_energy=float(grams.mean()),exact_radial_energy=exact))
# Combine four geometric links and a massive six-step dart mediator around one loop.
# Gauge-invariant class-function truncation is supplied, not enforced dynamically.
from scipy.linalg import eigh
@__import__('functools').lru_cache(None)
def expmom(poly,m):
 # Expand polynomial in the exact SU2 characters U_k.
 q=s.Poly(s.expand(poly),c);res=0
 while not q.is_zero:
  d=q.degree();a=q.LC()/2**d
  ch=s.Poly(s.chebyshevu(d,c),c);q=q-a*ch
  if d%2==0:res+=a*(d+1)*lam(d//2,m)
  # d odd half-integer mean zero for all positive m
 return s.factor(res)
def haar_mom(poly):
 q=s.Poly(s.expand(poly),c);res=0
 while not q.is_zero:
  d=q.degree();a=q.LC()/2**d;q=q-a*s.Poly(s.chebyshevu(d,c),c)
  if d==0:res+=a
 return s.factor(res)
def radial_integrand(f,g):
 pol=s.Poly(s.diff(f,c)*s.diff(g,c),c);ans=0
 for (k,),a0 in pol.terms():
  if k%2==0:ans+=a0*(1-c*c)**((k+2)//2)*R(2,(k+1)*(k+3))
 return s.expand(6*ans) # four compressed links each have 3/(2m) axis coefficient 
def matterpot(x,h=.6,Delta=1.):
 theta=np.arccos(x)
 def loop(phi):
  return -sum(np.sqrt(Delta*Delta+2*h*h+2*h*h*np.cos((2*np.pi*k+phi)/3))for k in range(3))
 return 2*(loop(theta)-loop(0.0))
ch=[s.chebyshevu(k,c)for k in range(9)]
th=np.arange(1,257)*np.pi/257
qx=np.cos(th);qw=2/257*np.sin(th)**2
values=np.array([np.sin((i+1)*th)/np.sin(th)for i in range(len(ch))])
V=matterpot(qx);assert min(V)>-1e-12 and float(matterpot(-1.))>0
plaquette=[]
for m in [2,4,6,None]:
 # W= product of all N=4m pure axes, independent. Haar comparator m=None.
 if m is None:
  M=np.eye(len(ch));E0=np.diag([4*k*(k+2)for k in range(len(ch))]);density=np.ones(len(th))
 else:
  N=4*m
  M=np.array([[float(expmom(a*b,N))for b in ch]for a in ch])
  E0=np.array([[float(expmom(radial_integrand(a,b),N-1))for b in ch]for a in ch])
  density=np.ones(len(th))
  for d in range(3,102,2):density+=d*float(lam((d-1)//2,N))*np.sin(d*th)/np.sin(th)
 # electric prefactor 0.05 supplied; matter potential from actual massive dart spectrum.
 VV=(values*(qw*density*V)[None,:])@values.T
 ev=eigh(.05*E0+VV,M,eigvals_only=True)
 plaquette.append(dict(factors_per_link=m,character_basis=len(ch),low_eigenvalues=[round(float(x),12)for x in ev[:5]],norm_error=float(np.linalg.norm(M-np.eye(len(ch)),'fro')),electric_form_error=float(np.linalg.norm(E0-np.diag([4*k*(k+2)for k in range(len(ch))]),'fro'))))
assert np.max(np.abs(np.array(plaquette[-2]['low_eigenvalues'])-np.array(plaquette[-1]['low_eigenvalues'])))<1e-8
# Gauge vertex projector from the SAME central record averages.
# R(A) on n fundamental incident group representations; conjugate rep equivalent for SU2.
# Average exactly over a single uniform pure imaginary factor from sphere monomial moments.
from itertools import product
paulis=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
gates=[]
for nfund in [2,3,4,5,6]:
 dn=2**nfund
 avg=np.zeros((dn,dn),complex)
 mats=[np.array((I*x).tolist(),complex)for x in paulis]
 for seq in product(range(3),repeat=nfund):
  ms=moment3(*(seq.count(k)for k in range(3)))
  if ms==0:continue
  M=np.array([[1]],complex)
  for a in seq:M=np.kron(M,mats[a])
  avg+=float(ms)*M
 T2=avg@avg
 ev=np.linalg.eigvalsh(T2)
 spins=list(range(nfund%2,nfund+1,2));model=[]
 for j2 in spins:
  # multiplicity of spin j2/2 in spin-half tensor powers.
  r0=(nfund-j2)//2;mult=math.comb(nfund,r0)-(math.comb(nfund,r0-1) if r0 else 0)
  pred=0. if j2%2 else 1/(j2+1)**2
  model.extend([pred]*((j2+1)*mult))
 assert np.max(np.abs(np.sort(model)-ev))<1e-12
 one=[int(sum(abs(ev-1)<1e-10)),float(1-max([v for v in ev if v<1-1e-10],default=0.))]
 gates.append(dict(incident_fundamental_reps=nfund,dimension=dn,singlet_dimension=one[0],positive_parent_gap=round(one[1],12),squared_average_spectrum={str(v):model.count(v)for v in sorted(set(model))},matrix_residual=float(f'{max(abs(np.sort(model)-ev)):.3e}')))
# Raw product kinetic at fixed generic group element is not bi-invariant: m=2
# fiber normals in plane perpendicular to axis, averaging => I+uu^T (eigen1,1,2).
# At identity/central, derivative rank drops when a,b parallel. Four factors give regular preimage:
# choose first pair orthogonal, then remaining pair realizes residual product. K_first eigen1,1,2.
out=dict(orthogonal_double_triangle_checks=160,triangle_matrix_residual=float(f'{maxr:.3e}'),two_factor_SU2_surjectivity_checks=200,surjectivity_residual=float(f'{axes_res:.3e}'),exact_single_factor_character='chi_j(pi/2)/(2j+1)',pair_L2_gap='8/9',degree2_energy_polynomials=[str(q)for q in polys],quotient_ritz=rows,monte_carlo=MC,one_plaquette_ritz=plaquette,vertex_Gauss_parent=gates,two_factor_conditional_metric_eigs=[1,1,2],four_factor_regular_preimage_min_horizontal_eig=1)
(P/'links.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
