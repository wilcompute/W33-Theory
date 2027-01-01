"""Exact first-order Higgs-preserving deformations at Pass13198 aligned rational point."""
from functools import lru_cache
from pathlib import Path
import itertools as it,json
import sympy as s
P=Path(__file__).resolve().parent
x=s.symbols('x1:5')
@lru_cache(None)
def mon(d,c):
 if d<0:return ()
 return tuple(t for t in it.product(range(d+1),repeat=4) if sum(t)==d and sum((i+1)*a for i,a in enumerate(t))%5==c%5)
def poly(t):return s.prod(a**b for a,b in zip(x,t))
def coeff(p,mons):
 p=s.Poly(s.expand(p),*x)
 return [p.coeff_monomial(m) for m in mons]
src=json.loads((P/'source_aligned.json').read_text())
f=list(map(s.sympify,src['cubics']))+[s.sympify(src['quintic'])]
ch=[0,4,3,2,1,0];deg=[3]*5+[5]
assert s.expand(sum(a*b for a,b in zip(x,f)))==0
assert s.groebner(f,*x,domain=s.QQ,order='grevlex').is_zero_dimensional
# Hoppe stability of SU(4) monad on cover (compare prior rational stable witness).
all3=sum([mon(3,c) for c in range(5)],())
all2=sum([mon(2,c) for c in range(5)],())
cubic_rank=s.Matrix([coeff(v,all3) for v in f[:5]]).rank()
cols=[]
for i,j in it.combinations(range(5),2):
 v=[0]*5;v[i]=f[j];v[j]=-f[i];cols.append(v)
for m in all2:cols.append([a*poly(m) for a in x]+[0])
S=s.Matrix([sum([coeff(v,all3) for v in col],[]) for col in cols]);sr=S.rank()
assert cubic_rank==5 and sr==20

def rows(c,d,F=f):
 T=mon(d,c)
 labs=[(i,m) for i,h in enumerate(ch) for m in mon(d-deg[i],c-h)]
 return s.Matrix([coeff(F[i]*poly(m),T) for i,m in labs]),labs
def basis(c):
 A,_=rows(c,3)
 piv=set(A.rref()[1]);return [m for i,m in enumerate(mon(3,c)) if i not in piv]
B={t:basis(t) for t in range(5)}
assert all(len(v)==3 for v in B.values())
N={}
for c in range(5):
 A,_=rows(c,6);ns=A.nullspace()
 assert len(ns)==int(c in (0,4))
 if ns:
  la=ns[0];k=next(i for i,v in enumerate(la) if v);la=la/la[k];N[c]=(la,k)
variations=[]
for i,j in it.combinations(range(4),2):
 for m in mon(2,-1-i-j):
  v=[0]*6;v[i]=poly(m)*x[j];v[j]=-poly(m)*x[i]
  omitted=(i,j)==(0,2) and m==(2,0,0,0)
  variations.append((f'A{i+1}{j+1}:{poly(m)}',v,omitted))
for i,d in [(4,3),(5,5)]:
 for m in mon(d,ch[i]):
  v=[0]*6;v[i]=poly(m)
  omitted=i==4 and m==(2,0,0,1)
  variations.append((f'f{i}:{poly(m)}',v,omitted))
def add(a,b):return tuple(i+j for i,j in zip(a,b))
def table(c,u,v,la):return s.Matrix([[la[mon(6,c).index(add(i,j))] for j in B[v]] for i in B[u]])
# aligned assignment sh=1, a=h=2: up (3,1)->4, neutrino (0,4)->4
U=table(4,3,1,N[4][0]);Nu=table(4,0,4,N[4][0]);assert U.rank()==1 and Nu==s.zeros(3)
L=s.Matrix.hstack(*U.T.nullspace());R=s.Matrix.hstack(*U.nullspace())
def test(keep_zeros):
 vs=[v for v in variations if not(keep_zeros and v[2])];n=len(vs);n0=len(mon(6,0));n4=len(mon(6,4))
 eq=[]
 for c,(la,k) in N.items():
  A,labs=rows(c,6);T=mon(6,c);D=[]
  for name,df,omit in vs:
   D.append(s.Matrix([sum(a*b for a,b in zip(coeff(df[i]*poly(m),T),la)) for i,m in labs]))
  D=s.Matrix.hstack(*D)
  Z=s.zeros(A.rows,n0 if c==4 else n4)
  eq.append(D.row_join(Z).row_join(A) if c==4 else D.row_join(A).row_join(Z))
  fix=s.zeros(1,n+n0+n4);fix[0,n+(n0 if c==4 else 0)+k]=1;eq.append(fix)
 M=s.Matrix.vstack(*eq);ker=M.nullspace();K=s.Matrix.hstack(*ker)
 assert M*K==s.zeros(M.rows,K.cols)
 NU=[];UP=[];both=[]
 for z in ker:
  l=z[n+n0:,0];dn=table(4,0,4,l);du=L.T*table(4,3,1,l)*R
  NU.append(s.Matrix(list(dn)));UP.append(s.Matrix(list(du)));both.append(dn)
 Nmat=s.Matrix.hstack(*NU);Umat=s.Matrix.hstack(*UP)
 rankN=Nmat.rank();rankU=Umat.rank()
 Nker=Nmat.nullspace();rankUsilent=(Umat*s.Matrix.hstack(*Nker)).rank() if Nker else 0
 # physical nonzero tangent representatives with one of the two coefficients released
 witnesses=[]; second=[]
 for k,z in enumerate(ker):
  if NU[k].is_zero_matrix and UP[k].is_zero_matrix:continue
  # Solve exact second-order Higgs constraints along the reported first-order vector.
  df=[sum(z[j]*vs[j][1][i] for j in range(n)) for i in range(6)]
  rhs=[]
  for c,(lam,kfix) in N.items():
   dA,_=rows(c,6,df);dlam=z[n:n+n0,0] if c==0 else z[n+n0:,0]
   rhs.append(-dA*dlam);rhs.append(s.zeros(1,1))
  rhs=s.Matrix.vstack(*rhs)
  if M.row_join(rhs).rank()>M.rank():
   second.append({'integrable_to_second_order':False})
  else:
   xx,pp=M.gauss_jordan_solve(rhs); xx=xx.subs(dict((p,0) for p in pp));assert M*xx==rhs
   d1=table(4,3,1,z[n+n0:,0]);d2=table(4,3,1,xx[n+n0:,0])
   # For a rank-one U, choose an actual nonzero heavy pivot, then subtract heavy-channel elimination.
   hi,hj=next((i,j) for i,j in it.product(range(3),repeat=2) if U[i,j])
   il=[i for i in range(3) if i!=hi];jl=[j for j in range(3) if j!=hj]
   # Here U has only one nonzero entry at the heavy pivot (checked below).
   assert len([x for x in U if x])==1
   G=d2.extract(il,jl)-d1.extract(il,[hj])*d1.extract([hi],jl)/U[hi,hj]
   # Formal extension of this specific direction to order six, with free higher coefficients fixed to zero.
   zz=[None,z,xx];hseries=[U,d1,d2]
   failed=None
   for order in range(3,7):
    rhs2=[]
    for c,(lam,kfix) in N.items():
     v0=s.zeros(rows(c,6)[0].rows,1)
     for j in range(1,order):
      zzj=zz[j];zzi=zz[order-j]
      dfj=[sum(zzj[k]*vs[k][1][i] for k in range(n)) for i in range(6)]
      dAj,_=rows(c,6,dfj)
      dlami=zzi[n:n+n0,0] if c==0 else zzi[n+n0:,0]
      v0+=dAj*dlami
     rhs2.extend([-v0,s.zeros(1,1)])
    rhs2=s.Matrix.vstack(*rhs2)
    if M.row_join(rhs2).rank()>M.rank():
     failed=order;break
    sol,free=M.gauss_jordan_solve(rhs2);sol=sol.subs(dict((p,0) for p in free));zz.append(sol)
    hseries.append(table(4,3,1,sol[n+n0:,0]))
   ordermax=len(hseries)-1
   # Heavy Schur expansion E=Yll−Ylh Yhh^-1 Yhl, through formal order.
   invers=[1/U[hi,hj]]
   for order in range(1,ordermax+1):
    invers.append(-sum(hseries[j][hi,hj]*invers[order-j] for j in range(1,order+1))/U[hi,hj])
   eff=[]
   for order in range(1,ordermax+1):
    g=hseries[order].extract(il,jl)
    for j in range(order+1):
     for k2 in range(order-j+1):
      g-=hseries[j].extract(il,[hj])*invers[k2]*hseries[order-j-k2].extract([hi],jl)
    eff.append({'order':order,'rank':g.rank(),'matrix':[[str(x) for x in row] for row in g.tolist()]})
   # Test whether this selected formal series closes to an exact polynomial path.
   tau=s.symbols('t')
   ft=[f[i]+sum(tau**k*sum(zz[k][j]*vs[j][1][i] for j in range(n)) for k in range(1,len(zz))) for i in range(6)]
   exact_path=True; lams={}
   for c,(lam,kfix) in N.items():
    off=n if c==0 else n+n0
    Ltau=lam+sum((tau**k*zz[k][off:off+len(lam),0] for k in range(1,len(zz))),s.zeros(len(lam),1))
    lams[c]=Ltau
    # Extract coefficients in x with tau as symbolic coefficient using ordinary Poly.
    prod=rows(c,6,ft)[0]*Ltau
    exact_path &= all(s.expand(y)==0 for y in prod)
   exact_tables={name:table(c,i,j,lams[c]).applyfunc(s.factor) for name,c,i,j in [('up',4,3,1),('neutrino',4,0,4),('down',0,3,2),('lepton',0,0,0)]}
   # rank over Q(t); direct symbolic minors to avoid any ambiguity.
   exact_ranks={name:M1.rank() for name,M1 in exact_tables.items()}
   second.append({'exact_polynomial_path':bool(exact_path),'exact_path_generic_ranks':exact_ranks,'exact_path_tables':{name:[[str(x) for x in row] for row in a.tolist()] for name,a in exact_tables.items()},'integrable_to_second_order':True,'formal_map_coefficients':[{vs[k][0]:str(zv[k]) for k in range(n) if zv[k]} for zv in zz[1:]],'formal_neutrino_orders':[[[str(x) for x in row] for row in table(4,0,4,zv[n+n0:,0]).tolist()] for zv in zz[1:]],'formal_order_reached':ordermax,'obstruction_order':failed,'formal_effective_light_orders':eff,'dUpLight_effective_second_order' :[[str(x) for x in row] for row in G.tolist()],
   'dUpLight_effective_second_order_rank':G.rank()})
  witnesses.append({'map_variation' :{vs[i][0]:str(z[i]) for i in range(n) if z[i]},'dNeutrino':[[str(a) for a in row] for row in both[k].tolist()],
   'dUpLight':[[str(a) for a in row] for row in s.Matrix(2,2,list(UP[k])).tolist()]})
 return dict(keep_two_zeros=keep_zeros,parameters=n,constraint_rank=M.rank(),tangent_dimension=K.cols,
 dNeutrino_span_rank=rankN,dUpLight_span_rank=rankU,dUpLight_rank_when_dNeutrino_zero=rankUsilent,
 combined_rank=Nmat.col_join(Umat).rank(),nontrivial_basis_witnesses=witnesses,second_order=second)
out=[test(True),test(False)]
out[0]['base_stability']={'cubic_rank':cubic_rank,'skew_quadratic_constraint_rank':sr,'projective_base_locus_empty':True}
(P/'tangent.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps([{k:v for k,v in row.items() if k!='nontrivial_basis_witnesses'} for row in out],indent=2))
