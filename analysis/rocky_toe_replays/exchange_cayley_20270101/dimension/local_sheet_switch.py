"""Bounded-support permutation switches escape collective Slater orthogonality.
Actual finite overlap control and analytic dimension-uniform lower bound.
"""
import math,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from quantum_lift import ground
from vacuum import plane
from cover import exact

def main():
 B=plane(2);edges,*_=exact(B,6);n=len(B);rng=np.random.default_rng(721)
 d=3;u=F(3,5);m=1;h=F(1,2)
 L=h/(2*m)+h**3*d*d/(4*m**3);c=(1-u*u)/(1+u*u)
 exponent=(2*L)**2/(2*c*c)
 assert L==F(17,32) and c==F(8,17) and exponent==F(83521,32768)
 bound=math.exp(-float(exponent));results=[]
 def lift(P):
  N=len(P[0]);A=np.zeros((n*N,n*N))
  for (a,b),p in zip(edges,P):
   A[a*N+np.arange(N),(b-n)*N+p]=1
  return A
 def components(A):
  n=len(A);P=A@A.T;seen=set();cs=[]
  for v in range(n):
   if v in seen:continue
   Q=[v];seen.add(v)
   for x in Q:
    for y in np.flatnonzero(P[x]):
     if int(y) not in seen:Q.append(int(y));seen.add(int(y))
   cs.append(2*len(Q))
  return sorted(cs)
 for N in (2,4,8,16,32,64):
  for model in ('identity','random'):
   P=[(np.arange(N) if model=='identity' else rng.permutation(N)) for _ in edges]
   e=int(rng.integers(21));i,j=rng.choice(N,2,replace=False)
   A=lift(P);old=components(A);E0,V=ground(A)
   old_norm=V[:n*N]@np.linalg.inv(V[n*N:])
   P[e][i],P[e][j]=P[e][j],P[e][i]
   A1=lift(P);new=components(A1);E1,V1=ground(A1)
   assert np.linalg.norm(A1-A)==2. and np.count_nonzero(A1-A)==4
   T1=V1[:n*N]@np.linalg.inv(V1[n*N:])
   diff=float(np.linalg.norm(T1-old_norm));assert diff<=2*float(L)+1e-10
   ov=abs(float(np.linalg.det(V.T@V1)));assert ov>=bound
   sine=np.linalg.svd(V.T@V1,compute_uv=False)
   assert sine.min()>=float(c)-1e-9
   if model=='identity':
    assert old==[14]*N and new==[14]*(N-2)+[28]
   results.append(dict(N=N,model=model,components_before=old,components_after=new,overlap=ov,chart_difference=diff,min_principal_cos=float(sine.min()),vacuum_energy_change=E1-E0))
 out=dict(rigorous_lower_overlap=bound,rigorous_exponent=str(exponent),forward_chart_lipschitz=str(L),principal_cos_lower=str(c),rows=results)
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
