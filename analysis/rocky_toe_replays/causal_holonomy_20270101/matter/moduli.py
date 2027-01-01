"""All infinitesimal visible-bundle moduli are monadic; missing conjugate persists."""
from exterior import *
D=[[-1],BD,[2]*3];C=[[0],BC,CC]
def hom(i,j,t):
 return [(a,b,m)for a,da in enumerate(D[i])for b,db in enumerate(D[j]) for m in mons(db-da)if (C[j][b]-C[i][a]-w(m))%5==t]
out=[]
for t in range(5):
 X=hom(0,1,t);Y=hom(1,2,t);target=hom(0,2,t);idx={v:i for i,v in enumerate(target)}
 cols=[]
 for a,j,m in X:
  r=co.Counter()
  for i in range(3):
   for n,v in FP[i][j]:r[idx[a,i,add(m,n)]]+=v
  cols.append(r)
 for j,i,m in Y:
  r=co.Counter()
  for n,v in GP[j]:r[idx[0,i,add(m,n)]]+=v
  cols.append(r)
 rr=[rank(cols,p)for p in [101,103]]
 rY=[rank(cols[len(X):],p)for p in [101,103]]
 assert rr==rY==[len(target)]*2
 hom0=sum(len(hom(i,i,t))for i in range(3))
 out.append(dict(char=t,hom0=hom0,hom1=len(cols),hom2=len(target),derivative_rank=rr,f_only_rank=rY,Ext1=len(cols)-len(target)-hom0+int(t==0)))
 print(out[-1])
assert all(s.expand(x)==0 for x in F*s.Matrix(g))
from pathlib import Path
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
