"""Existence certificate for strict modular-rank satisfying local star orientation flips."""
from selector_functions import *
def orders(mask):
 return [[(i+a)%7 for a in (base if not(mask>>i&1) else (base[0],)+base[:0:-1])] for i in range(7)]
def joint_rank(L,v,L2,v2,vertex):
 # same variables on all 15 edges not incident to flipped vertex; duplicate six star ranks.
 star=[k for k,e in enumerate(edges) if vertex in e]
 new={e:21+star.index(e) if e in star else e for e in range(21)}
 pred=[set() for _ in range(27)];succ=[set() for _ in range(27)]
 for O,transform in [(star_orders(L,v),{i:i for i in range(21)}),(star_orders(L2,v2),new)]:
  for star_order in O:
   for a,b in zip(star_order,star_order[1:]):
    a,b=transform[a],transform[b];pred[b].add(a);succ[a].add(b)
 todo=[a for a in range(27) if not pred[a]]
 r=[0]*27
 for a in todo:
  for b in succ[a]:
   r[b]=max(r[b],r[a]+1);pred[b].remove(a)
   if not pred[b]:todo.append(b)
 if len(todo)<27:return None
 return r[:21],[r[new[i]] for i in range(21)],max(r)+1
F={frozenset((i,(i+a)%7,(i+3)%7)) for i in range(7) for a in (1,2)}
def typ(m):
 S=frozenset(i for i in range(7) if m>>i&1)
 if len(S)>3:S=frozenset(range(7))-S
 return 'face' if S in F else 'missing' if len(S)==3 else 'dead'
rows=[]
for mask in [7,11]:
 L,G,live=states(mask);counts=Counter();depths=Counter();witness={};ptr_with=set()
 for z in live:
  v=p[z].copy()
  for j in range(7):
   m2=mask^(1<<j)
   if typ(m2)=='dead':continue
   L2=orders(m2)
   for a in range(6):
    v2=v.copy();v2[j]=a
    if rank(L2,v2) is None:continue
    counts['pointer_feasible']+=1
    r=joint_rank(L,v,L2,v2,j)
    if not r:continue
    counts['star_rank_feasible']+=1;counts[typ(m2)]+=1;counts['flip_at_'+str(j)]+=1;depths[r[2]]+=1;ptr_with.add(int(z))
    Q=21;M=63;check(L,v,r[0],Q,M);check(L2,v2,r[1],Q,M)
    assert all(r[0][k]==r[1][k] for k,e in enumerate(edges) if j not in e)
    if typ(m2) not in witness:witness[typ(m2)]={'initial_mask':mask,'final_mask':m2,'vertex':j,'initial_pointer':v.tolist(),'final_pointer':v2.tolist(),'initial_ranks':r[0],'final_ranks':r[1],'joint_depth':r[2]}
 rows.append({'mask':mask,'class':typ(mask),'live_states':len(live),'live_states_with_at_least_one_feasible_flip':len(ptr_with),'counts':dict(counts),'joint_depth_histogram':dict(depths),'witnesses':witness})
print(json.dumps(rows,indent=2))
