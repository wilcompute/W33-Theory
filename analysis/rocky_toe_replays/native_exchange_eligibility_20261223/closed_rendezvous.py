"""Time-independent two-endpoint quantum exchange Hamiltonian on live SCCs.
Check that chord transports reduce to one 21-exchange holonomy."""
import numpy as np,json
from collections import deque,Counter
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
N=6**7;P=6**np.arange(7);x=np.arange(N,dtype=np.int64);p=(x[:,None]//P)%6
base=(1,3,2,6,4,5);edges=[(i,j) for i in range(7) for j in range(i+1,7)]
def run(mask):
 L=[[(i+a)%7 for a in (base if not(mask>>i&1) else (base[0],)+base[:0:-1])] for i in range(7)]
 inv=[{j:k for k,j in enumerate(row)} for row in L]
 src=[];dst=[];out=np.zeros(N,np.int8)
 for i,j in edges:
  a,b=inv[i][j],inv[j][i];idx=np.flatnonzero((p[:,i]==a)&(p[:,j]==b));out[idx]+=1
  src.extend(idx.tolist());dst.extend((idx+P[i]*(1 if a<5 else -5)+P[j]*(1 if b<5 else -5)).tolist())
 G=csr_matrix((np.ones(len(src),np.int8),(src,dst)),shape=(N,N));R=G.T.tocsr()
 dead=np.zeros(N,bool);roots=np.flatnonzero(out==0);dead[roots]=True;q=deque(roots.tolist())
 while q:
  z=q.popleft()
  for k in R.indices[R.indptr[z]:R.indptr[z+1]]:
   if not dead[k]:dead[k]=True;q.append(int(k))
 live=np.flatnonzero(~dead);g=G[live][:,live];num,labs=connected_components(g,directed=True,connection='strong')
 rows=[]
 for label in range(num):
  vs=live[labs==label];m=len(vs);gg=G[vs][:,vs];links=list(zip(*gg.nonzero()))
  assert len(links)==gg.nnz
  data={}
  for a,b in links:
   i,j=np.flatnonzero(p[vs[a]]!=p[vs[b]])
   perm=np.arange(7);perm[[i,j]]=perm[[j,i]]
   data[a,b]=np.eye(7)[perm]
  for frac in (False,True):
   def mat(a,b):
    S=data[a,b]
    return (np.eye(7)+1j*S)/np.sqrt(2) if frac else S.astype(complex)
   ad=[[] for _ in vs]
   for a,b in links:ad[a].append((b,1,mat(a,b)));ad[b].append((a,-1,mat(a,b).conj().T))
   U={0:np.eye(7,dtype=complex)};height={0:0};q=[0]
   for a in q:
    for b,d,V in ad[a]:
     if b not in U:U[b]=V@U[a];height[b]=height[a]+d;q.append(b)
   assert len(q)==m
   # exact local one-round product root using each edge once.
   v=list(p[vs[0]]);remaining=list(edges);W=np.eye(7,dtype=complex)
   while remaining:
    e=next((e for e in remaining if L[e[0]][v[e[0]]]==e[1] and L[e[1]][v[e[1]]]==e[0]),None);assert e is not None
    remaining.remove(e);i,j=e;v[i]=(v[i]+1)%6;v[j]=(v[j]+1)%6
    perm=np.arange(7);perm[[i,j]]=perm[[j,i]];S=np.eye(7)[perm]
    W=((np.eye(7)+1j*S)/np.sqrt(2) if frac else S)@W
   assert v==list(p[vs[0]])
   H=np.zeros((7*m,7*m),complex);M=np.zeros_like(H);wind=Counter();err=0
   # H has local adjacency in original gauge. M is gauge-transformed, with chord twists.
   for a,b in links:
    k=height[a]+1-height[b];assert k%21==0;k//=21;wind[k]+=1
    Z=U[b].conj().T@mat(a,b)@U[a]
    err=max(err,np.max(np.abs(Z-np.linalg.matrix_power(W,k))))
    H[b*7:(b+1)*7,a*7:(a+1)*7]+=mat(a,b)
    H[a*7:(a+1)*7,b*7:(b+1)*7]+=mat(a,b).conj().T
    M[b*7:(b+1)*7,a*7:(a+1)*7]+=Z
    M[a*7:(a+1)*7,b*7:(b+1)*7]+=Z.conj().T
   assert err<1e-12,(mask,m,err)
   # Spectrum equals direct sum of scalar twisted clock graphs, one per holonomy eigenphase.
   eigen=np.linalg.eigvals(W);expected=[]
   for z in eigen:
    T=np.zeros((m,m),complex)
    for a,b in links:
     k=(height[a]+1-height[b])//21;T[b,a]+=z**k;T[a,b]+=np.conj(z**k)
    expected.extend(np.linalg.eigvalsh(T))
   actual=np.linalg.eigvalsh(H);specerr=float(np.max(np.abs(np.array(sorted(expected))-actual)));assert specerr<1e-11
   rows.append({'states':m,'links':len(links),'sqrt_swap':frac,'winding_histogram':dict(wind),'chord_factor_residual':float(err),'spectral_factor_residual':specerr,'holonomy_angles':np.sort(np.angle(eigen)).tolist(),'lowest_energy':float(actual[0]),'highest_energy':float(actual[-1])})
 return {'mask':mask,'SCCs':num,'tests':rows}
print(json.dumps([run(11),run(7)],indent=2))
