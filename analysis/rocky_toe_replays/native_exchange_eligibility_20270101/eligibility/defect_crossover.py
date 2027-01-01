"""Exact circular-block census of commutator defects with one winding reference."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from math import factorial,comb,exp,log,log1p
import itertools as it,json
import mpmath as mp
def A(d):
 return sum((-1)**k*comb(d,k)*factorial(d-k-1)for k in range(d))+(-1)**d
def exact(p):
 c=Counter(sum((s[(i+1)%p]-s[i])%p!=1 for i in range(p))for s in it.permutations(range(p)))
 pred={0:p,**{d:p*comb(p,d)*A(d)for d in range(1,p+1)if A(d)}}
 assert c==pred and sum(pred.values())==factorial(p)
 return dict(p=p,counts=dict(sorted(c.items())),permutations=factorial(p))
def R(p,c):
 # 50 digit finite crossover. Recurrence for a_d=A_d/d!, EGF coefficients
 # a_d = (-1)^d/d! + sum_{k=0}^{d-1}(-1)^k/(k!(d-k)).
 # For moderate p, exact integer inclusion-exclusion remains practical.
 c=mp.mpf(c);out=mp.mpf(1);partial=mp.mpf(1)
 for d in range(1,p+1):
  partial*=c*(1-mp.mpf(d-1)/p)
  if d<3:continue
  ad=mp.mpf(A(d))/factorial(d)
  out+=partial*ad
 return out
def main():
 mp.mp.dps=50
 controls=[exact(p)for p in range(3,9)]
 rows=[]
 for c in ('0.25','0.5','0.8','0.95','1','1.1'):
  x=float(c);limit=exp(-x)*(1-log1p(-x))if x<1 else None
  for p in (20,50,100,250):
   z=R(p,c)
   rows.append(dict(c=c,p=p,normalized_partition=float(z),two_generator_flat_prob=float(1/z**2),
                    limiting_partition=limit))
 out=dict(census=controls,first_block_counts=[A(d)for d in range(1,16)],crossover_rows=rows,
  pure_defect_threshold='beta J = log p - log c')
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print('PASS',sum(x['permutations']for x in controls),'permutations',rows[-1])
if __name__=='__main__':main()
