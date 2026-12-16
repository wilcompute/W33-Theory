"""Intrinsic genus-seven quotient model and tetragonal projection.
Use invariant a=x2^3,b=x3^3,c=x2*x3 on Fermat. Eliminate b and a.
Identify genuine branch divisor vs artificial singularity of elimination."""
import sympy as s,json,itertools as it
from pathlib import Path
P=Path(__file__).parent
x=s.symbols('x0:4');r,c,a,b=s.symbols('r c a b')
def main():
 rows=[]
 for row in json.loads((P/'toe_20261215_tianyau_spectral_curve_results.json').read_text())['rows']:
  Q=s.Poly(s.sympify(row['quartic']),*x);inv=0
  for (i,j,k,l),v in Q.terms():
   m=min(k,l);assert (k-m)%3==(l-m)%3==0
   inv+=v*r**j*c**m*a**((k-m)//3)*b**((l-m)//3)
  # b=S-a. equation D a + E(r,c)=0.
  S=-1-r**3;qi=s.Poly(inv.subs(b,S-a).expand(),a);assert qi.degree()==1
  D=qi.nth(1);E=qi.nth(0);assert not D.has(c)
  F=s.expand((-E)*(S*D+E)-D**2*c**3);F=s.primitive(F)[1];assert s.degree(F,c)==4
  disc=s.discriminant(F,c);df=s.factor_list(disc,r);factors=[(s.degree(z,r),m,str(z)) for z,m in df[1]]
  D0=s.Poly(D,r).monic();Disc=s.Poly(disc,r);count=0
  if D0.degree()>0:
   while Disc.rem(D0).is_zero:Disc=Disc.exquo(D0);count+=1
  br=Disc.monic();squarefree=s.gcd(br,br.diff()).degree()==0
  # Good rational specialization, prove generic Galois group S4 from
  # specialization subgroup; quartic irreducibility and unramified.
  witness=None
  for t in range(0,20):
   f=s.Poly(F.subs(r,t),c,domain=s.QQ)
   if f.degree()!=4 or not f.is_irreducible or not f.discriminant():continue
   gp,_=s.polys.numberfields.galois_group(f)
   if gp.order()==24:witness={'r':t,'polynomial':str(f.as_expr()),'group_order':int(gp.order())};break
  assert witness
  # Cross-check good p: reduced genuine discriminant and branch degrees.
  pm=10009
  # sympy rational to modular conversion manually
  bp=s.Poly.from_dict({e:int(z.p)*pow(int(z.q),-1,pm)%pm for e,z in br.terms()},r,modulus=pm)
  fac=s.factor_list(bp)[1]
  # Finite-field quotient count on chart x0!=0 using invariant ring,
  # including eliminated D=0 chart by solving a and b relation separately.
  import numpy as np
  q=np.arange(pm,dtype=np.int64);c2=q*q%pm;c3=c2*q%pm
  dpoly=s.Poly(D,r);ePoly=s.Poly(E,r,c)
  ep=[(int(v)%pm,i,j) for (i,j),v in ePoly.terms()]
  def de(t):return sum(int(z)%pm*pow(t,i[0],pm) for i,z in dpoly.terms())%pm
  N=0
  for t in range(pm):
   S0=(-1-pow(t,3,pm))%pm;D1=de(t);e=sum(v*pow(t,i,pm)*[np.ones(pm,dtype=np.int64),q,c2][j] for v,i,j in ep)%pm
   if D1:
    aa=-e*pow(D1,-1,pm)%pm;N+=int(np.count_nonzero((aa*(S0-aa)-c3)%pm==0))
   else:
    for j in np.flatnonzero(e==0):N+=int(np.count_nonzero((q*(S0-q)-pow(int(j),3,pm))%pm==0))
  # infinity x0=0,x1=1 (free action implies no x0=x1=0 points? check).
  # invariant chart obtained by swapping x0,x1.
  inf=Q.as_expr().subs({x[0]:0,x[1]:1});pi=s.Poly(inf,x[2],x[3]);Ii=0
  for (k,l),v in pi.terms():
   m=min(k,l);Ii+=v*c**m*a**((k-m)//3)*b**((l-m)//3)
  Ii=s.Poly(Ii.subs(b,-1-a),a);Dd=int(Ii.nth(1))%pm;Ee=s.Poly(Ii.nth(0),c)
  ex=sum(int(v)%pm*[np.ones(pm,dtype=np.int64),q,c2][i[0]] for i,v in Ee.terms())%pm
  if Dd:
   aa=-ex*pow(Dd,-1,pm)%pm;ni=int(np.count_nonzero((aa*(-1-aa)-c3)%pm==0))
  else:
   ni=sum(int(np.count_nonzero((q*(-1-q)-pow(int(j),3,pm))%pm==0)) for j in np.flatnonzero(ex==0))
  # x0=x1=0: Fermat forces x2,x3 nonzero, Q must not vanish; check.
  assert s.gcd(s.Poly(Q.as_expr().subs({x[0]:0,x[1]:0,x[2]:1}),x[3]),s.Poly(1+x[3]**3,x[3])).degree()==0
  print(row['char'],'D',D,'branch degree',br.degree(),'simple',squarefree,'D exponent',count,'S4',witness,'points',N+ni,flush=True)
  rows.append({'char':row['char'],'D':str(D),'E':str(E),'quartic_over_Qr':str(F),'discriminant_factor_degrees_multiplicity':factors,'elimination_artifact_D_multiplicity':count,'genuine_branch_degree':br.degree(),'genuine_branch_squarefree':squarefree,'simple_branch_polynomial':str(br.as_expr()),'specialization_S4':witness,'branch_prime10009_factor_degrees':[(int(z.degree()),int(m)) for z,m in fac],'quotient_points_F10009':int(N+ni),'affine_points':N,'infinity_points':int(ni),'trace_H1':int(pm+1-(N+ni))})
 return {'rows':rows,'scope':'intrinsic tetragonal map of actual C3 quotient curve, canonical up to PGL2 in fixed invariant x0:x1 pencil. S4 geometric monodromy follows simple branching and connectedness; no natural native spatial rank14 projection established.'}
if __name__=='__main__':(P/'toe_20261215_tetragonal_spectral_marking_results.json').write_text(json.dumps(main(),indent=2,default=lambda x:int(x))+'\n')
