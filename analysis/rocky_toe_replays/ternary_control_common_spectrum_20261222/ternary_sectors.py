import itertools,numpy as np,json
from collections import Counter
def W(q,v):
 a,b,c,d=v;M=np.zeros((q*q,q*q),complex);r=pow(2,-1,q)
 for x,y in itertools.product(range(q),repeat=2):
  M[((x+b)%q)*q+(y+d)%q,x*q+y]=np.exp(2j*np.pi*((a*(x+r*b)+c*(y+r*d))%q)/q)
 return M
def labels(q,r=1):return [(i,1,0,0) for i in range(q)]+[(1,0,j,1) for j in range(q)]+[(1,0,r,0)]
def pairing(q,a,b):return (a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2])%q
def closure(q,S):
 S={tuple(v) for v in S}|{tuple((-x)%q for x in v) for v in S};before=-1
 while len(S)>before:
  before=len(S);S|={tuple((x+y)%q for x,y in zip(a,b)) for a in S for b in S if pairing(q,a,b)}
 return len(S)
rows=[]
for q in [3,5,7,11]:
 L=labels(q);A=sum(W(q,v) for v in L[:q])/q;B=sum(W(q,v) for v in L[q:2*q])/q
 H=A+A.conj().T+B+B.conj().T
 eps=2*np.pi/q;ev=np.linalg.eigvalsh(H)
 expected=sorted([2*np.cos(eps/4),-2*np.cos(eps/4),2*np.sin(eps/4),-2*np.sin(eps/4)]+[1,-1]*(2*(q-2))+[0]*((q-2)**2))
 err=float(np.max(abs(ev-expected)));assert err<1e-12
 # Exact Wilson loop from four active sites.
 h=(-pow(2,-1,q))%q;l=(h+1)%q
 ix=[h*q+h,l*q+h,l*q+l,h*q+l];phase=np.prod([H[ix[(i+1)%4],ix[i]] for i in range(4)])
 assert abs(phase-np.exp(2j*np.pi/q))<1e-12
 rows.append(dict(q=q,N=q*q,square_spectrum=expected[:0]+[-2*np.cos(eps/4),-2*np.sin(eps/4),2*np.sin(eps/4),2*np.cos(eps/4)],square_flux_angle=float(np.angle(phase)),dimers=2*(q-2),isolated=(q-2)**2,full_spectrum_error=err))
# Seven direction control: exact closure by symplectic label commutators
L=labels(3);cens=Counter();minimal=[]
for k in range(1,8):
 for I in itertools.combinations(range(7),k):
  n=closure(3,[L[i] for i in I]);cens[k,n]+=1
  if n==80:minimal.append(I)
m=min(map(len,minimal))
print(json.dumps(dict(families=rows,closure_full=closure(3,L),min_axes=m,min_sets=[i for i in minimal if len(i)==m],census={str(k):v for k,v in cens.items()}),indent=2))
