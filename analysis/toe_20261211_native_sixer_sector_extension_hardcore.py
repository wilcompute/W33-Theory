"""Construct a sector-valued Heisenberg extension of the native sixer
action via coset induction, plus a native hard-core sixer Hamiltonian.
No invariant unique sixer and no spontaneous breaking at finite size."""
import itertools as it,numpy as np,networkx as nx
from collections import deque,Counter
from toe_20261211_w33_native_sixer_marking_obstruction import C,Cs,D0,Six,G,P
n=27;I=tuple(range(n));mul=lambda a,b:tuple(a[b[i]] for i in range(n));inv=lambda a:tuple(a.index(i) for i in range(n))
Gidx={q:i for i,q in enumerate(C)};assert len(Gidx)==648
Six=sorted(Six,key=lambda s:tuple(sorted(s)));si={s:i for i,s in enumerate(Six)}
s0=si[D0];m=len(Six);assert m==72
action=lambda g,s:frozenset(g[i] for i in s)
R=[next(g for g in C if action(g,D0)==s) for s in Six];R[s0]=I
Ri=list(map(inv,R));a=next(x for x in Cs if x!=I);b=next(x for x in Cs if x not in (I,a,mul(a,a)))
coords={mul([I,a,mul(a,a)][i],[I,b,mul(b,b)][j]):(i,j) for i,j in it.product(range(3),repeat=2)}
assert len(coords)==9
# Weyl lift W(u,v)=Z^u X^v acts |k>->omega^{u(k+v)}|k+v>.
# On fiber s, h(g,s)=R(gs)^-1 g R(s), with h(gg',s)=h(g,g's)h(g',s).
def lift(g):
 perm=np.zeros(3*m,dtype=int);ph=perm.copy()
 for s in range(m):
  t=si[action(g,Six[s])]
  u,v=coords[mul(Ri[t],mul(g,R[s]))]
  for k in range(3):
   l=(k+v)%3;perm[3*s+k]=3*t+l;ph[3*s+k]=u*l%3
 return perm,ph
def comp(a,b):
 p,q=a;r,s=b;return p[r],(s+q[r])%3
L={g:lift(g) for g in C}
for g,h in it.product([I,a,b],repeat=2):
 p,v=comp(L[g],L[h]);q,w=L[mul(g,h)]
 assert np.array_equal(p,q) and np.all((v-w).reshape(m,3)%3==((v-w).reshape(m,3)%3)[:,0,None])
# Generate native group with greedy set; lift these canonical Weyl
# matrices. BFS over quotient, compare any alternate lift of same
# quotient. All Schreier relation defects lie in diagonal C3^72.
def closure(gen):
 S={I};Q=deque([I])
 while Q:
  g=Q.popleft()
  for h in gen:
   q=mul(h,g)
   if q not in S:S.add(q);Q.append(q)
 return S
gen=[];S={I}
for g in C:
 if g not in S:gen.append(g);S=closure(gen)
 if len(S)==648:break
assert len(S)==648
print('native generators',len(gen))
S={I:L[I]};Q=deque([I]);defects=[]
while Q:
 g=Q.popleft()
 for h in gen:
  z=mul(h,g);U=comp(L[h],S[g])
  if z not in S:S[z]=U;Q.append(z)
  else:
   p,v=U;q,w=S[z]
   assert np.array_equal(p,q)
   f=(v-w).reshape(m,3)%3;assert np.all(f==f[:,0,None])
   # Convert input-index phase to output-index diagonal action.
   x=np.zeros(m,dtype=int);x[p[::3]//3]=f[:,0];defects.append(x)
assert len(S)==648
basis={}
def add(x):
 x=x.copy()%3
 for j,v in sorted(basis.items()):x=(x-x[j]*v)%3
 nz=np.flatnonzero(x)
 if not len(nz):return False
 j=int(nz[0]);basis[j]=x*int(x[j])%3;return True
for x in defects:add(x)
# Close the diagonal kernel under conjugation, permutation of sectors.
GP=[L[g][0][::3]//3 for g in gen]
while True:
 d=len(basis)
 for v in list(basis.values()):
  for p in GP:
   x=np.zeros(m,dtype=int);x[p]=v;add(x)
 if len(basis)==d:break
# Compare with kernel when ALL 648 canonical lifts are generators.
# Each is a diagonal modification of the chosen BFS lift.
d1=len(basis)
for g in C:
 p,v=L[g];q,w=S[g];assert np.array_equal(p,q)
 f=(v-w).reshape(m,3)%3;assert np.all(f==f[:,0,None])
 x=np.zeros(m,dtype=int);x[p[::3]//3]=f[:,0];add(x)
while True:
 d=len(basis)
 for v in list(basis.values()):
  for p in GP:
   x=np.zeros(m,dtype=int);x[p]=v;add(x)
 if len(basis)==d:break
print('sector extension kernel ranks: selected generator lifts',d1,'all canonical lifts',len(basis))
# At chosen fiber, restrictions of a,b are actual clock-shift.
p,v=comp(L[a],L[b]);q,w=comp(L[b],L[a]);assert np.array_equal(p,q)
assert np.all((v-w)[3*s0:3*s0+3]%3==1)
print('local central commutator omega; global commutator is sector-valued, not scalar')
# Native hard-core Hamiltonian on 27 vertices, chemical potential mu,
# penalty J>mu. Any occupied edge can remove one endpoint and lower
# energy by at least J-mu. Therefore all minima independent; maximal
# cardinality six, exactly72 ground labels. Gap >=min(mu,J-mu).
cliques=list(nx.enumerate_all_cliques(nx.complement(G)))
assert max(map(len,cliques))==6 and sum(len(c)==6 for c in cliques)==72
# Exact gap for J=2,mu=1: remove one point from a sixer -> -5
# vs ground -6, all integer energies. Coherent quantum transverse
# flip connects sixers only at order Hamming distance.
ov=Counter(len(s&t) for s,t in it.combinations(Six,2))
print('native hard-core ground energy -6 gap1 degeneracy72; sixer overlaps',dict(sorted(ov.items())))
# Degree of minimum tunneling graph; disconnected components if any.
a=max(ov);T=nx.Graph();T.add_nodes_from(range(m));T.add_edges_from((i,j) for i,j in it.combinations(range(m),2) if len(Six[i]&Six[j])==a)
print('minimum single-bit tunneling order',2*(6-a),'graph degrees',set(dict(T.degree()).values()),'components',sorted(map(len,nx.connected_components(T))))
# finite-size invariant uniform state possible; no unique selected
# geometry without field, thermodynamic limit, measurement etc.
print('PASS equivariant sector extension and exact native order-parameter Hamiltonian; not a derived Fermat vacuum')
