"""Finite-field Macaulay rank certificate for the actual rational boundary quintic."""
import itertools as it, json,time
from pathlib import Path
import sympy as s
import numpy as np
P=Path(__file__).resolve().parent
x=s.symbols('x0:5')
data=json.loads((P/'conic_boundary.json').read_text(encoding='utf-8'))
base=s.sympify(data['source_quintic'])
# Primitive coefficient reduction appropriate for base point.
def compositions(n,k):
 if k==1:
  yield (n,);return
 for a in range(n+1):
  for b in compositions(n-a,k-1):yield (a,*b)
def weight(a):return sum(i*d for i,d in enumerate(a))%5
def rank_certificate(F,p,d=16):
 derivatives=[s.Poly(s.diff(F,y),*x,modulus=p).terms()for y in x]
 mons=list(compositions(d,5));factors=list(compositions(d-4,5))
 rows={}
 t=time.time()
 for phase in range(5):
  targets=sorted((a for a in mons if weight(a)==phase),reverse=True)
  idx={a:i for i,a in enumerate(targets)}
  nr=sum(1 for j in range(5) for b in factors if (weight(b)-j)%5==phase)
  mat=np.zeros((nr,len(targets)),dtype=np.int16);r=0
  for j in range(5):
   for b in factors:
    if (weight(b)-j)%5!=phase:continue
    for a,v in derivatives[j]:
     if v:mat[r,idx[tuple(i+k for i,k in zip(a,b))]]=int(v)%p
    r+=1
  # eliminate rows using fixed pivot order, uint16 and field operations.
  rank=0
  for c in range(mat.shape[1]):
   pivots=np.flatnonzero(mat[rank:,c])
   if not len(pivots): continue
   i=rank+int(pivots[0]);mat[[rank,i],:]=mat[[i,rank],:]
   mat[rank,c:]=(mat[rank,c:]*pow(int(mat[rank,c]),-1,p))%p
   ch=np.flatnonzero(mat[rank+1:,c])+rank+1
   for batch in range(0,len(ch),64):
    rr=ch[batch:batch+64]
    mat[rr,c:]=(mat[rr,c:]-mat[rr,c,None]*mat[rank,c:])%p
   rank+=1
  rows[str(phase)]={'rows':nr,'columns':len(targets),'rank':rank}
  print(p,phase,rows[str(phase)],'seconds',time.time()-t,flush=True)
 return rows
if __name__=='__main__':
 result=rank_certificate(base,17)
 assert sum(x['columns']for x in result.values())==4845
 assert all(x['rank']==x['columns']for x in result.values())
 out={'prime':17,'degree':16,'certificate':result,'full_total_rank':4845,'global_smoothness':True,'proof':'degree sixteen is spanned by quartic gradient ideal; no projective common zero in algebraic closure, smooth good reduction implies smooth characteristic zero'}
 (P/'smoothness.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
