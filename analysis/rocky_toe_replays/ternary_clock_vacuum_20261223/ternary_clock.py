"""Exact factorization of native modular rank into static residue plus ternary dynamic clock."""
from selector_functions import *
from itertools import combinations
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
Q=21;M=63
def carries(L,v,s):
 order=star_orders(L,v)
 return [{e:int(s[e]<s[star[0]]) for e in star} for star in order]
def solve_c(L,v,s):
 # each of the seven cyclic stars must be sorted modulo Q from its initial residue
 for order in star_orders(L,v):
  d=[(int(s[e])-int(s[order[0]]))%Q for e in order]
  if not all(a<b for a,b in zip(d,d[1:])):return None
 C=carries(L,v,s);c=[0]*7
 for i in range(1,7):
  e=eid(0,i);c[i]=(C[0][e]-C[i][e])%3
 a=[]
 for e,(i,j) in enumerate(edges):
  aa=(c[i]+C[i][e])%3
  if aa!=(c[j]+C[j][e])%3:return None
  a.append(aa)
 return np.array(a),np.array(c)
def clock_height(s,a):
 # Avoid arbitrarily choosing continuous energy branch: lift local rank differences
 # along the line graph. A simultaneous +3 change to all m changes sum by63.
 r=s+Q*a;ad=[[] for _ in edges]
 for v in range(7):
  es=[eid(v,u) for u in range(7) if u!=v]
  for i,j in combinations(es,2):
   d=int((r[j]-r[i]+Q)%M-Q)
   assert abs(d)<Q;ad[i].append((j,d));ad[j].append((i,-d))
 h={0:int(r[0])};q=[0]
 for i in q:
  for j,d in ad[i]:
   z=h[i]+d
   if j in h:assert h[j]==z
   else:h[j]=z;q.append(j)
 ms=[(h[i]-int(s[i]))//Q for i in range(21)]
 assert all((h[i]-int(r[i]))%M==0 and (h[i]-s[i])%Q==0 for i in range(21))
 return sum(ms)%63
def enc(v):return int(np.asarray(v)@P)
def run(mask):
 L,G,live=states(mask);g=G[live][:,live];ncomp,labs=connected_components(g,directed=True,connection='strong')
 counts=Counter(labs.tolist());checks=0;height_checks=0;examples=[];phasechecks=0
 for z,label in zip(live,labs):
  v0=p[z].copy();s=np.array(rank(L,v0));targets=live[labs==label]
  solutions={}
  for t in targets:
   vv=p[t];ans=solve_c(L,vv,s);assert ans is not None
   a,c=ans;solutions[int(t)]=(a,c)
   for offset in range(3):
    aa=(a+offset)%3;cc=(c+offset)%3
    check(L,vv,s+Q*aa,Q,M)
    for i,j in nexts(L,vv):
     e=eid(i,j);v2=vv.copy();a2=aa.copy();c2=cc.copy();a2[e]=(a2[e]+1)%3
     for u in [i,j]:
      v2[u]=(v2[u]+1)%6;next_edge=eid(u,L[u][v2[u]])
      c2[u]=(c2[u]+int(s[next_edge]<s[e]))%3
     ref,cref=solve_c(L,v2,s);off=int(c2[0]);assert np.array_equal(a2,(ref+off)%3) and np.array_equal(c2,(cref+off)%3)
     phasechecks+=1
     # Independent height check on representative s for each SCC, avoids needless repeated expensive lifts.
     if not any(r['component']==int(label) for r in examples):
      assert (clock_height(s,a2)-clock_height(s,aa))%63==1;height_checks+=1
   checks+=1
  # show all allowed states in this base component and all 3 offsets connected.
  if not any(r['component']==int(label) for r in examples):
   keys=[(int(t),o) for t in targets for o in range(3)];ix={v:i for i,v in enumerate(keys)};links=[]
   for t,o in keys:
    vv=p[t];a,c=solutions[t]
    for i,j in nexts(L,vv):
     e=eid(i,j);v2=vv.copy();c2=c.copy()
     for u in (i,j):v2[u]=(v2[u]+1)%6;c2[u]=(c2[u]+int(s[eid(u,L[u][v2[u]])]<s[e]))%3
     links.append((ix[t,o],ix[enc(v2),(o+int(c2[0]))%3]))
   rr,cc=zip(*links);B=coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(len(keys),len(keys))).tocsr()
   nc,_=connected_components(B,directed=True,connection='strong');assert nc==1
   A=B+B.T;D=np.asarray(A.sum(axis=1)).ravel();Lap=np.diag(D)-A.toarray();ev=np.linalg.eigvalsh(Lap);assert ev[1]>0
   # all 63 signed tick residues occur in the threefold component.
   hist=Counter(clock_height(s,(solutions[t][0]+o)%3) for t,o in keys);assert len(hist)==63
   examples.append({'component':int(label),'pointer_states':len(targets),'ternary_states':len(keys),'edges_directed':len(links),'Laplacian_gap':float(ev[1]),'all_63_count_residues':True,'count_multiplicity_histogram':dict(Counter(hist.values()))})
 return {'mask':mask,'live':len(live),'fixed_residue_assignments_checked':len(live),'pointer_carry_solutions':checks,'local_ternary_transition_checks':phasechecks,'distributed_count_increment_checks':height_checks,'examples':examples}
print(json.dumps([run(7),run(11)],indent=2))
