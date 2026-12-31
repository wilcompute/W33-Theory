"""Exact autonomous tick static-locality obstruction, arbitrary phases and unspecified unitary rows."""
import itertools as it,json
import numpy as np
from scipy.linalg import expm
from sympy import Matrix
st=list(it.product(range(3),range(3),range(2))); ix={s:i for i,s in enumerate(st)}
E=np.array([s+b+2*q for s,b,q in st])
bank=list(it.product(range(2),range(3))) # previous report uses bus fast
bank=[(b,q) for q,b in bank]
ma={(0,2):(1,1),(2,2):(1,4),(1,2):(0,4),
    (0,1):(1,0),(0,4):(1,2),(2,1):(1,3),(2,4):(1,5),
    (1,1):(0,2),(1,4):(2,2)}
target={ix[(s,*bank[m])]:ix[(t,*bank[n])] for (s,m),(t,n) in ma.items()}
a,b,c,d=map(ix.get,[(0,1,1),(1,2,0),(1,0,1),(2,1,0)])
assert target[a]==b and target[d]==c and all(E[i]==3 for i in [a,b,c,d])
dims=[3,3,2];gaps=[1,1,2]
def basis(edges):
 diag=[];off=[]
 for s,t in edges:
  states=list(it.product(range(dims[s]),range(dims[t])))
  for u in states:
   diag.append(np.diag([int((x[s],x[t])==u) for x in st]))
  for u,v in it.combinations(states,2):
   if gaps[s]*u[0]+gaps[t]*u[1]!=gaps[s]*v[0]+gaps[t]*v[1]:continue
   X=np.zeros((18,18),int);Y=X.copy()
   for i,x in enumerate(st):
    if (x[s],x[t])==u:
     y=list(x);y[s],y[t]=v;j=ix[tuple(y)]
     X[i,j]=X[j,i]=1;Y[i,j]=1;Y[j,i]=-1
   off.append((X,Y))
 return diag,off
D,O=basis([(0,1),(1,2)])
assert all(np.all(M@np.diag(E)==np.diag(E)@M) for M in D+[Z for xy in O for Z in xy])
assert all(M[a,d]==0 for M in D+[Z for xy in O for Z in xy])
flips=np.array([x[2] for x in st])
cross=np.where(flips[:,None]!=flips[None,:],1,0)
# BQ is the unique equal-energy bit flip; its matrix element at b,c determines all cross-bit entries
assert all(np.count_nonzero(cross*X)==0 for X,Y in O[:-1])
assert np.count_nonzero(cross*O[-1][0])==6
assert abs(O[-1][0][b,c])==abs(O[-1][1][b,c])==1
# Exact rank of full commutator for positive permutation completions (auxiliary, not needed for theorem).
remaining=[i for i in range(18) if i not in target];dest=[i for i in range(18) if i not in target.values()]
groups=[([i for i in remaining if E[i]==e],[i for i in dest if E[i]==e]) for e in range(7)]
cases=[]
for seq in it.product(*(list(it.permutations(v)) for u,v in groups)):
 p=target.copy()
 for (u,v),w in zip(groups,seq): p.update(zip(u,w))
 P=np.eye(18,dtype=int)[:,[p[i] for i in range(18)]]
 r=[]
 for k in range(2):
  A=Matrix.hstack(*[Matrix((xy[k]@P-P@xy[k]).reshape(-1,1)) for xy in O]);r.append(len(O)-A.rank())
 assert r==[1,0];cases.append(r)
# Exact 3-body Hamiltonian via chosen full involutory completion.
p=target.copy()
for i,j in list(target.items()):
 if j not in p:p[j]=i
 else:assert p[j]==i
for i in range(18):p.setdefault(i,i)
P=np.eye(18,dtype=int)[:,[p[i] for i in range(18)]]
assert np.array_equal(P@P,np.eye(18,dtype=int))
H3=np.pi/2*(np.eye(18)-P)
assert np.max(abs(expm(-1j*H3)-P))<2e-15
assert H3[a,b]!=0 and all(st[a][j]!=st[b][j] for j in range(3))
# Arbitrary random energy-conserving path Hamiltonians: commutator norm bound and bit transfer bound.
rng=np.random.default_rng(12131);worst=0.;worst2=0.;ratios=[]
for _ in range(500):
 H=sum(z*M for z,M in zip(rng.normal(size=len(D)),D)).astype(complex)
 for X,Y in O:
  H+=rng.normal()*X+1j*rng.normal()*Y
 w=np.linalg.eigvalsh(H);H-=(w[-1]+w[0])/2*np.eye(18)
 norm=(w[-1]-w[0])/2
 T=float(rng.uniform(.03,4));U=expm(-1j*T*H)
 err=max(np.sqrt(max(0.,2-2*abs(U[b,a]))),np.sqrt(max(0.,2-2*abs(U[c,d]))))
 g=abs(H[b,c])
 assert g<=2*err*norm+1e-12
 assert abs(U[b,a])<=min(1.,T*g)+1e-12
 assert 1-err**2/2<=2*T*norm*err+1e-12
 worst=max(worst,g/(2*err*norm));worst2=max(worst2,abs(U[b,a])/max(T*g,1e-20))
 ratios.append(err)
print(json.dumps(dict(energy_shell_sizes=[int(sum(E==e)) for e in range(7)],required_rows=len(target),static_path_obstruction=True,positive_permutation_completions=len(cases),commutant_offdiagonal_dimensions=cases,
  exact_three_body_replay_residual=float(np.max(abs(expm(-1j*H3)-P))),random_path_controls=500,max_commutation_bound_ratio=worst,max_transfer_bound_ratio=worst2,minimum_random_phase_optimized_error=min(ratios)),indent=2))
