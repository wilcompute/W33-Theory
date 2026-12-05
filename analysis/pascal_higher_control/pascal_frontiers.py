"""Orthogonal logical orbit span, W33 unitary braid, Singer rings, contact matching."""
import numpy as np, itertools as it, json, math, collections as co
from pascal_next import levels,checks,rank
from pascal_barrier import masks,add,quadric

def reduce(v,B):
 while v[0]|v[1]:
  j=(v[0]|v[1]).bit_length()-1
  if j not in B:return v,j
  u=B[j];v=add(v,u[::-1] if v[0]>>j&1 else u)
 return v,None
def insert(v,B):
 v,j=reduce(v,B)
 if j is None:return False
 B[j]=v if v[0]>>j&1 else v[::-1];return True
def orbit_span(L,A,G,z,n):
 B={}
 for g in G:insert(masks(g),B)
 r=len(B);idx={U:i for i,U in enumerate(L)};perms=[]
 for i in range(n-1):
  for mode in (0,1):
   def f(x):return x^(((x>>i)&1)<<(i+1)) if mode==0 else x^((((x>>i)^(x>>(i+1)))&1)*((1<<i)|(1<<(i+1))))
   perms.append(np.array([idx[frozenset(f(x) for x in U)] for U in L]))
 q=[z];assert insert(masks(z),B)
 for v in q:
  for P in perms:
   w=v[P]
   if insert(masks(w),B):q.append(w)
 return len(q),r,len(B)
def w33_braid():
 def canon(v):
  a=next(x for x in v if x);return tuple(x*a%3 for x in v)
 P=sorted({canon(v) for v in it.product(range(3),repeat=4) if any(v)})
 def sym(a,b):return (a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])%3
 L=sorted({tuple(sorted({P.index(canon(tuple((a*x+b*y)%3 for x,y in zip(u,v)))) for a,b in it.product(range(3),repeat=2) if a or b})) for u,v in it.combinations(P,2) if sym(u,v)==0})
 F=[(p,l) for l,U in enumerate(L) for p in U];assert len(F)==160
 X=np.array([[int(a[0]==b[0])/4 for b in F] for a in F]);Y=np.array([[int(a[1]==b[1])/4 for b in F] for a in F]);w,U=np.linalg.eigh(X@Y@X);sel=U[:,abs(w-3/8)<1e-8];assert sel.shape[1]==24
 V=np.concatenate([sel,(Y@sel-(3/8)*sel)/np.sqrt((3/8)*(5/8))],axis=1);p=V.T@X@V;q=V.T@Y@V;i=np.eye(48);phase=(-1+2j*np.sqrt(2))/3;r=i+(phase-1)*p;s=i+(phase-1)*q
 ev,c=np.unique(np.round(w,8),return_counts=True)
 return dict(flags=len(F),PQP_spectrum=[[float(x),int(y)] for x,y in zip(ev,c)],active_dimension=len(i),TL_error=float(np.max(abs(p@q@p-3*p/8))),braid_error=float(np.max(abs(r@s@r-s@r@s))),unitarity_error=float(np.max(abs(r.conj().T@r-i))))
def singer(L,n,poly):
 def f(x):return (x<<1)^(poly if x>>(n-1) else 0)
 seq=[1]
 for _ in range(2**n-2):seq.append(f(seq[-1]))
 assert len(set(seq))==2**n-1 and f(seq[-1])==1
 U=frozenset(range(1<<(n//2)));idx={V:i for i,V in enumerate(L)};orb=[]
 while idx[U] not in orb:
  orb.append(idx[U]);V=frozenset(f(x) for x in U);assert len(U&V)==2**(n//2-1);U=V
 return dict(length=len(orb),gap=2*(1-math.cos(2*math.pi/len(orb))),orbit=orb)
def main():
 out={}
 for m in (2,3):
  LL=levels(2*m);L=LL[m];A,G=checks(LL,m,1,1);z=quadric(LL,m);span=orbit_span(L,A,G,z,2*m);ov=G@np.array(z!=0,dtype=int)
  change=[int(np.count_nonzero((z-c*g)%3)-np.count_nonzero(z)) for g in G for c in [1,2]]
  out[str(m)]=dict(orbit_span=span,overlap_hist={int(k):v for k,v in co.Counter(ov).items()},single_boundary_delta=min(change),singer=singer(L,2*m,{2:19,3:67}[m]))
 assert out['2']['orbit_span']==(7,14,21) and out['3']['orbit_span']==(217,589,806)
 assert out['3']['single_boundary_delta']==12
 out['braid']=w33_braid();assert max(out['braid'][k] for k in ['TL_error','braid_error','unitarity_error'])<1e-12
 LL=levels(4);L=LL[2];A,G=checks(LL,2,1,1);seen={};cyc=set()
 for inds in it.combinations(range(35),3):
  for vals in it.product([1,2],repeat=3):
   z=np.zeros(35,int);z[list(inds)]=vals;s=bytes((A@z%3).astype('uint8'))
   for old in seen.get(s,[]):
    v=(z-old)%3
    if np.any(v):cyc.update([bytes(v.astype('uint8')),bytes((-v%3).astype('uint8'))])
   seen.setdefault(s,[]).append(z)
 hist=co.Counter()
 for v in cyc:
  z=np.frombuffer(v,dtype='uint8');p=np.flatnonzero(z==1);q=np.flatnonzero(z==2)
  hist[sum(all(len(L[i]&L[j])==2 for i,j in zip(p,perm)) for perm in it.permutations(q))]+=1
 out['matchings']=dict(hist);assert hist=={6:560}
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
