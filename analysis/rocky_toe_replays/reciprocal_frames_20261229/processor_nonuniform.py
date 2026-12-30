"""Nonuniform rank-two finite cap growth and overflow via exact symmetric occupation recurrences."""
from fractions import Fraction as F
import numpy as np
import json
def transitions(m,a,M,p):
 q=1-p
 if m==0:return [(1,1,p),(1,0,q)]
 x=p*(a+1)/(m+1);y=q*(m-a+1)/(m+1)
 if m<M:return [(m+1,a+1,x),(m+1,a,y)]
 z=[(m,a,x*F(a+1,m+1)+y*F(m-a+1,m+1))]
 if a<m:z.append((m,a+1,x*F(m-a,m+1)))
 if a>0:z.append((m,a-1,y*F(a,m+1)))
 return z
def solve(A,b):
 A=[list(row)+[r] for row,r in zip(A,b)]
 n=len(A)
 for i in range(n):
  j=next(j for j in range(i,n) if A[j][i]);A[i],A[j]=A[j],A[i]
  z=A[i][i];A[i]=[x/z for x in A[i]]
  for j in range(n):
   if j!=i:
    z=A[j][i];A[j]=[x-z*y for x,y in zip(A[j],A[i])]
 return [r[-1] for r in A]
def run(M,p):
 q=1-p
 A=[[F(int(i==j)) for j in range(M+1)] for i in range(M+1)]
 for a in range(M+1):
  for m,b,x in transitions(M,a,M,p):A[a][b]-=x
 E=solve(A,[F(1)]*(M+1));f=np.eye(M+1)-np.array(A,float)
 L=max(np.linalg.eigvals(f).real)
 assert float(max(p,q))-1e-10<=L<=1-float(min(p,q)*M/(M+1))+1e-10
 if M==1:assert abs(L-(5+np.sqrt(9-32*float(p*q)))/8)<1e-10
 for m in range(M-1,-1,-1):
  E=[1+sum(x*E[b] for _,b,x in transitions(m,a,M,p)) for a in range(m+1)]
 mean=E[0];ideal=1/p+1/q
 state={(0,0):F(1)};opt=[F(1),F(0),F(0)];out={}
 for n in range(51):
  f=sum(state.values());optf=1-opt[2]
  assert f>=optf
  if n<=M:assert f==optf
  if n==M:assert mean-ideal <= 2/min(p,q)*optf
  if n in (10,22,50):out[n]=float(1-f)
  new={}
  for (m,a),w in state.items():
   for t,b,x in transitions(m,a,M,p):new[t,b]=new.get((t,b),0)+x*w
  state=new
  opt=[opt[0]*q,opt[0]*p+opt[1]*p,opt[2]+opt[1]*q]
 assert ideal<=mean<=1+2/min(p,q)
 return dict(M=M,p=str(p),mean=float(mean),mean_exact=str(mean),optimal_mean=float(ideal),tail_root=float(L),tail_upper=float(1-min(p,q)*M/(M+1)),success=out)
if __name__=='__main__':
 print(json.dumps([run(M,p) for p in [F(1,10),F(1,4),F(1,2)] for M in [1,2,4,8,12]],separators=(',',':')))
