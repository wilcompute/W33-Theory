"""Actual higher-order effect by finite-height monad cup product."""
from exterior import *
def rational(M,n):
 A=s.zeros(n,len(M))
 for j,row in enumerate(M):
  for i,v in row.items():A[i,j]=v
 return A
def h1rep(t):
 B,C,M=dcols(1,0,t,False);A=rational(M,len(C));free=sorted(set(range(len(C)))-set(A.T.rref()[1]));return [C[i]for i in free]
def up(t,u):
 a=h1rep(t);b=h1rep(u)
 B,C,M=dcols(2,1,(t+u)%5,False);A=rational(M,len(C));null=A.T.nullspace();idx={v:i for i,v in enumerate(C)}
 YY=[]
 for n in null:
  Y=s.zeros(len(a),len(b))
  for i,((aa,J,c),m)in enumerate(a):
   for j,((bb,K,d),q)in enumerate(b):
    assert aa==bb==0 and not J and not K;Y[i,j]=sum(v*n[idx[(0,(),add(c,d)),r]]for r,v in red(add(m,q)).items())
  YY.append(Y)
 return a,b,YY
if __name__=='__main__':
 a,b,Y=up(3,0);print('up dims',len(a),len(b),'target',len(Y),'ranks',[v.rank()for v in Y],flush=True)
 data=dict(Q=len(a),u=len(b),target=len(Y),ranks=[v.rank()for v in Y],matrices=[[[str(a)for a in row]for row in y.tolist()]for y in Y])
 Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
