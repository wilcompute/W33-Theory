import numpy as np,itertools,json
from scipy.linalg import expm
# Parity eigenbasis |0>, symmetric and antisymmetric (1,2).
U=np.array([[1,0,0],[0,2**-.5,2**-.5],[0,2**-.5,-2**-.5]])
sign=[1,1,-1];P=np.diag(sign);I2=np.eye(2);X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1])
def kron(xs):
 a=np.array([[1.]])
 for x in xs:a=np.kron(a,x)
 return a
def W(v):
 a,b,c,d=v;M=np.zeros((9,9),complex)
 for x,y in itertools.product(range(3),repeat=2):
  M[((x+b)%3)*3+(y+d)%3,x*3+y]=np.exp(2j*np.pi*((a*(x+2*b)+c*(y+2*d))%3)/3)
 return np.kron(U,U).T@M@np.kron(U,U)
def flux(labels):
 s=[int(x==2) for x in labels];return [sum(s[i:])%2 for i in range(len(s))]
def gauge(n):
 N=3**n;M=2**n;E=np.zeros((N*M,N))
 for j,s in enumerate(itertools.product(range(3),repeat=n)):
  f=sum(b*2**(n-1-i) for i,b in enumerate(flux(s)));E[j*M+f,j]=1
 G=[]
 for i in range(n):
  a=[np.eye(3)]*n;b=[I2]*n;a[i]=P;b[i]=Z
  if i+1<n:b[i+1]=Z
  G.append(kron(a+b))
 return E,G
E,G=gauge(2);P1=np.kron(P,np.eye(3));P2=np.kron(np.eye(3),P);L=[(i,1,0,0) for i in range(3)]+[(1,0,j,1) for j in range(3)]+[(1,0,1,0)]
Hs=[]
for i,v in enumerate(L+[L[0]]):
 w=W(v);h=(w+w.conj().T)/2 if i<7 else (w-w.conj().T)/(2j)
 if i<7:
  assert np.max(abs(P1@P2@h-h@P1@P2))<1e-12
  h0=(h+P1@h@P1)/2;h1=(h-P1@h@P1)/2
  T=np.kron(h0,np.eye(4))+np.kron(h1,np.kron(I2,X))
 else:
  assert np.max(abs(P1@h@P1+h))<1e-12
  T=np.kron(h,np.kron(X,I2))
 Hs.append((h,T))
err=max(np.max(abs(T@E-E@h)) for h,T in Hs);gerr=max(np.max(abs(T@g-g@T)) for h,T in Hs for g in G)
assert err<1e-12 and gerr<1e-12
rng=np.random.default_rng(42);vec=rng.normal(size=9)+1j*rng.normal(size=9);vec/=np.linalg.norm(vec);phys=E@vec
for i in range(80):
 h,T=Hs[i%8];t=rng.normal()
 vec=expm(-1j*t*h)@vec;phys=expm(-1j*t*T)@phys
 assert np.max(abs(phys-E@vec))<1e-11
# Check local Gauss bit strings and nearest swaps for all labels, all n to 8.
checks=0;swaps=0;max_support=0
for n in range(1,9):
 for s in itertools.product(range(3),repeat=n):
  f=flux(s)
  assert all(((s[i]==2)+f[i]+(f[i+1] if i+1<n else 0))%2==0 for i in range(n));checks+=n
  for i in range(n-1):
   t=list(s);t[i],t[i+1]=t[i+1],t[i]
   z=flux(t);diff=[j for j in range(n) if f[j]!=z[j]]
   assert diff==([i+1] if (s[i]==2)!=(s[i+1]==2) else [])
   swaps+=1
  t=list(s);t[0]=2 if s[0]!=2 else 0
  assert [j for j in range(n) if flux(t)[j]!=f[j]]==[0]
# Exact undetected operators: electric Z of link encodes parity of suffix; boundary Z total.
fault=[]
for idx in range(2):
 Zp=kron([np.eye(9),Z if idx==0 else I2,Z if idx==1 else I2])
 M=E.T@Zp@E
 assert np.max(abs(M-(P1@P2 if idx==0 else P2)))==0
 fault.append(dict(physical_index=idx,trace=float(np.trace(M)),undetected=True))
print(json.dumps(dict(physical_dimension=36,logical_dimension=9,gauss_residual=float(gerr),isometry_residual=float(err),random_sequence_residual=float(np.max(abs(phys-E@vec))),steps=80,gauss_bit_checks=checks,local_swap_checks=swaps,weight_one_logical_faults=fault),indent=2))
