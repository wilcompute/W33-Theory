"""Three and four FCC tetrahedron chain finite-size scaling in projected
delta/f spin-network sector (valence<=3). Four-valent channels studied
separately in four_valent_crossing_dynamics; not continuum scaling."""
import numpy as np,itertools as it
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from toe_20261211_e8_fcc_theta_recoupling import vertex
def lattice(n):
 P=[(0,0,0),(0,1,1),(1,0,1),(1,1,0)];tet=[tuple(range(4))]
 step=[v for v in it.product([-1,0,1],repeat=3) if sum(x*x for x in v)==2]
 for _ in range(1,n):
  a,b=P[-2:];candidates=[tuple(np.array(a)+v) for v in step]
  candidates=[v for v in candidates if v not in P and np.sum((np.array(v)-b)**2)==2]
  pairs=[(v,w) for v,w in it.combinations(candidates,2) if np.sum((np.array(v)-w)**2)==2]
  v,w=max(pairs,key=lambda t:(t[0][0]+t[1][0],t))
  k=len(P);tet.append((k-2,k-1,k,k+1));P.extend([v,w])
 E=sorted({e for t in tet for e in it.combinations(t,2)});assert len(E)==5*n+1
 F=sorted({tuple(E.index(e) for e in it.combinations(t,2)) for s in tet for t in it.combinations(s,3)});assert len(F)==4*n
 assert all(sum((np.array(P[i])-P[j])**2)==2 for i,j in E)
 return P,E,F
def build(n):
 P,E,F=lattice(n);at=[[j for j,e in enumerate(E) if v in e] for v in range(len(P))]
 deg=np.zeros(len(P),int);left=np.array(list(map(len,at)));states=[]
 def rec(k,bits):
  if k==len(E):states.append(bits);return
  a,b=E[k];left[[a,b]]-=1
  for s in [0,1]:
   deg[[a,b]]+=s
   if all(deg[v]<=3 and (deg[v]!=1 or left[v]>0) for v in [a,b]):rec(k+1,bits|(s<<k))
   deg[[a,b]]-=s
  left[[a,b]]+=1
 rec(0,0)
 occ=lambda s,k:(s>>k)&1
 tr=np.array([any(sum(occ(s,k) for k in a)==3 for a in at) for s in states])
 ix={s:i for i,s in enumerate(states)}
 elec=np.array([s.bit_count() for s in states]);print('n',n,'vertices',len(P),'links',len(E),'states',len(states),'trivalent',sum(tr),flush=True)
 def sign(seq):return (-1)**sum(a>b for a,b in it.combinations(seq,2))
 d=248;rows=[];cols=[];data=[]
 for f in F:
  sites=[([k for k in f if k in a],[k for k in a if k not in f]) for a in at if any(k in a for k in f)]
  assert len(sites)==3
  for i,s in enumerate(states):
   for mask in range(8):
    z=s^sum((mask>>j&1)<<k for j,k in enumerate(f));j=ix.get(z)
    if j is None:continue
    amp=d**-1.5
    for act,sp0 in sites:
     sp=[k for k in sp0 if occ(s,k)]
     a=tuple(occ(s,k) for k in act);b=tuple(occ(z,k) for k in act)
     if len(sp)<=1:v=vertex(a,b,len(sp),d)
     elif len(sp)==2 and a in [(1,0),(0,1)] and b==a[::-1]:v=1.
     else:v=0.
     if sum(a)+len(sp)==3:v*=sign([k for k in act if occ(s,k)]+sp)
     if sum(b)+len(sp)==3:v*=sign([k for k in act if occ(z,k)]+sp)
     amp*=v
     if not amp:break
    if amp:rows.append(i);cols.append(j);data.append(amp)
 W=coo_matrix((data,(rows,cols)),shape=(len(states),)*2).tocsr()
 assert np.linalg.norm((W-W.T).data)<1e-10
 for g in [.5,1,3]:
  H=diags(elec)-g*W;e,V=eigsh(H,k=2,which='SA',v0=np.ones(len(states)),tol=1e-10);o=np.argsort(e);p=abs(V[:,o[0]])**2
  print('n,g',n,g,'ground per tetra',e[o[0]]/n,'gap',e[o[1]]-e[o[0]],'link density',p@elec/len(E),'trivalent probability',p@tr,flush=True)
for n in [1,2,3,4]:build(n)
print('PASS finite tetrahedral chain scaling only, no full valence4 or continuum claim')
