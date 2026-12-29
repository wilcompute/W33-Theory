"""A countermodel to the no-go when an explicit propagating context is added."""
import itertools as it,json,pathlib, numpy as np
P=pathlib.Path(__file__).parent
v=list(it.product(range(3),repeat=2)); lines=[{(k*a%3,k*b%3)for k in range(3)} for a,b in [(1,0),(0,1),(1,1),(1,2)]]
# local labels (clock l, carrier character a,b), spectator qutrit suppressed.
S=list(it.product(range(4),range(9)))
loc=np.array([int(v[i] not in lines[l]) for l,i in S])
# diagonal nearest-neighbor clock mismatch plus on-site code penalty
T=np.array([[int(loc[i]==0 and loc[j]==0 and S[i][0]==S[j][0]) for j in range(36)]for i in range(36)],dtype=object)
counts=[]
for n in range(1,9):
 c=int(np.trace(np.linalg.matrix_power(T,n)));assert c==4*3**n;counts.append(c)
# Explicit context transport conjugator W_l, chosen permutation on nine gauge labels.
maps=[]
for l in range(4):
 a=sorted(lines[0]);b=sorted(lines[l]);f=dict(zip(a,b));f.update(zip(sorted(set(v)-lines[0]),sorted(set(v)-lines[l])))
 assert sorted(f.values())==sorted(v);maps.append(f)
# Local shift of context l->l+1 accompanied by matching map W_{l+1} W_l^-1.
for l,q in S:
 p=maps[l];n=maps[(l+1)%4];inv={y:x for x,y in p.items()}
 q2=v.index(n[inv[v[q]]])
 assert loc[S.index((l,q))]==loc[S.index(((l+1)%4,q2))]
out={'counts_gauge_context_ring':counts,'full_ground_dimension_formula':'4*9**N','minimum_positive_integer_gap':1,'local_character_transport_checks':len(S)}
(P/'selector.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
