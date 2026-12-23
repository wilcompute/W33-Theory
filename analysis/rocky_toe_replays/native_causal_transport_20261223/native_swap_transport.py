"""Exact affine data swap transport on all lifted triangular covers."""
from selector_functions import *
from fractions import Fraction as F
import json
D={1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
periods=json.load(open('causal_orientation_stats.json'))['period_by_SCC']
def round_path(L,v):
 v=v.copy();rem=list(edges);out=[]
 while rem:
  e=next(e for e in nexts(L,v) if e in rem);a,b=e
  rem.remove(e);out.append(e);v[a]=(v[a]+1)%6;v[b]=(v[b]+1)%6
 return out
def transport(L,v):
 dest=list(range(7));d=[[0,0] for _ in range(7)]
 for a,b in round_path(L,v):
  for i,u in enumerate(dest):
   if u in (a,b):
    t=b if u==a else a;dv=D[(t-u)%7];d[i][0]+=dv[0];d[i][1]+=dv[1];dest[i]=t
 cycles=[];seen=set()
 for i in range(7):
  if i in seen:continue
  c=[];j=i
  while j not in seen:
   seen.add(j);c.append(j);j=dest[j]
  w=tuple(sum(d[a][k] for a in c) for k in (0,1))
  assert (w[0]+2*w[1])%7==0
  cycles.append((len(c),w))
 assert tuple(sum(w[i] for _,w in cycles) for i in (0,1))==(0,0)
 return tuple(sorted(cycles))
rows=[]
for mask in (7,11):
 L,G,live=states(mask);nc,labs=connected_components(G[live][:,live],directed=True,connection='strong')
 hist=Counter();comp={}
 for z,c in zip(live,labs):
  c=int(c);cycles=transport(L,p[z]);hist[cycles]+=1
  if c not in comp:comp[c]=cycles
  else:assert comp[c]==cycles # invariant under round conjugation including displacement
 data=[]
 for c,cyc in sorted(comp.items()):
  t=int(periods[str(mask)][str(c)])
  velocities=[{'cycle_length':L0,'winding':w,'velocity_per_event_layer':[str(F(x,L0*t)) for x in w]} for L0,w in cyc]
  nprop=sum(L0 for L0,w in cyc if w!=(0,0))
  data.append({'scc':c,'pointers':int((labs==c).sum()),'T':t,'propagating_carriers':nprop,'cycles':velocities})
 rows.append({'mask':mask,'live':len(live),'pointer_transport_classes':len(hist),'SCCs':data})
print(json.dumps(rows,indent=2))
