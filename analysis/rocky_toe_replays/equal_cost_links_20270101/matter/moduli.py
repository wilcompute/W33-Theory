"""Deformations of the actual monad, checked over two finite fields."""
from cubic import *
def mat_rank(p,rows,n):
 return rankmod_rows(rows,n,p)[0]
Adeg=[-1];Ach=[0]
D=[Adeg,BD,[2]*3];C=[Ach,BC,CC]
def hom(i,j,t):
 return [(a,b,m)for a,da in enumerate(D[i])for b,db in enumerate(D[j])if db>=da for m in classify(t,C[j][b]-C[i][a],db-da)]
out=[]
for t in range(5):
 X=hom(0,1,t);Y=hom(1,2,t);target=hom(0,2,t);idx={v:i for i,v in enumerate(target)}
 cols=[]
 for a,j,m in X:
  r=collections.Counter()
  for i in range(3):
   for n,v in FP[i][j]:
    r[idx[a,i,add(m,n)]]+=int(v)
  cols.append(r)
 for j,i,m in Y:
  r=collections.Counter()
  for n,v in GP[j]:r[idx[0,i,add(m,n)]]+=int(v)
  cols.append(r)
 rr=[mat_rank(p,cols,len(target))for p in [101,103,107]]
 assert rr==[len(target)]*3
 hom0=sum(len(hom(i,i,t))for i in range(3))
 out.append(dict(char=t,hom0=hom0,hom1=len(cols),hom2=len(target),modular_ranks=rr,Ext1_dim=len(cols)-len(target)-hom0+int(t==0)))
 print(out[-1],flush=True)
Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+"\n")
