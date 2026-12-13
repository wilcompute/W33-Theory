"""Fast exact Higgs rank certificate using a split-prime specialization."""
from pathlib import Path
src=Path(__file__).with_name('toe_20261213_E6_spectral_penalty.py').read_text()
exec(src[:src.index('\nroots0=')])
lam=sp.sqrt(sp.Rational(33223801,12525975))
assert fd.subs(z,lam)==0 and ft.subs(z,lam)!=0
# All entries are in multiquadratic Q(sqrt(a²),sqrt(b²),sqrt(lambda²)).
# A splitting prime provides a ring homomorphism on the localization
# containing all entries. Nonzero modular minors lower-bound char0 rank.
from functools import lru_cache
fac=set()
for v in [a2,b2,lam**2]:
 v=sp.Rational(v);fac.update(sp.factorint(v.p));fac.update(sp.factorint(v.q))
p0=1009
while True:
 if all(p0!=int(q) and sp.legendre_symbol(q,p0)==1 for q in fac):break
 p0=int(sp.nextprime(p0))
print('split prime',p0,'radical primes',sorted(fac),flush=True)
@lru_cache(None)
def rat(v):
 v=sp.Rational(v);return int(v.p)%p0*pow(int(v.q)%p0,-1,p0)%p0
@lru_cache(None)
def sqrtmod(v):
 v=sp.Rational(v);ans=1
 for x,e in list(sp.factorint(v.p).items())+[(x,-e) for x,e in sp.factorint(v.q).items()]:
  r=int(sp.sqrt_mod(x,p0));ans=ans*pow(r,e,p0)%p0
 return ans
@lru_cache(None)
def mod(v):
 if v.is_Rational:return rat(v)
 if v.is_Add:return sum(mod(x) for x in v.args)%p0
 if v.is_Mul:
  r=1
  for x in v.args:r=r*mod(x)%p0
  return r
 if v.is_Pow:
  x,e=v.args
  if e.is_Integer:return pow(mod(x),int(e),p0)
  if x.is_Rational and 2*e==int(2*e):return pow(sqrtmod(x),int(2*e),p0)
 raise ValueError(v)
def rankmod(A):
 B=np.array([[mod(v) for v in A.row(i)] for i in range(A.rows)],dtype=np.int64)
 r=0
 for j in range(B.shape[1]):
  k=next((i for i in range(r,len(B)) if B[i,j]),None)
  if k is None:continue
  B[[r,k]]=B[[k,r]]
  B[r]=B[r]*pow(int(B[r,j]),-1,p0)%p0
  for k in range(r+1,len(B)):
   if B[k,j]:B[k]=(B[k]-B[k,j]*B[r])%p0
  r+=1
  if r==len(B):break
 return r
# Same selected exact vacuum and full 834-field action. Exact rank in the
# single doublet block; SM invariance and transposition give all four weights.
field=sp.QQ.algebraic_field(sp.sqrt(a2),sp.sqrt(b2),lam)
rows=[]
for label,penc in [('renormalizable',oldpencil),('spectral',pencil)]:
 D,C=penc(double);rd=exactrank(D+lam*C,field)
 assert D.rows-rd-br[double]==1
 phys={};rank0=0
 for w in groups:
  A,C=penc(w);r0=rankmod(A+lam*C);rank0+=r0
  n=A.rows-r0-br[w];assert n>=0
  if n:phys[str(w)]=n
 # In renormalizable case exact rank separately check octet/triplet reps,
 # hence Weyl orbit and zero weight multiplicities (three by representation).
 if label=='renormalizable':
  for w in [(2,-1,0,0),(0,0,2,0)]:
   A,C=penc(w);assert A.rows-exactrank(A+lam*C,field)-br[w]==1
  assert sum(phys.values())==15
 else:assert sum(phys.values())==4
 # Gauge orbit gives nullity>=66; one doublet pair>=4; confirmed adjoints
 # give >=11 more in renorm case. Modular lower matches exact upper.
 row0=dict(model=label,lambda27=str(lam),full_Hessian_rank=rank0+78,physical_massless_dimension=sum(phys.values()),physical_weights=phys,exact_doublet_block_rank=rd)
 rows.append(row0);print(row0,flush=True)
out=dict(split_prime=p0,polynomial=str(pol),doublet_minor=str(fd),triplet_minor=str(ft),selected=row,rows=rows,scope='Exact rank via splitting-prime lower bound plus gauge and explicit number-field nullity upper bound, SM representation symmetry. Spectral correction is supplied high-degree invariant preserving vacuum, no physical coupling derivation.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_split_prime_certificate.json').write_text(json.dumps(out,indent=2))
