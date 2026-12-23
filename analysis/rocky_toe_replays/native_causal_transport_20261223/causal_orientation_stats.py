"""Exact causal polytope symmetry envelope and fastest dependency-layer schedules."""
from selector_functions import *
from fractions import Fraction as F
from math import sqrt
from collections import Counter
import json
from functools import lru_cache
inputs=json.load(open('causal_exchange_cones.json'))
def cross(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def hull(pts):
 p=sorted(set(pts));lo=[];hi=[]
 for v in p:
  while len(lo)>1 and cross(lo[-2],lo[-1],v)<=0:lo.pop()
  lo.append(v)
 for v in p[::-1]:
  while len(hi)>1 and cross(hi[-2],hi[-1],v)<=0:hi.pop()
  hi.append(v)
 return lo[:-1]+hi[:-1]
def norm(v):return v[0]**2+v[1]**2-v[0]*v[1]
def radii(P):
 maxr=max(map(norm,P));ds=[]
 for a,b in zip(P,P[1:]+P[:1]):
  determinant=a[0]*b[1]-a[1]*b[0];d=(b[0]-a[0],b[1]-a[1])
  ds.append(F(3,4)*determinant**2/norm(d))
 mn=min(ds)
 return {'inradius_squared':str(mn),'circumradius_squared':str(maxr),'max_min_radius_ratio':sqrt(float(maxr/mn))}
allpts=[];classes=[]
for r in inputs[1:]:
 P=[tuple(map(F,v)) for v in r['causal_step_velocity_hull']]
 rot=P[:];orb=[]
 for j in range(6):
  orb+=rot;rot=[(a-b,a) for a,b in rot]
 H=hull(orb);allpts+=orb
 classes.append({'mask':r['mask'],'representative_radii':radii(P),'rotated_envelope_vertices':len(H),'rotated_envelope_radii':radii(H),'rotated_envelope':[[str(x),str(y)] for x,y in H]})
tot=hull(allpts)
# exact periodic max-plus feasibility certificates for one witness per throughput.
def period_schedule(r):
 mask=r['mask'];L=[[(i+a)%7 for a in (base if not(mask>>i&1) else (base[0],)+base[:0:-1])] for i in range(7)]
 rows=[]
 for Ts,w in r['period_witnesses'].items():
  T=int(F(Ts));s=w['rank'];ar=[]
  for v,ports in enumerate(L):
   for a,b in zip(ports,ports[1:]+ports[:1]):
    e,f=eid(v,a),eid(v,b);d=int(s[f]<s[e]);ar.append((e,f,d))
  # Longest difference constraints phi_f>=phi_e+1-T*d.
  phi=[0]*21
  for i in range(21):
   for e,f,d in ar:phi[f]=max(phi[f],phi[e]+1-T*d)
  assert all(phi[f]>=phi[e]+1-T*d for e,f,d in ar)
  c=w['critical_cycle_edge_indices'];assert len(c)==T*w['round_winding']
  # exact layer timetable, periodic modulo T, count concurrency.
  layers=Counter(phi[e]%T for e in range(21));assert max(layers.values())<=3
  rows.append({'T':T,'event_offsets':phi,'max_parallel_events':max(layers.values()),'layer_sizes':dict(layers),'checks':len(ar),'mean_events_per_layer':21/T})
 return rows
# Exact fixed-residue count weights from prior packet's ground count, assign period per SCC 
# with cycle constraints via max-plus binary search over integer 15..18; T must be SCC invariant.
ground=json.load(open('prior_ground_count.json'))
period_weight=Counter();period_class={}
for m,mult in [(7,42),(11,28)]:
 L,G,live=states(m);nc,labs=connected_components(G[live][:,live],directed=True,connection='strong');seen={}
 ar0=[(eid(v,a),eid(v,b)) for v,ports in enumerate(L) for a,b in zip(ports,ports[1:]+ports[:1])]
 def Tfor(s):
  for T in range(6,22):
   ar=[(a,b,1-T*int(s[b]<s[a])) for a,b in ar0]
   phi=[0]*21
   for k in range(21):
    for a,b,d in ar:phi[b]=max(phi[b],phi[a]+d)
   if all(phi[b]>=phi[a]+d for a,b,d in ar):return T
  raise ValueError('period')
 for z,c in zip(live,labs):
  t=Tfor(rank(L,p[z]))
  if int(c) in seen:assert seen[int(c)]==t
  else:seen[int(c)]=t
 row=next(x for x in ground['rows'] if x['mask']==m)
 for c,param in enumerate(row['SCC']):
  period_weight[seen[c]]+=mult*param['certificate_states']
 period_class[str(m)]=seen
total=sum(period_weight.values());assert total==ground['total_ground_basis_states']
print(json.dumps({'classes':classes,'all_active_rotated_envelope_vertices':len(tot),'all_active_envelope_radii':radii(tot),'envelope':[[str(x),str(y)] for x,y in tot],'periodic_schedules':[{'mask':r['mask'],'schedules':period_schedule(r)} for r in inputs[1:]],'exact_vacuum_period_weights':dict(period_weight),'vacuum_period_probabilities':{t:n/total for t,n in period_weight.items()},'mean_throughput_edges_per_layer':sum(21/t*n/total for t,n in period_weight.items()),'period_by_SCC':period_class},indent=2))
