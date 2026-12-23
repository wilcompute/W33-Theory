"""Physical finite-cover affine carrier permutation, direct replay at k=2..12."""
from selector_functions import *
import json,math
D={1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
def path(L,v):
 v=v.copy();rem=list(edges);out=[]
 while rem:
  e=next(e for e in nexts(L,v) if e in rem);rem.remove(e);out.append(e)
  for i in e:v[i]=(v[i]+1)%6
 return out
def run(mask):
 L,G,live=states(mask);s=int(live[0]);order=path(L,p[s]);dest=list(range(7));disp=[[0,0] for i in range(7)]
 for a,b in order:
  for i,v in enumerate(dest):
   if v in (a,b):
    w=b if v==a else a;dv=D[(w-v)%7];disp[i][0]+=dv[0];disp[i][1]+=dv[1];dest[i]=w
 def reduce(x,y,k):
  q=y//k;return ((x+2*k*q)%(7*k),y-q*k)
 rows=[]
 for k in [2,3,4,8,12]:
  coords=[(x,y) for y in range(k) for x in range(7*k)];idx={z:i for i,z in enumerate(coords)};V=len(coords)
  typ=[(x+2*y)%7 for x,y in coords];token=np.arange(V)
  for a,b in order:
   da,db=D[(b-a)%7]
   touched=set()
   for i,(x,y) in enumerate(coords):
    if typ[i]!=a:continue
    j=idx[reduce(x+da,y+db,k)];assert typ[j]==b and i not in touched and j not in touched
    token[i],token[j]=token[j],token[i];touched|={i,j}
   assert len(touched)==2*k*k
  perm=np.empty(V,int);perm[token]=np.arange(V)
  for i,(x,y) in enumerate(coords):
   d=disp[typ[i]];assert perm[i]==idx[reduce(x+d[0],y+d[1],k)]
  # verify repeat through six rounds using both finite permutation and accumulated affine displacement.
  pos=np.arange(V);c=typ[:];dis=np.zeros((V,2),int)
  for _ in range(6):
   pos=perm[pos]
   for i in range(V):dis[i]+=disp[c[i]];c[i]=dest[c[i]]
  for i,(x,y) in enumerate(coords):assert pos[i]==idx[reduce(x+dis[i,0],y+dis[i,1],k)]
  rows.append({'k':k,'vertices':V,'one_round_site_checks':V,'six_round_site_checks':V,'six_round_nonzero_infinite_lift_displacements':int(np.count_nonzero(np.any(dis!=0,axis=1)))})
 return {'mask':mask,'rows':rows}
print(json.dumps([run(7),run(11)],indent=2))
