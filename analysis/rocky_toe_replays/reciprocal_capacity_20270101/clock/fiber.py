"""Exact fiber control certificate without square-root arithmetic: act in R=1 plane."""
import numpy as np,json
import h27base as h
def ranklie(G,p):
 d=len(G[0]);n=d*d;V=np.zeros((n,n),np.int64);active=np.zeros(n,bool);todo=[]
 def add(A):
  v=A.ravel().copy()%p
  while True:
   nz=np.flatnonzero(v)
   if not len(nz):return
   i=int(nz[0]);c=v[i]
   if not active[i]:
    V[i]=v*pow(int(c),-1,p)%p;active[i]=True;todo.append(i);return
   v[i:]=(v[i:]-c*V[i,i:])%p
 G=[(X-int(np.trace(X))*pow(d,-1,p)*np.eye(d,dtype=np.int64))%p for X in G]
 for X in G:add(X)
 i=0
 while i<len(todo):
  A=V[todo[i]].reshape(d,d)
  for B in G:add(A@B-B@A)
  i+=1
 return len(todo)
def run(p):
 C,S=h.logical(p);R=S[1]@S[2]%p;I=np.eye(27,dtype=np.int64)
 if not np.array_equal(R@C[0]@R@R%p,C[1]):R=R@R%p
 P=(I+R+R@R)*pow(3,-1,p)%p
 c=h.pivotrows(P.T,p);assert len(c)==9
 Y=P[:,c];r=h.pivotrows(Y,p);Y=Y@h.inv(Y[r],p)%p
 def comp(A):
  W=P@A@Y%p;Q=W[r];assert not np.any((Y@Q-W)%p);return Q
 K=comp(S[0]);I9=np.eye(9,dtype=np.int64)
 assert np.array_equal(K@K%p,I9)
 parity=[len(h.pivotrows(K+I9,p)),len(h.pivotrows(K-I9,p))]
 assert parity==[7,2]
 # Direct reflection-even P0-restricted powers; no roots or polar factors.
 A=C[0]
 G=[comp(h.matpow(A,k,p)) for k in range(1,5)]
 assert all(np.array_equal(K@B%p,B@K%p) for B in G)
 O=comp(A@C[1]-C[1]@A)
 assert np.array_equal(K@O@K%p,-O%p)
 out={'prime':p,'reflection_sectors':parity,'direct_even_power_Lie_ranks':[ranklie(G[:k],p) for k in range(1,5)],'direct_oriented_nonzero_rank':len(h.pivotrows(O,p)),'direct_with_orientation_ranks':[ranklie(G[:k]+[O],p) for k in range(1,5)]}
 # Congruence-weighted alternative inherited from raw Fourier maps.
 w=next(pow(x,(p-1)//3,p) for x in range(2,p) if pow(x,(p-1)//3,p)!=1)
 T=sum(pow(w,-j,p)*C[j] for j in range(3))%p
 Td=sum(pow(w,j,p)*C[j] for j in range(3))%p
 GG=[comp((F+Td@F@T+T@F@Td)%p) for F in [h.matpow(A,k,p) for k in range(1,5)]]
 assert all(np.array_equal(K@B%p,B@K%p) for B in GG)
 out['weighted_even_power_Lie_ranks']=[ranklie(GG[:k],p) for k in range(1,5)]
 out['weighted_with_orientation_ranks']=[ranklie(GG[:k]+[O],p) for k in range(1,5)]
 print(out,flush=True);return out
if __name__=='__main__':
 out=[run(p) for p in (271,277)]
 print(json.dumps(out,indent=2));open('fiber.json','w').write(json.dumps(out,indent=2)+'\n')
