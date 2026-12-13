"""Observed-transcript recovery controller, two-gadget fault model and ideal trailing decoder."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_two_fault_transcript.py').read_text(encoding='utf-8').split('\nout=[test')[0])
from collections import deque
def controller(direction):
 fix=[(0,z) for z in gz] if direction=='to_RM' else [(x,0) for x in gx]
 checks=center+fix;lx=(127,0);lz=(0,7)
 def label(e):return syndrome(e,checks)|(comm(e,lx)+2*comm(e,lz))<<14
 good={label(e) for e in all_single}
 # Ideal minimum-weight trailing recovery, explicit Pauli representatives.
 sy={0:(0,0)};todo=deque([0])
 for e in all_single[1:]:
  k=syndrome(e,checks)
  if k not in sy:sy[k]=e;todo.append(k)
 while todo:
  k=todo.popleft()
  for e in all_single[1:]:
   s=k^syndrome(e,checks)
   if s not in sy:sy[s]=xor(sy[k],e);todo.append(s)
 assert len(sy)==16384
 ld={k:label(e)>>14 for k,e in sy.items()}
 assert all(ld[g&16383]==g>>14 for g in good)
 R=3;K=14;bits=R*K;mask0=(1<<bits)-1
 def canonical(t):
  g=(t>>11)&7
  for r in range(R+1):t^=g<<(r*K+11)
  return t
 def signature(pos,key,supp,isz):
  x,z,f=key;xx=mask(j for k,j in enumerate(supp) if x>>k&1);zz=mask(j for k,j in enumerate(supp) if z>>k&1)
  e=(zz,xx) if isz else (xx,zz);s=syndrome(e,checks);t=f<<pos
  for q in range(pos+1,bits):t|=((s>>(q%K))&1)<<q
  t|=s<<bits
  cl=label(e)>>14
  return canonical(t),cl
 def separate(t,c):return t&mask0,(t>>bits)|(c<<14)
 singles=Counter();same=Counter();loc=[]
 for pos in range(bits):
  c=checks[pos%K];supp=[j for j in range(15) if (c[0]|c[1])>>j&1]
  _,ss,pp,_=raws[len(supp)];ev=Counter()
  for key,w in ss.items():ev[signature(pos,key,supp,bool(c[1]))]+=w
  for key,w in pp.items():same[signature(pos,key,supp,bool(c[1]))]+=w
  singles.update(ev);loc.append(ev)
 one=defaultdict(set);one[0].add(0)
 for t,c in singles:
  h,e=separate(t,c);one[h].add(e)
 two=Counter(same)
 for a,b in combinations(loc,2):
  for (t,c),w in a.items():
   for (s,d),v in b.items():two[t^s,c^d]+=w*v
 tab=defaultdict(Counter)
 for (t,c),w in two.items():
  h,e=separate(t,c);tab[h][e]+=w
 def success(r,e):
  x=r^e;return ld[x&16383]==x>>14
 choices={};failure=0;single_exact=single_contained=0;max_candidates=0
 for h in sorted(set(tab)|set(one)):
  a=one.get(h,set());b=tab.get(h,Counter())
  if h==0:cs=[0]
  elif a:
   z=min(a);cs=[z^g for g in good if all((z^g^e) in good for e in a)]
  else:cs=list(b) # restricted choice among two-event explanations
  assert cs and all((r^e) in good for r in cs for e in a)
  max_candidates=max(max_candidates,len(cs))
  r=min(cs,key=lambda r:(-sum(w for e,w in b.items() if success(r,e)),sum(r!=e for e in a),r))
  choices[h]=r;failure+=sum(w for e,w in b.items() if not success(r,e))
  single_exact+=sum(r==e for e in a);single_contained+=len(a)
 # Each correction coset is physically realizable by a Pauli representative.
 for r in set(choices.values()):
  e=sy[r&16383];v=(label(e)^r)>>14
  if v&1:e=xor(e,lz)
  if v&2:e=xor(e,lx)
  assert label(e)==r
 # Actual controller input contains only 42 measurement bits, no final oracle.
 # Canonical gauge baseline can be restored using conjugate gauge corrections.
 return dict(direction=direction,lookup_entries=len(choices),observed_single_transcripts=len(one),single_distinct_residual_signatures=single_contained,
  single_exact_after_controller=single_exact,single_contained_after_controller=single_contained,max_candidate_corrections=max_candidates,
  two_fault_failure_weight_over_225=failure,two_fault_coefficient_with_ideal_trailing_recovery=str(Fraction(failure,225)),
  ideal_final_syndrome_lower_bound=str(Fraction(815896 if direction=='to_RM' else 454424,225)),
  lookup_table=[[h,r] for h,r in sorted(choices.items()) if h in one],
  scope='finite observed-only lookup controller with ideal classical memory, 3 fixed rounds accepted branch; two-fault evaluation uses ideal trailing recovery, no faults in lookup, resets outside gadgets, idle, retries or final correction; trained on modeled fault patterns, not hardware')
out=[controller(d) for d in ('to_RM','to_Steane')]
(data:=Path(__file__).resolve().parents[1]/'data'/'toe_20261212_observed_fault_controller.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
for r in out:print({k:v for k,v in r.items() if k!='lookup_table'},flush=True)
