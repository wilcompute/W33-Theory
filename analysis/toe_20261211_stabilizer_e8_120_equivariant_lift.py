"""Explicit PSp(4,3)-equivariant 120-root-line correspondence attempt.
E8 A2 fiber rotation generators remove common central cube-root phase.
Prior Pass1020/1021 E8 fibration credited."""
import numpy as np,itertools as it,networkx as nx
from collections import deque,Counter
from sympy.combinatorics import Permutation,PermutationGroup
from toe_20261211_stabilizer_e8_action_audit import P,A,L,F,S,lk
R=[tuple(2*(np.eye(8,dtype=int)[i]*a+np.eye(8,dtype=int)[j]*b)) for i,j in it.combinations(range(8),2) for a,b in it.product([-1,1],repeat=2)]
R+=list(s for s in it.product([-1,1],repeat=8) if sum(x==-1 for x in s)%2==0)
R=np.array(R);ix={tuple(v):i for i,v in enumerate(R)}
def refl(r):
 d=R@r;assert not np.any(d%4)
 return np.array([ix[tuple(v)] for v in R-d[:,None]//4*r])
simple=np.array([[1,-1,-1,-1,-1,-1,-1,1],[2,2,0,0,0,0,0,0],[-2,2,0,0,0,0,0,0],[0,-2,2,0,0,0,0,0],[0,0,-2,2,0,0,0,0],[0,0,0,-2,2,0,0,0],[0,0,0,0,-2,2,0,0],[0,0,0,0,0,-2,2,0]])
c=np.arange(240)
for r in simple:c=refl(r)[c]
def power(g,n):
 p=np.arange(len(g))
 for _ in range(n):p=g[p]
 return p
w=power(c,10);neg=power(c,15)
assert np.array_equal(R[neg],-R) and np.array_equal(power(w,3),np.arange(240))
fib=sorted({tuple(sorted([i,w[i],w[w[i]],neg[i],neg[w[i]],neg[w[w[i]]]])) for i in range(240)})
assert len(fib)==40
fidx={i:j for j,f in enumerate(fib) for i in f}
pairs=sorted({tuple(sorted([i,neg[i]])) for i in range(240)});pi={i:j for j,p in enumerate(pairs) for i in p}
# Orthogonality of complex planes: zero for all real cross dots.
E=np.array([[not np.any(R[list(a)]@R[list(b)].T) for b in fib] for a in fib])
iso=nx.algorithms.isomorphism.GraphMatcher(nx.from_numpy_array(A),nx.from_numpy_array(E)).isomorphisms_iter()
mp=next(iso);inv={b:a for a,b in mp.items()}
assert all(A[i,j]==E[mp[i],mp[j]] for i,j in it.product(range(40),repeat=2))
# Complement pair of line pairs defines partition into two pairs.
part=[];partidx={}
for i,(p,a,b) in enumerate(F):
 other=[j for j,l in enumerate(L) if p in l and j not in [a,b]]
 j=F.index((p,*other))
 key=tuple(sorted([i,j]))
 if key not in partidx:partidx[key]=len(part);part.append(key)
pidx={i:j for j,p in enumerate(part) for i in p}
assert len(part)==120
G=[];U=[];V=[]
for f in fib:
 i=f[0];g=refl(R[i])[refl(R[w[i]])]
 if g[i]!=w[i]:g=power(g,2)
 assert g[i]==w[i] and np.array_equal(g[w],w[g])
 g=power(w,2)[g] # determinant-one correction
 G.append(Permutation(g.tolist()))
 pp=[inv[fidx[g[fib[mp[j]][0]]]] for j in range(40)]
 s=[lk[tuple(sorted(pp[j] for j in x))] for x in S]
 U.append(np.array([pidx[s[x[0]]] for x in part]))
 V.append(np.array([pi[g[x[0]]] for x in pairs]))
g=PermutationGroup(G);assert g.order()==51840
assert g.is_transitive() and g.derived_subgroup().order()==51840
print('explicit root group order',g.order(),'perfect, center includes antipodal',g.contains(Permutation(neg.tolist())))
# Simultaneous BFS intertwiner for corresponding generator actions,
# with basepoint fiber already matched. All valid choices reported.
p=F[part[0][0]][0];candidates=[j for j,x in enumerate(pairs) if fidx[x[0]]==mp[p]]
solutions=[]
for t in candidates:
 m={0:t};back={t:0};queue=deque([0]);ok=True
 while queue and ok:
  a=queue.popleft();b=m[a]
  for u,v in zip(U,V):
   i,j=int(u[a]),int(v[b])
   if i in m:
    if m[i]!=j:ok=False;break
   elif j in back:ok=False;break
   else:m[i]=j;back[j]=i;queue.append(i)
 if ok and len(m)==120:solutions.append(m)
print('fiber-preserving equivariant 120-set intertwiners',len(solutions))
assert len(solutions)==3
m=solutions[0]
assert all(fidx[pairs[m[j]][0]]==mp[F[part[j][0]][0]] for j in range(120))
# choose one sign on each line, build exact signed root matrices.
roots=np.array([R[pairs[m[j]][0]] for j in range(120)])
D=roots@roots.T
assert set(D[np.triu_indices(120,1)])=={-4,0,4}
for u,g in zip(U,G):
 signs=np.array([1 if g(pairs[m[j]][0])==pairs[m[int(u[j])]][0] else -1 for j in range(120)])
 assert np.array_equal(D,signs[:,None]*signs[None,:]*D[np.ix_(u,u)])
print('120 complementary stabilizer pairs are E8 root lines equivariantly; 3 global phase choices; signed lift needs nontrivial center')
# Emit compact explicit mapping for independent reproduction.
print('point-to-fiber permutation',[mp[i] for i in range(40)])
print('partition-to-root-pair permutation',[m[i] for i in range(120)])
print('PASS explicit quotient equivalence; original 240 unsigned stabilizers not E8 signed root action')
