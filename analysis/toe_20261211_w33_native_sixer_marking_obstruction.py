"""Native Payne geometry sixers, equivariant marking and selection no-go.
All 72 sixers are one native Clifford-648 orbit. Fermat 648 is a
different group. A chosen marking identifies the abelian stabilizer
but not its central extension with a native linear representation."""
import itertools as it,numpy as np,networkx as nx
from collections import Counter,defaultdict
from sympy.combinatorics import Permutation,PermutationGroup
P=list(it.product(range(3),repeat=3));idx={x:i for i,x in enumerate(P)}
# W(3,3): x=(1,b,c,t), symplectic partner p=e3. Payne graph:
# original perpendicular adjacency or same central fiber.
def pair(x,y):
 b,c,t=x;B,C,T=y;return (T-t+b*C-c*B)%3
G=nx.Graph();G.add_nodes_from(range(27))
G.add_edges_from((i,j) for i,j in it.combinations(range(27),2) if pair(P[i],P[j])==0 or P[i][:2]==P[j][:2])
assert set(dict(G.degree()).values())=={10}
Six=[frozenset(c) for c in nx.enumerate_all_cliques(nx.complement(G)) if len(c)==6]
assert len(Six)==72
N=[tuple(idx[((b+u)%3,(c+v)%3,(t+w+v*b-u*c)%3)] for b,c,t in P) for u,v,w in P]
S=[tuple(idx[((a*x+b*y)%3,(c*x+d*y)%3,t)] for x,y,t in P) for a,b,c,d in it.product(range(3),repeat=4) if (a*d-b*c)%3==1]
C=[tuple(n[s[i]] for i in range(27)) for n in N for s in S]
assert len(set(C))==648
assert all(all(G.has_edge(p[i],p[j]) for i,j in G.edges) for p in C)
def orbits(L,group):
 unseen=set(L);out=[]
 while unseen:
  x=min(unseen,key=lambda x:tuple(sorted(x)));O={frozenset(p[i] for i in x) for p in group};unseen-=O;out.append(O)
 return out
assert sorted(map(len,orbits(Six,C)))==[72]
assert sorted(map(len,orbits(Six,N)))==[9]*8
# All sixers project to complement of a line in the affine plane;
# each projection has 6 lifts (ordered distinct intercepts).
fibers={p[:2] for p in P};Dct=defaultdict(list)
for s in Six:
 assert len({P[i][:2] for i in s})==6
 Dct[frozenset(P[i][:2] for i in s)].append(s)
assert len(Dct)==12 and set(map(len,Dct.values()))=={6}
for B in Dct:
 L=fibers-B;u,v,w=list(L)
 assert tuple((-u[i]-v[i])%3 for i in range(2))==w
canonical={frozenset(idx[(1,c,(c+k)%3)] for c in range(3))|frozenset(idx[(2,c,(-c+l)%3)] for c in range(3)) for k,l in it.permutations(range(3),2)}
assert canonical==set(Dct[frozenset((b,c) for b,c in fibers if b!=0)])
print('72 = 12 affine lines x 6 ordered intercept pairs; native group transitive, regular H27 eight orbits of9')
# Fermat marking exact over F19 (cube roots and rank incidence).
p=19;w=7
def rr(a):
 a=np.array(a,dtype=int)%p;i=0
 for j in range(a.shape[1]):
  q=next((q for q in range(i,len(a)) if a[q,j]),None)
  if q is None:continue
  a[[i,q]]=a[[q,i]];a[i]=a[i]*pow(int(a[i,j]),-1,p)%p
  for k in range(len(a)):
   if k!=i:a[k]=(a[k]-a[k,j]*a[i])%p
  i+=1
 return a[:i]
ls=[]
for (i,j),(k,l) in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))):
 for a,b in it.product(range(3),repeat=2):
  z=np.zeros((2,4),int);z[0,i]=-w**a;z[0,j]=1;z[1,k]=-w**b;z[1,l]=1;ls.append(rr(z))
ix={tuple(l.ravel()):i for i,l in enumerate(ls)}
F=nx.Graph();F.add_nodes_from(range(27))
F.add_edges_from((i,j) for i,j in it.combinations(range(27),2) if len(rr(np.vstack([ls[i],ls[j]])))==3)
iso=next(nx.algorithms.isomorphism.GraphMatcher(F,G).isomorphisms_iter());inv={v:k for k,v in iso.items()}
J=np.array([[(-1 if i==j else int(F.has_edge(i,j))) for j in range(27)] for i in range(27)])
E=J[[0,13,18]].sum(0);D=frozenset(i for i in range(27) if E[i]==0)
assert len(D)==6 and all(not F.has_edge(i,j) for i,j in it.combinations(D,2))
D0=frozenset(iso[i] for i in D);assert D0 in Six
A=[];diag=[]
for pi in it.permutations(range(4)):
 for h in it.product(range(3),repeat=3):
  ex=(0,)+h;M=np.zeros((4,4),int)
  for j,k in enumerate(pi):M[j,k]=pow(w,ex[j],p)
  perm=[ix[tuple(rr(l@M.T).ravel())] for l in ls]
  q=tuple(iso[perm[inv[i]]] for i in range(27));A.append(q)
  if pi==tuple(range(4)) and frozenset(q[i] for i in D0)==D0:diag.append(q)
assert sorted(map(len,orbits(Six,A)))==[18,54]
Cs=[q for q in C if frozenset(q[i] for i in D0)==D0]
As=[q for q in A if frozenset(q[i] for i in D0)==D0]
print('selected sixer Fermat labels',sorted(D),'native labels',sorted(P[i] for i in D0),'marking',sorted(iso.items()))
for name,Q in [('native',C),('Fermat',A),('native stabilizer',Cs),('Fermat stabilizer',As)]:
 gr=PermutationGroup([Permutation(q) for q in Q])
 print(name,'size',gr.order(),'center',gr.center().order(),'derived',gr.derived_subgroup().order(),'order histogram',dict(Counter(int(Permutation(q).order()) for q in Q)))
assert len(Cs)==9 and len(As)==36
# The intersection depends on this marking; do not claim canonical.
print('chosen marking intersection',len(set(A)&set(C)),'stabilizers intersection',len(set(Cs)&set(As)))
assert set(Cs)==set(diag) # for this deterministic marking
# Center of native H27 is translation in t, no nontrivial center
# element fixes a sixer. Native point-stabilizer is a linear Clifford
# representation on a qutrit (repository dictionary). Restricting
# that representation to this commuting subgroup cannot have the
# nontrivial projective commutator of the surface syzygy lifts.
assert all(tuple(idx[(b,c,(t+z)%3)] for b,c,t in P) not in Cs for z in [1,2])
assert all(tuple(a[b[i]] for i in range(27))==tuple(b[a[i]] for i in range(27)) for a,b in it.product(Cs,repeat=2))
print('PASS native sixer combinatorics + chosen diagonal marking; no native invariant choice or identification of central extensions')
