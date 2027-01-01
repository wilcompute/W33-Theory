"""Exact ambient basepoint split and generic instanton zero-mode screen along neutrino path."""
import itertools as it,json
from collections import Counter
from pathlib import Path
import sympy as s
P=Path(__file__).resolve().parent
K=s.QQ.cyclotomic_field(5);z=K.unit
x=s.symbols('x0:5');a,b,c,d=x[1:];t,A,B=s.symbols('t A B')
f0=[s.expand(s.sympify(w)) for w in json.loads((P/'source_aligned.json').read_text())['cubics']]
f=f0[:]
f[0]+=(-2*t*d**2)*b+(-3*t/2-t*t)*a*a*c+4*t*c*c*d/3
f[1]-=(-2*t*d*d)*a;f[2]-=(-3*t/2-t*t)*a*a*a;f[3]-=4*t*c*c*a/3;f[4]+=(5*t-t*t)*a*a*d
f=list(map(s.expand,f));assert s.expand(sum(x[i+1]*f[i] for i in range(4)))==0
# Exact ambient base scheme at t=0 in four slice charts.
charts=[]
for i in range(4):
 y=[v for j,v in enumerate(x[1:]) if j!=i];G=s.groebner([v.subs(x[i+1],1) for v in f0],*y,domain=s.QQ)
 charts.append(list(map(str,G.polys if False else list(G))))
assert charts[1]==['1'] and charts[2]==['1']
Ga=s.groebner([b+s.Rational(2,3)*d*d,c*c+2*d**3,c*d,d**4],b,c,d,domain=s.QQ)
assert s.groebner([p.subs(a,1) for p in f0],b,c,d,domain=s.QQ)==Ga
assert s.groebner([p.subs(d,1) for p in f0],a,b,c,domain=s.QQ)==s.groebner([a,b,c],a,b,c,domain=s.QQ)
# Reduced orbit points for t!=0: five distinct d roots and d-axis.
q=1-s.Rational(27,4)*t**3-t**4/6;sub={a:1,b:-s.Rational(2,3)*d*d,c:-s.Rational(4,3)*d**4/t}
ideal=d**5+s.Rational(9,8)*t*t
assert all(s.cancel(s.rem(s.cancel(p.subs(sub)),ideal,d))==0 for p in f)
assert all(p.subs({a:0,b:0,c:0,d:1})==0 for p in f)
qeval=s.factor(s.rem(s.cancel((a**5+b**5+c**5+q*d**5).subs(sub)),ideal,d))
assert s.expand(qeval-(1-s.Rational(9,8)*t*t)*q)==0
# Generic determinant test along the path. For t varying, rho^5=1/q is irreducible:
# q has simple roots and pole valuation of 1/q at one root is -1.
assert s.gcd(q,s.diff(q,t))==1 or s.degree(s.gcd(q,s.diff(q,t)),t)==0
# pair line U_i=1,U_j=A; V_k=1,V_l=B. Substitute phases A=-z^mu,B=-z^nu.
# If coordinate d appears, the corresponding ratio includes rho.
def zero(p,mu,nu,rhoa,rhob):
 poly=s.Poly(s.expand(p),t,A,B);terms=poly.terms()
 if not terms:return True
 quot=max((j*rhoa+k*rhob)//5 for (i,j,k),v in terms)
 rows={}
 for (i,j,k),v in terms:
  exp=j*rhoa+k*rhob;r=exp%5;n=quot-exp//5
  fact=K.convert(v)*(-z**mu)**j*(-z**nu)**k
  qpoly=s.Poly(t**i*q**n,t)
  for (powt,),coeff in qpoly.terms():
   key=(r,powt);rows[key]=rows.get(key,K.zero)+fact*K.convert(coeff)
 return not any(rows.values())
def hidden(U,V):
 n=9;k=7;N=18
 def F(v):
  m=s.zeros(k,N)
  for i in range(k):
   for j,w in enumerate(v[:3]):m[i,i+j]=w
   for j,w in enumerate([v[3],v[4],7*v[0]]):m[i,n+i+j]=w
  return m
 X,Y=F(U),F(V);J=s.zeros(N)
 for j in range(n):J[j,N-1-j]=1;J[N-1-j,j]=-1
 Z=X*J*Y.T;assert Z==Z.T
 return s.factor(Z.det(method='domain-ge'))
base={(r['missing'],tuple(tuple(x) for x in r['pairs']),tuple(r['phases'])):r for r in json.loads((P/'lines.json').read_text())['rows']}
changes=Counter();new_joint=[]
out=[]
for m in range(5):
 i,*rest=sorted(set(range(5))-{m})
 for j in rest:
  k,l=sorted(set(rest)-{j})
  U=[0]*5;V=U.copy();U[i]=1;U[j]=A;V[k]=1;V[l]=B
  # If x0 present, it is necessarily U_i=1, s linear; visible connecting determinant is sum U·f(V).
  videt=0 if m==0 else sum(U[k0+1]*f[k0].subs(dict(zip(x,V))) for k0 in range(4))+U[0]*f[4].subs(dict(zip(x,V)))
  hidet=hidden(U,V)
  for mu,nu in it.product(range(5),repeat=2):
   vz=zero(videt,mu,nu,int(j==4),int(l==4));hz=zero(hidet,mu,nu,int(j==4),int(l==4))
   out.append(dict(missing=m,pairs=[[i,j],[k,l]],phases=[mu,nu],visible_nonzero=not vz,hidden_nonzero=not hz))
   pre=base[m,((i,j),(k,l)),(mu,nu)];old=(not pre['h0_Vminus1'],not pre['h0_hidden']);new=(not vz,not hz)
   changes[(old,new)]+=1
   if all(new) and not all(old):
    # rho=1+O(t³), so the first derivative equals t derivative at fixed pair ratios.
    p=s.Poly(s.diff(videt,t).subs(t,0),A,B)
    der=sum((K.convert(val)*(-z**mu)**i0*(-z**nu)**j0 for (i0,j0),val in p.terms()),K.zero)
    assert der
    new_joint.append(dict(missing=m,pairs=[[i,j],[k,l]],phases=[mu,nu],visible_det_first_derivative=str(K.to_sympy(der))))
counts=Counter((r['visible_nonzero'],r['hidden_nonzero']) for r in out)
assert len(out)==375 and all(n%5==0 for n in counts.values())
data=dict(ambient_chart_ideals_t0=charts,fat_point_basis=['1','d','d²','d³','c'],fat_point_character_weights=[0,3,1,4,2],generic_orbit_equations='a=1, b=-2d²/3, c=-4d⁴/(3t), d⁵=-9t²/8 plus d-axis',base_orbit_quintic_value=str(qeval),generic_joint_Pfaffian_screen_quotient={str(k):v//5 for k,v in counts.items()},quotient_transition_counts={str(k):v//5 for k,v in changes.items()},new_joint_first_derivative=new_joint,rows=out)
(P/'deform.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8');print({k:v for k,v in data.items() if k!='rows'})
