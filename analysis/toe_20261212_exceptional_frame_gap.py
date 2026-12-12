"""Hierarchical onsite interaction gap on arbitrary real zero-orbital frames.
Applies to E6/E7/E8 with eight exact greedy independent contact rows."""
import json
from fractions import Fraction as F
from math import lcm
import numpy as np
import sympy as sp
from toe_20261212_exceptional_transport import system

def run():
 rows=[];M=F(262);g=F(153,25)
 for n in (6,7,8):
  R,B,K,_=system(n);N=len(R)
  P=K*(K.T*K).inv()*K.T
  assert P.trace()==8 and P.T==P
  # Greedy pivoted Gram-Schmidt of projected coordinate rows.
  C=P.copy();contacts=[];weights=[];residuals=[];gaps=[];gap=None
  for j in range(8):
   i=max(range(N),key=lambda i:C[i,i]);r=F(C[i,i]);assert r>0
   contacts.append(i);residuals.append(r)
   C-=C[:,i]*C[i,:]/C[i,i]
   # Effective onsite norm <=M, projected gap g*r^2.
   gj=g*r*r
   if gap is None:w=F(1);gap=gj
   else:
    w=min(gap/(4*M),gap*gj/(8*M*M))
    # choose a simple rational power of ten below threshold
    w0=F(1)
    while w0>w:w0/=10
    w=w0;gap=w*gj/2
   weights.append(w);gaps.append(gap)
  assert C==sp.zeros(N)
  # Free complement bound from exact residual of rounded inverse.
  D=lcm(*(int(z.q) for z in P));Pn=np.array(D*P,dtype=object).astype(object)
  Pn=np.vectorize(int,otypes=[object])(Pn)
  S=10**8;Y=np.rint(S*np.linalg.inv(B+np.array(P,float))).astype(np.int64).astype(object)
  E=(D*B.astype(object)+Pn)@Y-D*S*np.eye(N,dtype=object)
  er=max(sum(abs(int(z)) for z in E[i]) for i in range(N))
  yn=max(sum(abs(int(z)) for z in Y[i]) for i in range(N))
  delta=F(D*S-er,D*yn);assert delta>0
  V=M*sum(weights)
  # full Hamiltonian Feshbach, gap >=epsilon*projected_gap/2
  eps=min(delta/(4*V),delta*gap/(8*V*V))
  e=F(1)
  while e>eps:e/=10
  rows.append(dict(type='E'+str(n),contacts=contacts,pivot_residual_squared=list(map(str,residuals)),
   interaction_weights=list(map(str,weights)),projected_gap_lower=str(gap),free_gap_lower=str(delta),
   full_onsite_scale=str(e),full_manybody_gap_lower=str(e*gap/2),
   gap_log10=float(np.log10(float(e*gap/2))) if e*gap/2>F(1,10**300) else None))
 return dict(rows=rows,scope='constructive finite-system gap theorem for real skew hopping and spanning contact rows, using hierarchical couplings; coefficients deliberately tiny, not uniform physical phase')
if __name__=='__main__':print(json.dumps(run(),indent=2))
