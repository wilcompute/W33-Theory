"""Two geometrically related proper-time samples determine a bounded generator;
   exact Pell approximants and quantitative instability."""
import json, math
from pathlib import Path
import numpy as np
from scipy.linalg import expm
P=Path(__file__).parent
def pell(n):
 a,b=1,0
 for i in range(n):a,b=5*a+12*b,2*a+5*b
 assert a*a-6*b*b==1
 return a,b,1/(math.sqrt(6)*(a+math.sqrt(6)*b))
def cert(B):
 n=0
 while True:
  a,b,d=pell(n)
  if B*d<=.5:return a,b,d,n
  n+=1
def norm(M):return float(np.linalg.norm(M,2))
def unit(H,t):return expm(-1j*H*t)
def main():
 rng=np.random.default_rng(20270101); rows=[]
 for B in [1,2,5,10,25,50,100,250,1000]:
  a,b,d,n=cert(B); amp=2*(a+b)/d
  worst=0; err=0
  for _ in range(25):
   def mat():
    x=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); x=(x+x.conj().T)/2;return x/norm(x)*B
   H,G=mat(),mat()
   u,v=unit(H,1),unit(H,1/math.sqrt(6))
   w,z=unit(G,1),unit(G,1/math.sqrt(6))
   eps=max(norm(u-w),norm(v-z))
   # v^a u^-b is exactly exp(-i d H); finite floating powers audited
   combined=np.linalg.matrix_power(v,a)@np.linalg.matrix_power(u.conj().T,b)
   err=max(err,norm(combined-unit(H,d)))
   rat=norm(H-G)/(amp*eps)
   assert rat<1+1e-10
   worst=max(worst,rat)
  rows.append(dict(B=B,pell=[a,b],delta=d,n=n,amplification=amp,amplification_over_B2=amp/B**2,max_bound_ratio=worst,combination_residual=err))
 aliases=[]
 for n in range(1,7):
  a,b,d=pell(n); E=2*math.pi*a; eps=2*abs(math.sin(math.pi*d))
  # H=+E/2, G=-E/2 (bounded by B), exact first-tick collision
  aliases.append(dict(n=n,integer=a,B=E/2,generator_difference=E,tick1_error=0,tick2_error=eps,condition=E/eps,condition_over_B2=(E/eps)/(E/2)**2))
 out=dict(unwrapping=rows,near_aliases=aliases)
 (P/'results.json').write_text(json.dumps(out,indent=2)+'\n')
 print('225 matrix trials; worst combination residual',max(r['combination_residual'] for r in rows))
 print('Pell alias condition/B²', [r['condition_over_B2'] for r in aliases])
if __name__=='__main__':main()
