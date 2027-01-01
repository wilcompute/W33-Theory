"""Orthogonality catastrophe in the actual filled-band projected multi-sheet switch."""
import json,math
from fractions import Fraction
from pathlib import Path
import numpy as np
from rank_dynamics import prepare
from quantum_lift import ground
from vacuum import plane
from cover import exact
from rank_limit import e_intervals

def main():
 E,_,en=prepare();B=plane(2);edges,D,C,F,k,chords,_=exact(B,6);n=len(B)
 O=np.zeros((256,21));sB=[];frames=[]
 for x in range(256):
  A=B.copy()
  for j,e in enumerate(chords):
   if x>>j&1:
    u,v=edges[e];A[u,v-n]*=-1
  sB.append(A);frames.append(ground(A)[1])
 for x,(A,V) in enumerate(zip(sB,frames)):
  for i,(u,v) in enumerate(edges):
   Z=A.copy();Z[u,v-n]*=-1
   O[x,i]=abs(float(np.linalg.det(V.T@ground(Z)[1])))
 assert O.min()>0 and O.max()<1
 assert np.max([abs(O[x,i]-O[x^e,i]) for x in range(256) for i,e in enumerate(E)])<1e-12
 # Uniform analytic estimate, T chart norm <3/5. T->B inverse Lipschitz.
 u=Fraction(3,5);L=4*(1+u*u)/(1-u*u)**2
 exponent=2/(L*L*(1+u*u)**2)
 rho_bound=math.exp(-float(exponent))
 assert O.max()<rho_bound
 rng=np.random.default_rng(137);checks=[]
 for R in range(1,6):
  S=1<<R
  for sample in range(3):
   volt=[0]*21
   for i in chords:volt[i]=int(rng.integers(S))
   i=int(rng.integers(21));v=int(rng.integers(1,S))
   def lift(V):
    L=np.zeros((n*S,n*S))
    for (a,b),w in zip(edges,V):
     for j in range(S):L[a*S+j,(b-n)*S+(j^w)]=1
    return L
   x=[sum(((a&volt[e]).bit_count()%2)<<j for j,e in enumerate(chords)) for a in range(S)]
   affected=[a for a in range(S) if (a&v).bit_count()%2]
   assert len(affected)==S//2
   prod=math.prod(O[x[a],i] for a in affected)
   A=lift(volt);E0,V0=ground(A)
   volt[i]^=v;B1=lift(volt);E1,V1=ground(B1)
   explicit=abs(float(np.linalg.det(V0.T@V1)))
   assert abs(explicit-prod)<1e-10
   checks.append(dict(R=R,edge=i,translation=v,affected=len(affected),product=prod,direct=explicit,residual=abs(explicit-prod)))
 # Projected normalized Hamiltonian p_rank>0 <= g rho^(2^(R-1))/d_min.
 # d_min proper rank >= prior static minimum of one-dimensional rowspace (0.008957...).
 d_min=.00895
 Q,ints,_,_=e_intervals();assert min(a for a,b in ints[1:])*100000>1790*Q
 rows=[]
 for R in (1,2,3,4,5,6,7,8,10,12,16,24):
  f=2**(R-1)
  logp=min(0.,math.log10(.1/d_min)-f*float(exponent)/math.log(10))
  rows.append(dict(R=R,log10_numeric_overlap_bound=f*math.log10(float(O.max())),log10_analytic_overlap_bound=-f*float(exponent)/math.log(10),projected_log10_p_rank_nonzero_upper_g_0p1=logp,projected_p_rank_nonzero_bound_g_0p1=(10**logp if logp>-300 else None)))
 result=dict(single_character_overlap_count=O.size,min_overlap=float(O.min()),max_overlap=float(O.max()),rigorous_uniform_exponent=str(exponent),rigorous_uniform_overlap_upper=rho_bound,rank_gap_lower=d_min,direct_checks=checks,scaling=rows)
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({k:v for k,v in result.items() if k!='direct_checks'},indent=2))
if __name__=='__main__':main()
