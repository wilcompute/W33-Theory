"""Global Pluecker determinant-line bridge and exact Dwork isolated-line residue comparator."""
import itertools as it,json
from collections import Counter
from pathlib import Path
import sympy as s
P=Path(__file__).resolve().parent
x=s.symbols('x0:5'); a,b,c,d=x[1:];t,A,B,y,z,q,psi,h=s.symbols('t A B y z q psi h')
f0=[s.expand(s.sympify(w)) for w in json.loads((P/'source_aligned.json').read_text(encoding='utf-8'))['cubics']]
AA={(1,2):-3*a*b-3*d*d-2*t*d*d,(1,3):-c*d-(s.Rational(3,2)*t+t*t)*a*a,(1,4):-2*b*d+3*c*c+s.Rational(4,3)*t*c*c,
    (2,3):3*b*d-c*c,(2,4):-a*d+2*b*c,(3,4):-2*a*c+2*b*b}
f5=f0[4]+(5*t-t*t)*a*a*d
f=[s.expand(sum((AA[i,j]*x[j] if i<j else -AA[j,i]*x[j]) for j in range(1,5) if j!=i)) for i in range(1,5)]+[f5]
assert all(s.expand(f[i].subs(t,0)-f0[i])==0 for i in range(5))
assert s.expand(sum(x[i]*f[i-1] for i in range(1,5)))==0
pairs=list(it.combinations(range(5),2));p=dict(zip(pairs,s.symbols('p01 p02 p03 p04 p12 p13 p14 p23 p24 p34')))
# Visible global cubic from skew form; V determinant equals -det of connecting matrix in our convention.
Ps={x[i]:p[0,i] for i in range(1,5)}
DV=s.expand(f5.subs(Ps,simultaneous=True)+sum(v.subs(Ps,simultaneous=True)*p[k] for k,v in AA.items()))
assert s.Poly(DV,*p.values()).total_degree()==3
def pl(U,V):return {p[i,j]:U[i]*V[j]-U[j]*V[i] for i,j in pairs}
# Hidden alternating bilinear matrix from actual prior hidden monad.
w=[p[0,3],p[0,4]+p[1,3],p[1,4]+p[2,3],p[2,4]-h*p[0,1],-h*p[0,2]]
k=7
def hankel(w,n=k):
 return s.Matrix(n,n,lambda i,j:w[n+1-i-j] if 0<=n+1-i-j<=4 else 0)
def toeplitz(w,n=k):
 return s.Matrix(n,n,lambda i,j:w[2-i+j] if 0<=2-i+j<=4 else 0)
def mf(v):
 m=s.zeros(k,2*(k+2));n=k+2
 for i in range(k):
  for j,c0 in enumerate(v[:3]):m[i,i+j]=c0
  for j,c0 in enumerate([v[3],v[4],h*v[0]]):m[i,n+i+j]=c0
 return m
J=s.zeros(2*(k+2));n=k+2
for j in range(n):J[j,2*n-1-j]=1;J[2*n-1-j,j]=-1
# Direct coefficient proof on coordinate vectors; bilinearity proves all.
basis=[list(map(int,s.eye(5)[:,i])) for i in range(5)]
for U,V in it.product(basis,repeat=2):
 W=[c0.subs(pl(U,V)) for c0 in w];X=mf(U)*J*mf(V).T
 assert X==hankel(W)
 assert X[:,::-1]==toeplitz(W)
# Verify universal frame formula for visible connecting 3x3 via exact independent sample lines.
tests=0
for l0 in range(12):
 U=[(l0+3*j*j)%11-5 for j in range(5)];V=[(3*l0+2*j*j+j)%13-6 for j in range(5)]
 for coeffs in ((1,0,0,1),(1,2,0,1),(0,1,1,0),(2,1,-1,1)):
  u,v,w0,w1=coeffs;UU=[u*a+v*b for a,b in zip(U,V)];VV=[w0*a+w1*b for a,b in zip(U,V)]
  ss=dict(zip(x,[a+b*z for a,b in zip(UU,VV)]));ff=[v.subs(ss,simultaneous=True) for v in f]
  ell=UU[0]+VV[0]*z
  cc=s.Poly(s.expand(sum(UU[i]*ff[i-1] for i in range(1,5))+UU[0]*ff[4]-ell*f5.subs(dict(zip(x,UU)),simultaneous=True)),z)
  assert cc.nth(0)==0 and cc.degree()<=3
  D=-s.Matrix([[UU[0],0,-cc.nth(1)],[VV[0],UU[0],-cc.nth(2)],[0,VV[0],-cc.nth(3)]]).det()
  vdet=DV.subs(pl(UU,VV),simultaneous=True)
  assert s.expand(D-vdet)==0
  assert s.expand(vdet-(u*w1-v*w0)**3*DV.subs(pl(U,V),simultaneous=True))==0
  tests+=1
# Equivariance of Pluecker cubic and hidden determinant via rows/columns.
weights={p[i,j]:(i+j)%5 for i,j in pairs}
assert {sum(m0*weights[v] for m0,v in zip(m,p.values()))%5 for m,cf in s.Poly(DV,*p.values()).terms()}=={1}
row=[(i+2)%5 for i in range(7)];col=[(j+2)%5 for j in range(9)]+[(j+5)%5 for j in range(9)]
for i,j in it.product(range(7),range(18)):
 for m0,cf in s.Poly(mf(x)[i,j],*x).terms():
  if cf:assert (sum(l*d0 for l,d0 in enumerate(m0))+row[i]-col[j])%5==0
assert all((col[i]+col[j])%5==0 for i,j in it.product(range(18),repeat=2) if J[i,j])
assert sum(row)%5==0
# Degree of the isolated-line zero locus: c_6(Sym^5 S*) via Grassmann integral.
chern=s.prod(i*y+(5-i)*z for i in range(6))
number=s.Poly(s.expand((y-z)*chern),y,z).coeff_monomial(y**4*z**3)
assert number==2875
# Exact Jacobian for all 15 phase families. At every actual root A^5,B^5 satisfy diagonal
# line conditions, so J_line = 5^6 psi^2 across the chosen consistently oriented charts.
pol=sum(v**5 for v in x[:4])+q*x[4]**5-5*psi*s.prod(x)
K=s.QQ.cyclotomic_field(5);rho=K.unit
qq=1-s.Rational(27,4)*t**3-t**4/6
def evalbase(poly,mu,nu):
 pp=s.Poly(poly.subs({t:0,h:7}),A,B)
 return sum((K.convert(cf)*(-rho**mu)**i*(-rho**nu)**j for (i,j),cf in pp.terms()),K.zero)
def reduced(poly,mu,nu,ia,ib):
 # coefficient dictionary in basis R^r t^j of Q(zeta)(t,R),
 # with R^5=1/q(t); multiply through by a common q power.
 pp=s.Poly(s.expand(poly.subs(h,7)),t,A,B);terms=pp.terms()
 if not terms:return {}
 quot=max((i*ia+j*ib)//5 for (l,i,j),cf in terms);out={}
 for (l,i,j),cf in terms:
  n=(i*ia+j*ib)//5;r=(i*ia+j*ib)%5
  v=K.convert(cf)*(-rho**mu)**i*(-rho**nu)**j
  for (k0,),c0 in s.Poly(t**l*qq**(quot-n),t).terms():
   key=(r,k0);out[key]=out.get(key,K.zero)+v*K.convert(c0)
 return {k:v for k,v in out.items() if v}
total=Counter();generic=Counter();counts=[];orbit_count=0;new_joint=[]
for missing in range(5):
 i,*rest=sorted(set(range(5))-{missing})
 for j in rest:
  k0,l=sorted(set(rest)-{j});U=[0]*5;V=U.copy();U[i]=1;U[j]=A;V[k0]=1;V[l]=B
  S=dict(zip(x,[u*y+v*z for u,v in zip(U,V)]))
  jac=s.Matrix([[s.Poly(s.diff(pol,x[ll]).subs(S,simultaneous=True)*v,y,z).coeff_monomial(y**(5-m)*z**m)
     for ll in sorted([j,l,missing]) for v in [y,z]]for m in range(6)])
  jdet=s.factor(jac.det(method='domain-ge'))
  expected=5**6*A**10*B**10*psi**2*q**(0 if missing==4 else 2)
  assert s.expand(jdet-expected)==0
  W=[c0.subs(pl(U,V),simultaneous=True) for c0 in w]
  vd=s.expand(DV.subs(pl(U,V),simultaneous=True));hd=s.expand(hankel(W).det(method='domain-ge'))
  pd=s.expand(vd*hd)
  assert all(((j-i)*a0+(l-k0)*b0)%5==1 for (a0,b0),cf in s.Poly(pd,A,B).terms() if cf)
  cnt=Counter();cntg=Counter();visited=set()
  for mu,nu in it.product(range(5),repeat=2):
   vb,hb=evalbase(vd,mu,nu),evalbase(hd,mu,nu)
   old=(bool(vb),bool(hb));cnt[old]+=1
   new=(bool(reduced(vd,mu,nu,int(j==4),int(l==4))),bool(reduced(hd,mu,nu,int(j==4),int(l==4))))
   cntg[new]+=1
   if all(new) and not all(old): new_joint.append([missing,[i,j],[k0,l],mu,nu])
   if (mu,nu) in visited:continue
   orbit=[((mu+r*(j-i))%5,(nu+r*(l-k0))%5) for r in range(5)]
   assert len(set(orbit))==5;visited.update(orbit);orbit_count+=1
   vals=[evalbase(pd,a0,b0) for a0,b0 in orbit]
   assert all(val==rho**r*vals[0] for r,val in enumerate(vals))
   assert sum(vals,K.zero)==K.zero
   # Exact generic orbit identity by coefficient reduction, not just t=0.
   coeffs=[reduced(pd,a0,b0,int(j==4),int(l==4)) for a0,b0 in orbit]
   assert all(row0=={key:rho**r*v for key,v in coeffs[0].items()} for r,row0 in enumerate(coeffs))
   assert all(sum((row0.get(key,K.zero) for row0 in coeffs),K.zero)==K.zero for key in coeffs[0])
  assert len(visited)==25
  total.update(cnt);generic.update(cntg)
  counts.append(dict(missing=missing,pairs=[[i,j],[k0,l]],jacobian=str(jdet),visible=str(s.factor(vd)),hidden=str(s.factor(hd)),base_joint={str(a0):b0//5 for a0,b0 in cnt.items()},generic_joint={str(a0):b0//5 for a0,b0 in cntg.items()}))
assert orbit_count==75 and total[(True,True)]==245 and generic[(True,True)]==250
result=dict(visible_degree=3,hidden_degree=7,visible_pluecker_cubic=str(DV),hidden_quartic_coefficients=list(map(str,w)),hidden_toeplitz=True,
   frame_checks=tests,hidden_coordinate_determinant_identities=25,deck_characters=[1,0,1],normal_degree=10,
   number_generic_lines=int(number),generic_global_residue_trace='zero by Koszul/duality for transverse quintic section',
   jacobian_at_actual_pairlines='15625*psi**2',isolated_line_count=375,exact_orbit_trace_count=orbit_count,
   base_joint={str(a0):b0//5 for a0,b0 in total.items()},generic_joint={str(a0):b0//5 for a0,b0 in generic.items()},
   newly_open_joint=new_joint,phase_families=counts)
(P/'residue.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print({k:v for k,v in result.items() if k!='phase_families'})
