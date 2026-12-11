"""Complete up-to-two Pauli fault enumeration for verified weight9
logical measurement, with an ideal distance6 CSS decoder.
Includes memory faults at every circuit boundary; not a full noisy EC exRec."""
import itertools as it
from collections import Counter,defaultdict
import numpy as np
from toe_20261211_w33_f4_native_subsystem import A
n=40;mask=(1<<n)-1
base=A.copy()
masks=[];dec={};px=pz=0
def syn(e):
 s=0
 while e:
  l=e&-e;s^=masks[l.bit_length()-1];e^=l
 return s
# Configure one or two code blocks and the actual measured Pauli.
from toe_20261211_w33_f4_native_subsystem import words
def setup(x1,z1):
 global n,mask,masks,dec,px,pz,x,z,data
 x,z=np.array(x1),np.array(z1);n=len(x);mask=(1<<n)-1
 blocks=n//40;AA=np.kron(np.eye(blocks,dtype=int),base)
 masks=[sum(int(AA[i,j])<<i for i in range(n)) for j in range(n)]
 dec={}
 for k in range(3):
  for q in it.combinations(range(n),k):
   e=sum(1<<j for j in q);s=syn(e);assert s not in dec;dec[s]=e
 assert len(dec)==1+n+n*(n-1)//2
 data=[i for i in range(n) if x[i] or z[i]]
 px=sum(int(x[i])<<i for i in data);pz=sum(int(z[i])<<i for i in data)
 assert syn(px)==syn(pz)==0
 print('decoder entries',len(dec),'measured Pauli weight',len(data),flush=True)
def circuit(rounds):
 w=len(data);cat=list(range(n,n+w));ver=list(range(n+w,n+w+(w-1)*rounds));N=n+w+(w-1)*rounds
 gates=[('H',cat[0])]
 gates += [('CX',cat[0],j) for j in cat[1:]]
 for r in range(rounds):
  for i,v in enumerate(ver[r*(w-1):(r+1)*(w-1)]):gates += [('CX',cat[i],v),('CX',cat[i+1],v)]
 for j,c in zip(data,cat):gates.append(('CP',c,j,int(x[j]),int(z[j])))
 def step(e,g):
  a,b=e
  if g[0]=='H':
   j=g[1];v=((a^b)>>j)&1;a^=v<<j;b^=v<<j
  elif g[0]=='CX':
   c,t=g[1:];a^=((a>>c)&1)<<t;b^=((b>>t)&1)<<c
  else:
   c,t,p,q=g[1:];b^=((((a>>t)&1)*q)^(((b>>t)&1)*p))<<c
   a^=(((a>>c)&1)*p)<<t;b^=(((a>>c)&1)*q)<<t
  return a,b
 catmask=sum(1<<i for i in cat);vermask=sum(1<<i for i in ver)
 # Each fault represented by final verifier parity, data Pauli,
 # measured parity flip. Linear propagation combines by XOR.
 groups=defaultdict(lambda:defaultdict(Counter));loc=0
 def add(pos,qs,pset):
  nonlocal loc
  for ps in pset:
   a=sum((p&1)<<j for j,p in zip(qs,ps));b=sum((p>>1)<<j for j,p in zip(qs,ps))
   for g in gates[pos:]:a,b=step((a,b),g)
   key=(a&mask,b&mask,(b&catmask).bit_count()%2)
   groups[a&vermask][key][loc]+=1
  loc+=1
 for j in cat+ver:add(0,[j],[(p,) for p in (1,2,3)])
 for i,g in enumerate(gates):
  qs=g[1:2] if g[0]=='H' else g[1:3];add(i+1,qs,[ps for ps in it.product(range(4),repeat=len(qs)) if any(ps)])
 for j in cat+ver:add(len(gates),[j],[(p,) for p in (1,2,3)])
 # Include both data AND ancilla storage faults at every boundary.
 for i in range(len(gates)+1):
  for j in range(N):add(i,[j],[(p,) for p in (1,2,3)])
 all_loc=Counter()
 for gg in groups.values():
  for c in gg.values():all_loc.update(c)
 total=sum(all_loc.values());pairs=total*(total-1)//2-sum(v*(v-1)//2 for v in all_loc.values())
 def check(a,b):
  w=min((a|b).bit_count(),((a^px)|(b^pz)).bit_count())
  if w<=2:
   ra=dec[syn(a)];rb=dec[syn(b)]
   assert (a^ra,b^rb) in [(0,0),(px,pz)]
  return w
 worst=0;bad=0;single=Counter();accepted=Counter();witness=None
 for (a,b,f),c in groups.get(0,{}).items():
  w=check(a,b);assert w<=1
  single[f]+=sum(c.values())
 for s,gg in groups.items():
  gg=list(gg.items())
  for i,((a,b,f),c) in enumerate(gg):
   m=sum(c.values())
   for j in range(i,len(gg)):
    (u,v,g),e=gg[j];l=sum(e.values())
    if i==j:k=m*(m-1)//2-sum(v*(v-1)//2 for v in c.values())
    else:k=m*l-sum(v*e.get(z,0) for z,v in c.items())
    if not k:continue
    w=check(a^u,b^v);worst=max(worst,w);accepted[f^g]+=k
    if w>2:
     bad+=k
     if witness is None:witness=(s,a,b,u,v,w)
 print('rounds',rounds,'qubits',N,'gates',len(gates),'faults',total,'locations',loc,'two-fault pairs',pairs,'accepted',dict(accepted),'rejected',pairs-sum(accepted.values()),'bad',bad,'worst',worst,'witness',witness,flush=True)
 return bad,worst
setup(*words[0]);bad,w=circuit(1);assert bad==0 and w==2
bad,w=circuit(2);assert bad==0 and w==2
setup(base[0],np.zeros(40,int));bad,w=circuit(1);assert bad==0 and w==2
setup(np.tile(words[0][0],2),np.tile(words[0][1],2));bad,w=circuit(1);assert bad==0 and w==2
print('PASS two-fault propagation and ideal CSS decoder for logical weight9, stabilizer weight12 and two-block weight18 measurements')
# Five accepted rounds with ideal EC between rounds: at most two total
# faults can corrupt at most two reported outcomes, so majority correct.
# No claim about noisy EC, state prep, optical loss or threshold.
