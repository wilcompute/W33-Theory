"""Exact possible triple-insertion poles at the strong Spin11 bath.
Racah-Speiser tensor selection, actual Fock character and B5->D5 branching."""
from itertools import combinations,product,permutations
from collections import Counter,defaultdict
from fractions import Fraction as F
import json
def sign_perm(a):return (-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])
def reflect(v,typ):
 a=list(v[:5]);s=v[5]
 if s==0:return None
 sg=1 if s>0 else -1;s=abs(s)
 if typ=='B':
  if 0 in a or len(set(map(abs,a)))<5:return None
  sg*=(-1)**sum(z<0 for z in a)
  b=list(map(abs,a));sg*=(-1)**sum(x<y for i,x in enumerate(b) for y in b[i+1:])
  a=sorted(b,reverse=True)
 else:
  if len(set(map(abs,a)))<5:return None
  b=list(map(abs,a));sg*=(-1)**sum(x<y for i,x in enumerate(b) for y in b[i+1:])
  neg=sum(z<0 for z in a)%2;a=sorted(b,reverse=True)
  if neg:a[-1]=-a[-1]
 return tuple(a)+(s,),sg
def rs(ct,lam,typ):
 rho=(9,7,5,3,1,1) if typ=='B' else (8,6,4,2,0,1)
 ans=Counter()
 for w,m in ct.items():
  r=reflect(tuple(a+b+c for a,b,c in zip(w,lam,rho)),typ)
  if r:
   v,sg=r;ans[tuple(a-b for a,b in zip(v,rho))]+=sg*m
 assert min(ans.values())>=0
 return {v:m for v,m in ans.items() if m}
def orbit_rho():
 rho=(9,7,5,3,1)
 for p in permutations(range(5)):
  for s in product((-1,1),repeat=5):
   for t in (-1,1):
    yield tuple(s[i]*rho[p[i]] for i in range(5))+(t,),sign_perm(p)*(-1)**sum(x<0 for x in s)*t
def run():
 W=list(product((-1,1),repeat=5))
 O=[w+(s,) for w in W for s in (-1,1)]
 ct=Counter(tuple(map(sum,zip(*(O[i] for i in k)))) for k in combinations(range(64),3))
 # Include degree1 to cover repeated Majorana strings.
 ct.update(O)
 B=rs(ct,(16,0,0,0,0,0),'B');D=rs(ct,(0,)*6,'D')
 # Exact Fock multiplicities via exterior subset DP in B5 weights
 # and spin weight N'-16 (particle-hole transform on one spin).
 fc=Counter({(0,0,0,0,0,-16):1})
 for w in W:
  ww=w+(1,);fc.update({tuple(a+b for a,b in zip(v,ww)):m for v,m in list(fc.items())})
 assert sum(fc.values())==2**32
 rho=(9,7,5,3,1,1);orr=list(orbit_rho())
 def mult(v):
  m=sum(sg*fc.get(tuple(a+b-c for a,b,c in zip(v,rho,z)),0) for z,sg in orr)
  assert m>=0
  return m
 allowed={v:(m,mult(v)) for v,m in B.items()}
 cas=lambda w,r:F(sum(a*(a+2*b) for a,b in zip(w,r)),4)
 rows=[]
 for v,(tm,fm) in allowed.items():
  if not fm:continue
  for u,dm in D.items():
   if v[-1]!=u[-1] or any((a-b)%2 for a,b in zip(v,u)):continue
   if not all(v[i]>=u[i]>=v[i+1] for i in range(4)) or not v[4]>=abs(u[4]):continue
   gap=2*(136-cas(v,(9,7,5,3,1))-0+cas(u,(8,6,4,2,0)))
   assert gap>0
   rows.append(dict(B5=v,D5=u,spin_twice=v[-1],gap=str(gap),Fock_multiplicity=fm,tensor_multiplicity=tm,D5_operator_multiplicity=dm))
 gaps=sorted(set(F(x['gap']) for x in rows));assert F(29) in gaps
 # Polynomial inverse on actual accessible strong-bath subspace.
 # p(H)= (1 - product_g(1-H/g))/H, exact at every candidate pole.
 coeff=[F(1)]
 for g in gaps:
  coeff=[(coeff[i] if i<len(coeff) else 0)-(coeff[i-1]/g if i else 0) for i in range(len(coeff)+1)]
 p=[-z for z in coeff[1:]]
 assert all(sum(c*g**i for i,c in enumerate(p))==1/g for g in gaps)
 return dict(Fock_weight_count=len(fc),B5_tensor_candidates=len(B),B5_Fock_allowed=sum(fm>0 for _,fm in allowed.values()),
  D5_operator_irreps=len(D),rows=rows,possible_poles=list(map(str,gaps)),inverse_polynomial=list(map(str,p)),
  scope='exact necessary pole superset for degree1/3 response on strong H=-2(C11-C10), not all spectral weights or full H6, offsurface dynamics not included')
if __name__=='__main__':print(json.dumps(run(),indent=2))
