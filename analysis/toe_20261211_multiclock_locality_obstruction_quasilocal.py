"""Locality obstruction for flat multiclock connections with fixed
homogeneous generator, and a covariant quasi-local relaxed connection.
Exact analytic statements for finite local Hamiltonian matrices.
Not a GR hypersurface-deformation algebra."""
import numpy as np,itertools as it
from scipy.linalg import expm,expm_frechet
from math import factorial,exp
from collections import deque
# If flat d_i B_j-d_j B_i=[B_i,B_j], sum B_i=A independent of
# clocks, then d_diag B_i=[A,B_i]. Hence B_i(t1)=Ad(exp tA) A_i.
# Strict finite radius would require all ad_A^k A_i to vanish outside
# that radius. Positive local energy density gives a direct obstruction.
def graph(n,edges,m=.7,c=.4):
 I=np.eye(n);O=np.zeros_like(I);J=np.block([[O,I],[-I,O]])
 Ki=[np.zeros((2*n,2*n)) for _ in range(n)]
 for i in range(n):Ki[i][i,i]=m*m;Ki[i][i+n,i+n]=1
 adj=[set() for _ in range(n)]
 for i,j in edges:
  d=I[i]-I[j];K=c*np.outer(d,d)/2
  Ki[i][:n,:n]+=K;Ki[j][:n,:n]+=K;adj[i].add(j);adj[j].add(i)
 return J,np.array(Ki),adj
def dist(adj,i):
 D={i:0};Q=deque([i])
 while Q:
  u=Q.popleft()
  for v in adj[u]:
   if v not in D:D[v]=D[u]+1;Q.append(v)
 return np.array([D[j] for j in range(len(adj))])
def tail(A,Ki,t,adj,i):
 n=len(adj);D=dist(adj,i);S=expm(-t*A);K=S.T@Ki[i]@S
 # Ki PSD; contains p_i²/2, so diagonal of propagated p_j energy
 # >= |(S_pp)_ij|², leading Taylor term for distance r is
 # c^r path_count*t^(2r)/(2r)!, squared.
 assert np.min(np.linalg.eigvalsh(K))>-1e-10
 for r in range(1,min(7,D.max()+1)):
  j=np.flatnonzero(D==r)[0]
  lower=S[i+n,j+n]**2;assert K[j+n,j+n]>=lower-1e-18
  print('distance',r,'p_j coefficient',K[j+n,j+n],'p_i propagated lower',lower)
 # Rigorous banded-matrix exponential tail from finite range.
 # Support of Ki includes i and neighbors, so distance from support
 # >= r-1. ||P_far S^T P_support|| <= exp(x)x^(r-1)/(r-1)!.
 x=abs(t)*np.linalg.norm(A,2);N=np.linalg.norm(Ki[i],2)
 for r in range(2,D.max()+1):
  far=np.r_[D>=r,D>=r];bound=exp(x)*x**(r-1)/factorial(int(r-1))
  actual=np.linalg.norm(K[np.ix_(far,far)],2)
  assert actual<=N*bound**2+1e-11
 return K
n=31;edges=[(i,i+1) for i in range(n-1)]
J,K,adj=graph(n,edges);A=J@K.sum(0);i=n//2
# Exact integer shortest-path coefficient: scaled stiffness Kq
# offdiag -1, diagonal integer, r-th power first nonzero at dist r.
L=np.diag([len(a) for a in adj])-np.array([[int(j in a) for j in range(n)] for a in adj])
P=np.eye(n,dtype=object)
for r in range(1,16):
 P=P@L
 assert all(P[i,j]==(-1)**r for j in np.flatnonzero(dist(adj,i)==r))
 assert not any(P[i,j] for j in np.flatnonzero(dist(adj,i)>r))
print('exact chain nonzero shortest-path Taylor coefficients through distance15')
tail(A,K,.8,adj,i)
# FCC graph, 4³ primitive coordinate periodic sites.
pts=list(it.product(range(4),repeat=3));ix={p:i for i,p in enumerate(pts)};n=len(pts)
dirs=[(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(1,0,-1),(0,1,-1)]
edges={tuple(sorted((i,ix[tuple((a+b)%4 for a,b in zip(p,d))]))) for i,p in enumerate(pts) for d in dirs}
J,K,adj=graph(n,edges);Ai=J@K;A=Ai.sum(0)
tail(A,K,.4,adj,0)
# Relax fixed sum away from diagonal: S(t)=exp(sum t_i A_i).
# Permutation-covariant, flat, quasi-local, uniform evolution exact.
# B_i = Frechet_exp(T,A_i) exp(-T) = integral_0^1 Ad(exp uT) A_i du.
# With bounded local clocks, ||T|| uniformly bounded as n grows
# for bounded degree, so tail estimates independent of volume.
rng=np.random.default_rng(1211)
def conn(t,inds):
 T=np.einsum('i,ijk->jk',t,Ai);S=expm(T);Si=expm(-T)
 return S,[expm_frechet(T,Ai[i],compute_expm=False)@Si for i in inds]
t=rng.uniform(-.12,.12,n);inds=[0,1,2,3];S,B=conn(t,inds)
assert np.linalg.norm(S.T@J@S-J)<1e-10
eps=1e-5;d=[]
for i in inds:
 e=np.eye(n)[i]*eps;_,Bp=conn(t+e,inds);_,Bm=conn(t-e,inds);d.append([(a-b)/(2*eps) for a,b in zip(Bp,Bm)])
res=max(np.linalg.norm(d[a][b]-d[b][a]-(B[a]@B[b]-B[b]@B[a])) for a,b in it.combinations(range(len(inds)),2))
assert res<1e-7
# Common shift derivative is Frechet(T,A) exp(-T), not A generically.
T=np.einsum('i,ijk->jk',t,Ai);bsum=expm_frechet(T,A,compute_expm=False)@expm(-T)
assert np.linalg.norm(bsum-A)>1e-3
U,bb=conn(np.ones(n)*.2,[0]);assert np.allclose(U,expm(.2*A))
print('relaxed FCC flatness residual',res,'off-diagonal fixed-sum violation',np.linalg.norm(bsum-A))
# Verify localized derivative bound using support of Ai and exp series.
# For Bdressed=Ad exp(uT) Ai, far-far norm <=||Ai|| e^(2x) x^(2r)/(r!)².
# Frobenius not needed; operator norm. Ai has rows/cols on support.
D=dist(adj,0);x=np.linalg.norm(T,2)
for r in range(2,D.max()+1):
 far=np.r_[D>=r,D>=r];q=exp(x)*x**(r-1)/factorial(int(r-1))
 assert np.linalg.norm(B[0][np.ix_(far,far)],2)<=np.linalg.norm(Ai[0],2)*q*q+1e-11
print('PASS fixed-sum strict-locality obstruction and uniformly bounded quasi-local relaxed connection; no actual local GR constraint algebra')
