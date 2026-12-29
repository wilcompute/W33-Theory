"""Mixed cubic carrier Clifford completion from one primitive cosine."""
import itertools as it, pathlib,json,collections,math
P=pathlib.Path(__file__).parent
def rep(a,b,c,d):
 return [[a**3,a*a*b,a*b*b,b**3],[3*a*a*c,a*a*d+2*a*b*c,2*a*b*d+b*b*c,3*b*b*d],[3*a*c*c,2*a*c*d+b*c*c,a*d*d+2*b*c*d,3*b*d*d],[c**3,c*c*d,c*d*d,d**3]]
def mat(g):
 r=rep(*g)
 return tuple(tuple((r[i][j]*(3 if j==2 else 1)//(3 if i==2 else 1))%3 for j in range(4)) for i in range(4))
G=[g for g in it.product(range(9),repeat=4) if (g[0]*g[3]-g[1]*g[2])%9==1 and g[2]%3==0] # lower c divisible? check actual line criterion
# exact criterion r[2][1] divisible by3 for vector 3e1, r[2][1]=2acd+bc^2; mod3
G=[g for g in it.product(range(9),repeat=4) if (g[0]*g[3]-g[1]*g[2])%9==1 and rep(*g)[2][1]%3==0]
assert len(G)==162
H=set(mat(g) for g in G);assert len(H)==18
I=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
def mm(a,b):return tuple(tuple(sum(x*y for x,y in zip(r,c))%3 for c in zip(*b)) for r in a)
def pair(a,b):return (-a[0]*b[3]+a[3]*b[0]+a[1]*b[2]-a[2]*b[1])%3
def trans(v):
 # b -> b + (v,b)v
 return tuple(tuple((int(i==j)+v[i]*pair(v,tuple(int(k==j) for k in range(4))))%3 for j in range(4)) for i in range(4))
def close(gens):
 se={I};q=collections.deque([I]);dist={I:0}
 while q:
  a=q.popleft()
  for g in gens:
   b=mm(a,g)
   if b not in se:se.add(b);q.append(b);dist[b]=dist[a]+1
 return se,max(dist.values())
# find minimal generating set for H greedily, then one directional transvection
gens=[]
for g in sorted(H):
 if g not in close(gens)[0]:gens.append(g)
assert len(close(gens)[0])==18
v=(0,1,0,0) # logical X9, transvection moves distinguished logical Z9^3 (e2)
T=trans(v)
K,diam=close(gens+[T])
print("single primitive transvection with cubic return",len(K),diam)
# add a logical low qutrit primitive if necessary
T2=trans((0,0,0,1))
K2,diam2=close(gens+[T,T2])
print("two primitive transvections",len(K2),diam2)
# single addition search (40 directions) if first fails; since cubic subgroup orbit
# classify all projective transvection directions through its conjugacy orbit.
def canon(v):
 v=tuple(x%3 for x in v)
 f=next(x for x in v if x);return tuple(x*f%3 for x in v)
def act(a,v):return tuple(sum(x*y for x,y in zip(r,v))%3 for r in a)
pts=set(canon(v) for v in it.product(range(3),repeat=4) if any(v))
orbits=[]
while pts:
 v=min(pts);o={canon(act(a,v)) for a in H};pts-=o
 orbits.append((len(o),v))
# If X primitive fails, test only representative orbits, avoid full 11 times
result={'cubic_generators':gens,'single_X_transvection_group':len(K),'single_X_diameter':diam,'plus_low_transvection_group':len(K2),'plus_low_diameter':diam2,'orbit_representatives':orbits}
(P/'control.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
# A single summed commuting Hamiltonian, not independently timed controls:
assert mm(T,T2)==mm(T2,T)
joint=mm(T,T2)
K3,diam3=close(gens+[joint])
print("one simultaneous paired cosine",len(K3),diam3)
# Individually a Pauli transvection must fix a point of the fixed isotropic plane.
fixed=[v for v in (canon(x) for x in it.product(range(3),repeat=4) if any(x)) if all(canon(act(A,v))==v for A in H)]
fixed=set(fixed);assert len(fixed)==4
for n,v in orbits:
 assert any(pair(v,u)==0 for u in fixed)
# Every orbit representative has a fixed point under H and added transvection,
# so order at most 1296 without computing every closure.
result.update(joint_pair_group=len(K3),joint_pair_diameter=diam3,fixed_points=sorted(fixed),single_pauli_obstruction=True)
(P/'control.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
