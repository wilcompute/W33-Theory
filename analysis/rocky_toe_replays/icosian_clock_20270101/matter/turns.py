from rootdata import *
from pathlib import Path
import json
R=roots8();a=(2,-2,0,0,0,0,0,0);b=(0,2,-2,0,0,0,0,0);fam=lambda r:int(dot(r,a)+2*dot(r,b))%3
R6=[r for r in R if dot(r,a)==dot(r,b)==0];S6=simple(R6)
P=[tuple(F(sum(r[:3]),3)for _ in range(3))+tuple(F(x)for x in r[3:])for r in R];C6=coord(P,S6);top=max(R6,key=lambda r:sum(C6[tuple(map(F,r))]));marks=tuple(map(int,C6[tuple(map(F,top))]))
W=sorted(set(p for p,r in zip(P,R)if fam(r)==1));wc=[C6[w]for w in W];rc=[C6[tuple(map(F,r))]for r in R6];I={w:i for i,w in enumerate(W)}
pairs=[(i,j)for i,u in enumerate(W)for j,v in enumerate(W)if dot(u,v)==F(1,3)]
def partner(i,j):return I.get(tuple(-x-y for x,y in zip(W[i],W[j])))
res=Counter();wins={}
for l in labels(marks,5):
 ph=[sum(x*y for x,y in zip(w,l))for w in wc];pr=[sum(x*y for x,y in zip(w,l))for w in rc]
 if not all(x.denominator==1 for x in ph):continue
 ph=[int(x)%5 for x in ph]
 for i,j in pairs:
  if ph[i]==ph[j] or not all(t in (0,1,2)for t in (ph[i],ph[j])):continue
  bind=[r for r,t in zip(R6,pr)if t%5==0 and dot(r,W[i])==0 and dot(r,W[j])==0]
  if len(bind)!=8:continue
  centers=[k for k in range(27)if partner(i,k)!=None and partner(j,k)!=None]
  ten=[k for k in range(27)if k not in (i,j) and partner(i,k)==None and partner(j,k)==None]
  assert len(centers)==5 and len(ten)==10
  group=[(k,[v for v in centers if v==k or tuple(x-y for x,y in zip(W[k],W[v]))in bind])for k in centers]
  if sorted(len(v)for k,v in group)!=[2,2,3,3,3]:continue
  phases=sorted((ph[i],ph[j]));shift=(-sum(phases))%5
  missing=set(range(5))-{1,2,*((-t)%5 for t in phases)};assert len(missing)==1
  m=(-next(iter(missing)))%5
  color=next(ph[k]for k,v in group if len(v)==3);weak=next(ph[k]for k,v in group if len(v)==2)
  counts=Counter(ph[k]for k in ten);key=(tuple(phases),color,weak,tuple(sorted(counts.items())),m,counts[m])
  res[key]+=1
  if counts[m]==0:wins.setdefault(key,dict(labels=l,pair=[i,j],phases=[ph[i],ph[j]],color=color,weak=weak))
print('distinct-phase candidates',sum(res.values()),'classes',len(res),'no 10 mirrors',sum(n for k,n in res.items()if not k[-1]),flush=True)
for k,n in res.items():print(k,n,wins.get(k),flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(total=sum(res.values()),unmirrored=sum(n for k,n in res.items()if not k[-1]),data=[dict(phases=k[0],color=k[1],weak=k[2],ten_phases=k[3],mirror_phase=k[4],mirror_count=k[5],count=n,witness=wins.get(k))for k,n in res.items()]),indent=2)+'\n')
