"""Two-fault ambiguity certificate for fixed three-round accepted gauge-switch circuits."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_repeated_gauge_fix_faults.py').read_text(encoding='utf-8').split('print(json.dumps')[0])
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import json
def raw(n):
 cats=list(range(n));ver=list(range(n,2*n-1));data=list(range(2*n-1,3*n-1))
 gates=[('reset',(i,)) for i in cats+ver]+[('H',(0,))]
 gates += [('CX',(0,i)) for i in cats[1:]]
 gates += [('CX',(i,ver[i])) for i in range(n-1)]+[('CX',(i+1,ver[i])) for i in range(n-1)]
 gates += [('readZ',(i,)) for i in ver]+[('CX',(i,j)) for i,j in zip(cats,data)]+[('readX',(i,)) for i in cats]
 locs=[]
 for loc,(op,qs) in enumerate(gates):
  rec=Counter()
  for a in product(range(4),repeat=len(qs)):
   if not any(a):continue
   x=mask(i for i,p in zip(qs,a) if p&1);z=mask(i for i,p in zip(qs,a) if p&2);bad=flip=0
   for g,q in gates[loc if op.startswith('read') else loc+1:]:
    i=q[0]
    if g=='H':
     if ((x^z)>>i)&1:x^=1<<i;z^=1<<i
    elif g=='CX':
     j=q[1]
     if (x>>i)&1:x^=1<<j
     if (z>>j)&1:z^=1<<i
    elif g=='readZ':bad|=((x>>i)&1)<<(i-n)
    elif g=='readX':flip^=(z>>i)&1
   rec[x>>(2*n-1),z>>(2*n-1),flip,bad]+=15//(4**len(qs)-1)
  locs.append(rec)
 singles=Counter();pairs=Counter();rescued=0
 for rec in locs:
  for (x,z,f,b),w in rec.items():
   if b==0:singles[x,z,f]+=w
 for a,b in combinations(locs,2):
  for (x,z,f,v),w in a.items():
   for (xx,zz,ff,vv),ww in b.items():
    if v!=vv:continue
    pairs[x^xx,z^zz,f^ff]+=w*ww
    if v:rescued+=w*ww
 return len(gates),singles,pairs,rescued
raws={n:raw(n) for n in cache}
def test(direction):
 fix=[(0,z) for z in gz] if direction=='to_RM' else [(x,0) for x in gx]
 checks=center+fix;logicalX=(127,0);logicalZ=(0,7)
 assert all(not comm(l,g) for l in [logicalX,logicalZ] for g in checks)
 R=3;K=14;bits=R*K;locations=[]
 def canonical(t):
  g=(t>>11)&7
  for r in range(R+1):t^=g<<(r*K+11)
  return t
 def signature(pos,key,supp,isz):
  x,z,f=key
  xx=mask(j for k,j in enumerate(supp) if x>>k&1);zz=mask(j for k,j in enumerate(supp) if z>>k&1)
  e=(zz,xx) if isz else (xx,zz)
  s=syndrome(e,checks);t=f<<pos
  for q in range(pos+1,bits):t|=((s>>(q%K))&1)<<q
  t|=s<<bits
  cl=comm(e,logicalX)+2*comm(e,logicalZ)
  return canonical(t),cl
 allsingle=Counter();same=Counter();gates=0;rescue=0
 for pos in range(bits):
  c=checks[pos%K];supp=[j for j in range(15) if (c[0]|c[1])>>j&1];n=len(supp)
  count,ss,pp,r=raws[n];gates+=count;rescue+=r
  events=Counter()
  for key,w in ss.items():events[signature(pos,key,supp,bool(c[1]))]+=w
  for key,w in pp.items():same[signature(pos,key,supp,bool(c[1]))]+=w
  allsingle.update(events);locations.append(events)
 # Full observed transcript plus an ideal final syndrome, giving a lower bound
 # on ambiguities even for an ideal end-of-rectangle decoder.
 clean={0:0}
 for (t,c),w in allsingle.items():
  if t in clean:assert clean[t]==c
  else:clean[t]=c
 two=Counter(same)
 for a,b in combinations(locations,2):
  for (t,c),w in a.items():
   for (s,d),v in b.items():two[t^s,c^d]+=w*v
 tab=defaultdict(lambda:[0]*4)
 for (t,c),w in two.items():tab[t][c]+=w
 failure=forced=ambiguous=0
 for t,cs in tab.items():
  if t in clean:
   f=sum(cs)-cs[clean[t]];forced+=f
  else:f=sum(cs)-max(cs)
  failure+=f
  if sum(x>0 for x in cs)>1:ambiguous+=1
 # Actual observed-only ambiguity (without ideal syndrome) of logical coset label.
 # This label is not itself a full circuit decoder; report syndrome-aided bound.
 return dict(direction=direction,rounds=R,gate_locations=gates,accepted_single_weight_over_15=sum(allsingle.values()),
  distinct_single_signatures=len(allsingle),accepted_two_weight_over_225=sum(two.values()),
  accepted_same_gadget_weight_over_225=sum(same.values()),rescued_rejected_single_pair_weight_over_225=rescue,
  transcript_count=len(tab),ambiguous_two_transcripts=ambiguous,forced_by_single_priority_weight_over_225=forced,
  minimum_failure_coefficient=str(Fraction(failure,225)),minimum_failure_weight_over_225=failure,
  scope='three fixed rounds, no rejected gadgets or retries; equal per-location depolarizing probability, exact leading p^2 ambiguity lower bound with perfect final syndrome; no idle, extra basis gates, prep, correction or adaptive-stop faults')
out=[test(d) for d in ('to_RM','to_Steane')]
print(json.dumps(out,indent=2))
