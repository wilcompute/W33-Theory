from rootdata import *
import json
from pathlib import Path
def main():
 R=roots8();a=(2,-2,0,0,0,0,0,0);b=(0,2,-2,0,0,0,0,0);fam=lambda r,a=a,b=b:int(dot(r,a)+2*dot(r,b))%3
 R6=[r for r in R if dot(r,a)==dot(r,b)==0];S6=simple(R6)
 P=[tuple(F(sum(r[:3]),3)for _ in range(3))+tuple(F(x)for x in r[3:]) for r in R];C6=coord(P,S6);top=max(R6,key=lambda r:sum(C6[tuple(map(F,r))]));marks=tuple(map(int,C6[tuple(map(F,top))]))
 W=sorted(set(p for p,r in zip(P,R)if fam(r)==1));wc=[C6[w]for w in W];rc=[C6[tuple(map(F,r))]for r in R6]
 # paired singlets in each Weyl image
 pairs=[(i,j)for i,u in enumerate(W)for j,v in enumerate(W)if sum(x*y for x,y in zip(u,v))/4==F(1,3)]
 assert len(pairs)==432
 out=[]
 for l in labels(marks,5):
  ph=[sum(x*y for x,y in zip(w,l))for w in wc];pr=[sum(x*y for x,y in zip(w,l))for w in rc]
  if not all(x.denominator==1 for x in ph):continue
  ok=[]
  for i,j in pairs:
   bind=[r for r,t in zip(R6,pr)if t%5==0 and sum(x*y for x,y in zip(r,W[i]))==0 and sum(x*y for x,y in zip(r,W[j]))==0]
   if len(bind)!=8:continue
   # check A2+A1 root connected components
   Z=set(range(8));cp=[]
   while Z:
    v={min(Z)};front=v.copy()
    while front:
     nx={k for t in front for k in Z if dot(bind[t],bind[k])!=0}-v
     v|=nx;front=nx
    Z-=v;cp.append(len(v))
   if sorted(cp)!=[2,6]:continue
   phases=[int(ph[k])%5 for k in (i,j)]
   ok.append((i,j,*phases,int(all(t in (0,1,2)for t in phases))))
  if ok:out.append(dict(labels=l,pairs=len(ok),both_anti=sum(x[-1]for x in ok),example=next((x for x in ok if x[-1]),None)))
 print('classes',len(out),'pairs',sum(x['pairs']for x in out),'both anti',sum(x['both_anti']for x in out))
 assert len(out)==22 and sum(x['pairs']for x in out)==1896 and sum(x['both_anti']for x in out)==848
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
