"""Arithmetic replay for simultaneous SU(3) product-bundle charge frontier."""
import itertools as it, json, sys
from fractions import Fraction as F
from pathlib import Path
# Necessary and sufficient condition proved in companion report using pi8(SU3)=Z12.
pairs=[(a,b) for a,b in it.product(range(1,13),repeat=2) if a*b%12==0]
front=[p for p in pairs if not any(q!=p and q[0]<=p[0] and q[1]<=p[1] for q in pairs)]
assert front==[(1,12),(2,6),(3,4),(4,3),(6,2),(12,1)]
rows=[]
for a,b in front:
 lo=max([F(b-d,c-a) for c,d in front if c>a]+[F(0)])
 hi=min([F(d-b,a-c) for c,d in front if c<a],default=None)
 rows.append(dict(a=a,b=b,product=a*b,dirac_index=str(F(-a*b,12)),cost_ratio_lower=str(lo),cost_ratio_upper=str(hi) if hi is not None else None))
assert [r for r in rows if r['b']==3][0]['a']==4
assert min(a+b for a,b in pairs)==7
assert all(a*b==12 for a,b in front)
assert sum(a*b%12==0 for a,b in it.product(range(12),repeat=2))==40
out=dict(obstruction_order=12,minimum_ambient_dimension_nonzero_product=8,pareto=rows,minimum_sum=7,minimum_second_charge_for_index_three=4,residue_pairs_allowed=40)
# Exact integer witnesses for full off-shell composite connection symbol.
import numpy as np
def mod_rank(A,p=101):
 A=np.array(A,dtype=np.int64)%p;r=0
 for j in range(A.shape[1]):
  piv=np.flatnonzero(A[r:,j])
  if not len(piv):continue
  i=r+int(piv[0]);A[[i,r]]=A[[r,i]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
  for i in range(r+1,len(A)):A[i]=(A[i]-A[i,j]*A[r])%p
  r+=1
  if r==len(A):break
 return r
rng=np.random.default_rng(1312);symbol=[]
for q in range(1,6):
 B=rng.integers(-2,3,size=(3,q,3))+1j*rng.integers(-2,3,size=(3,q,3));cols=[];cols2=[]
 for i,j,f in it.product(range(q),range(3),(1,1j)):
  h=np.zeros((q,3),complex);h[i,j]=f;us=[];ss=[]
  for b in B:
   a=h.conj().T@b-b.conj().T@h;diag=a.diagonal().imag.astype(int).tolist()
   o=[int(a[k,l].real) for k,l in [(0,1),(0,2),(1,2)]]+[int(a[k,l].imag) for k,l in [(0,1),(0,2),(1,2)]]
   us+=diag+o;ss+=[diag[0]-diag[2],diag[1]-diag[2]]+o
  cols.append(us);cols2.append(ss)
 ur,sr=mod_rank(cols),mod_rank(cols2)
 assert ur==min(6*q,27) and sr==min(6*q,24)
 symbol.append(dict(ambient=q+3,U3_rank=ur,SU3_rank=sr,background_real=B.real.astype(int).tolist(),background_imag=B.imag.astype(int).tolist()))
out['exact_symbol_witnesses']=symbol

print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
