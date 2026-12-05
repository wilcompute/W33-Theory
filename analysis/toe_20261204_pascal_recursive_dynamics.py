"""Gaussian Pascal recursive erasure, translations, braid and virtual dynamics.
Run with NumPy. Exact modular ranks and syndrome tests; eigenspectra numerical.
"""
import numpy as np,itertools as it,math,json
from collections import Counter
def subspaces(n):
 L=[{frozenset([0])}]
 for k in range(n): L.append({u|frozenset(x^v for x in u) for u in L[-1] for v in range(1,2**n) if v not in u})
 return [sorted(z,key=lambda x:tuple(sorted(x))) for z in L]
def rr(a):
 a=np.array(a,dtype=np.int64).copy()%3;r=0;p=[]
 for j in range(a.shape[1]):
  i=np.flatnonzero(a[r:,j])
  if not len(i):continue
  i=i[0]+r;a[[r,i]]=a[[i,r]];a[r]=a[r]*a[r,j]%3;c=a[:,j].copy();c[r]=0;a=(a-c[:,None]*a[r])%3;p.append(j);r+=1
  if r==len(a):break
 return a[:r],p
def rank(a):return len(rr(a)[1])
def matrices(n):
 L=subspaces(n);k=n//2
 A=np.array([[int(a<=b) for b in L[k]] for a in L[k-1]])
 G=np.array([[int(a<=b) for a in L[k]] for b in L[k+1]])
 return L[k],A,G
def support(A,G,T):
 R=sorted(set(range(A.shape[1]))-set(T));return len(T)-rank(A[:,T])-rank(G)+rank(G[:,R])
def info(n):
 L,A,G=matrices(n);v=1<<(n-1);F=[i for i,U in enumerate(L) if max(U)<v or v in U];S=sorted(set(range(len(L)))-set(F));k=len(L)-rank(A)-rank(G)
 assert not np.any(A@G.T%3)
 return (len(L),k,len(F),len(S),[support(A,G,F),support(G,A,F)],len(F)-(2*len(F)-rank(A[:,F])-rank(G[:,F])),2*len(S)-rank(A[:,S])-rank(G[:,S])-2*k)
def dist(A,G,S):
 R,p=rr(G);seen={};hist=Counter();cyc=set();test=0
 for w in range(4):
  for inds in it.combinations(S,w):
   for vals in it.product([1,2],repeat=w):
    z=np.zeros(A.shape[1],dtype=np.int64);z[list(inds)]=vals;key=bytes((A@z%3).astype('uint8'));test+=1
    for old in seen.get(key,[]):
     v=(z-old)%3;hist[int(np.count_nonzero(v))]+=1
     red=v.copy()
     for row,j in zip(R,p):red=(red-red[j]*row)%3
     if np.any(red):cyc.add(bytes(v.astype('uint8')));cyc.add(bytes((-v%3).astype('uint8')))
    seen.setdefault(key,[]).append(z)
 return (test,dict(hist),len(cyc)),cyc
def null(a):
 R,p=rr(a);free=[i for i in range(a.shape[1]) if i not in p];N=np.zeros((len(free),a.shape[1]),dtype=int)
 for j,f in enumerate(free):N[j,f]=1;N[j,p]=-R[:,f]%3
 return N
def extend(G,N):
 R,p=rr(G);Q=[]
 for z in N:
  v=z.copy()
  for row,j in zip(R,p):v=(v-v[j]*row)%3
  if np.any(v):
   j=int(np.flatnonzero(v)[0]);v=v*v[j]%3;R=np.vstack([R,v]);p.append(j);Q.append(z)
 return np.array(Q)
def gb(n,k,q=2):
 a=b=1
 for j in range(k):a*=q**(n-j)-1;b*=q**(k-j)-1
 return a//b
def main():
 out={}
 out['erasure']={n:info(n) for n in [2,4,6]}
 assert out['erasure'][4]==(35,7,14,21,[0,0],12,2)
 assert out['erasure'][6]==(1395,217,310,1085,[0,0],250,618)
 assert out['erasure'][2][4]==[1,1]
 L,A,G=matrices(4);F=[i for i,U in enumerate(L) if max(U)<8 or 8 in U];S=sorted(set(range(35))-set(F))
 full,_=dist(A,G,list(range(35)));sub,cyc=dist(A,G,S);dual,_=dist(G,A,S)
 assert full==(54811,{6:5600},560) and sub==dual==(11523,{6:560},56)
 out['distance']=[full,sub,dual]
 Z=extend(G,null(A));X=extend(A,null(G));assert rank(Z@X.T)==7
 trans=[]
 for b in range(8):
  perm=[L.index(frozenset(x^(b if x&8 else 0) for x in U)) for U in L]
  trans.append(Z[:,perm]@X.T%3)
 out['character_ranks']=[rank(sum((1 if (b&a).bit_count()%2==0 else -1)*trans[b] for b in range(8))) for a in range(8)]
 assert out['character_ranks']==[0]+[1]*7
 assert all(any(np.array_equal(G[i]*G[j],np.eye(35,dtype=int)[k]) for i,j in it.combinations(range(15),2)) for k in range(35))
 out['onsite_phase_single_overlap']=True
 z=np.frombuffer(min(cyc),dtype=np.uint8).astype(int);idx=np.flatnonzero(z);pieces=[]
 out['cycle']=[(sorted(L[i]),int(z[i])) for i in idx]
 for pair in np.split(idx,3):
  v=np.zeros(35,dtype=int);v[pair]=z[pair];pieces.append(v)
 syn=np.array([A@v%3 for v in pieces]);assert list(np.count_nonzero(syn,axis=1))==[4]*3 and not np.any(syn.sum(axis=0)%3)
 states=list(it.product(range(3),repeat=3));ener=np.array([np.count_nonzero(np.array(s)@syn%3) for s in states])
 out['syndrome_energy_hist']={int(k):v for k,v in Counter(ener).items()};assert out['syndrome_energy_hist']=={0:3,4:18,6:6}
 adj=np.zeros((27,27))
 for j,s in enumerate(states):
  for i in range(3):
   t=list(s);t[i]=(t[i]+1)%3;adj[j,states.index(tuple(t))]=1
 adj=adj+adj.T
 orbits=[[(0,a,b),(1,(a+1)%3,(b+1)%3),(2,(a+2)%3,(b+2)%3)] for a,b in it.product(range(3),repeat=2)]
 w=np.exp(2j*np.pi/3);out['virtual_splitting']=[]
 for h in [.1,.05,.02,.01,.005]:
  vals=[]
  for l in range(3):
   V=np.zeros((27,9),complex)
   for j,o in enumerate(orbits):
    for m,s in enumerate(o):V[states.index(s),j]=w**(m*l)/np.sqrt(3)
   vals.append(float(np.linalg.eigvalsh(V.conj().T@(np.diag(ener)-h*adj)@V)[0]))
  out['virtual_splitting'].append([h,vals,(vals[1]-vals[0])/h**3])
 assert abs(out['virtual_splitting'][-1][2]-9/8)<.01
 L3=subspaces(3);flags=[(u,w) for u in L3[1] for w in L3[2] if u<=w]
 T=[np.array([[int(a!=b and a[1-i]==b[1-i]) for b in flags] for a in flags]) for i in range(2)];I=np.eye(len(flags),dtype=int)
 assert all(np.array_equal(t@t,t+2*I) and not np.any((t+I)@(t+I)%3) for t in T)
 assert np.array_equal(T[0]@T[1]@T[0],T[1]@T[0]@T[1])
 R=[2*t-I for t in T];out['hecke']={'flags':len(flags),'nilpotent_ranks':[rank(t+I) for t in T],'unitarized_braid_residual':int(np.max(abs(R[0]@R[1]@R[0]-R[1]@R[0]@R[1])))}
 rows=[[1]]
 for n in range(1,101):
  prev=rows[-1];rows.append([((prev[k] if k<n else 0)+(-1)**(n-k)*(prev[k-1] if k else 0))%3 for k in range(n+1)])
 assert all(rows[n][k]==(0 if n%2==0 and k%2 else math.comb(n//2,k//2)%3) for n in range(101) for k in range(n+1))
 out['q_lucas_entries']=sum(map(len,rows))
 out['rate']=[[m,gb(2*m,m),math.prod(2**(2*j-1)-1 for j in range(1,m+1))] for m in range(1,7)]
 out['rate_limit']=math.prod(1-2.**-j for j in range(1,100))*math.prod(1-2.**-(2*j-1) for j in range(1,100))
 val,mul=np.unique(np.round(np.linalg.eigvalsh(A.T@A+G.T@G),8),return_counts=True)
 out['real_incidence_spectrum']=[[float(v),int(m)] for v,m in zip(val,mul)]
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
