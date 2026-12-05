"""Gaussian Pascal higher homology, quadric cycles, Baxterization and spectra.
NumPy required. Run from any directory; JSON output to stdout.
"""
import numpy as np, itertools as it, math, json

def levels(n):
 L=[{frozenset([0])}]
 for k in range(n): L.append({u|frozenset(x^v for x in u) for u in L[-1] for v in range(1,2**n) if v not in u})
 return [sorted(z,key=lambda x:tuple(sorted(x))) for z in L]

def rank(a,p):
 a=np.array(a,dtype=np.int16).copy()%p;r=0
 for j in range(a.shape[1]):
  ids=np.flatnonzero(a[r:,j])
  if not len(ids):continue
  i=ids[0]+r;a[[r,i]]=a[[i,r]];a[r]=a[r]*pow(int(a[r,j]),-1,p)%p
  c=a[r+1:,j].copy();ids=np.flatnonzero(c);a[r+1+ids,j:]=(a[r+1+ids,j:]-c[ids,None]*a[r,j:])%p;r+=1
  if r==len(a):break
 return r

def inc(lo,hi):return np.array([[int(a<=b) for b in hi] for a in lo],dtype=np.int64)
def checks(L,k,r,s):return inc(L[k-r],L[k]),inc(L[k],L[k+s]).T

def main():
 out={};LL={n:levels(n) for n in range(2,7)}
 rows=[]
 for p,d in [(3,2),(7,3),(5,4),(31,5)]:
  for n,L in LL.items():
   for r in range(1,d):
    s=d-r
    for k in range(r,n-s+1):
     A,G=checks(L,k,r,s);assert not np.any(A@G.T%p)
     a,b=rank(A,p),rank(G,p);N=len(L[k]);K=N-a-b
     if K:rows.append([p,d,n,k,r,s,N,K,a,b])
 out['higher_codes']=rows
 assert len(rows)==33
 out['quadric_cycles']=[]
 for m in [2,3]:
  L=LL[2*m];A,G=checks(L,m,1,1);mask=(1<<m)-1
  def Q(x):return ((x&mask)&(x>>m)).bit_count()%2
  U0=frozenset(range(1<<m));z=np.array([(-1)**(m-int(math.log2(len(U&U0)))) if all(Q(x)==0 for x in U) else 0 for U in L[m]],dtype=np.int64)%3
  assert not np.any(A@z%3)
  rz=rank(G,3);nonboundary=rank(np.vstack([G,z]),3)>rz
  assert nonboundary and np.count_nonzero(z)==(6 if m==2 else 30)
  out['quadric_cycles'].append({'m':m,'weight':int(np.count_nonzero(z)),'nonboundary':bool(nonboundary),'support':[[sorted(U),int(c)] for U,c in zip(L[m],z) if c]})
 L=LL[3];F=[(u,w) for u in L[1] for w in L[2] if u<=w];T=[np.array([[int(a!=b and a[1-i]==b[1-i]) for b in F] for a in F]) for i in range(2)];I=np.eye(len(F));g=[t/np.sqrt(2) for t in T]
 def R(i,t):
  x=np.exp(1j*t);return (g[i]-x*np.linalg.inv(g[i]))/np.sqrt(2+.5-2*np.cos(t))
 errors=[]
 for t,u in it.product([0,.1,.7,1.4,2.9],repeat=2):
  a,b,c=R(0,t),R(1,t+u),R(0,u);err=np.max(abs(a@b@c-R(1,u)@R(0,t+u)@R(1,t)));un=max(np.max(abs(x.conj().T@x-I)) for x in [a,b,c]);errors.append([float(err),float(un)])
 out['baxter']={'tests':len(errors),'max_ybe_error':max(x[0] for x in errors),'max_unitarity_error':max(x[1] for x in errors)};assert max(max(x) for x in errors)<1e-12
 L=LL[4];A,G=checks(L,2,1,1);N=len(L[2]);seen={};cyc=set();coll=0
 for w in range(4):
  for inds in it.combinations(range(N),w):
   for vals in it.product([1,2],repeat=w):
    z=np.zeros(N,dtype=np.int64);z[list(inds)]=vals;s=bytes((A@z%3).astype(np.uint8))
    for old in seen.get(s,[]):
     v=(z-old)%3;assert np.count_nonzero(v)==6;coll+=1;cyc.add(bytes(v.astype(np.uint8)));cyc.add(bytes((-v%3).astype(np.uint8)))
    seen.setdefault(s,[]).append(z)
 Z=np.array([np.frombuffer(v,dtype=np.uint8) for v in sorted(cyc)],dtype=np.int64)
 R=rank(G,3);assert all(rank(np.vstack([G,z]),3)>R for z in Z)
 def perp(U):return frozenset(x for x in range(16) if all((x&y).bit_count()%2==0 for y in U))
 perm=[L[2].index(perp(U)) for U in L[2]];X=Z[:,perm];P=Z@X.T%3
 out['minimum_logicals']={'signed':len(Z),'collisions':coll,'span_mod_boundary_Z':rank(np.vstack([G,Z]),3)-R,'span_mod_boundary_X':rank(np.vstack([A,X]),3)-rank(A,3),'pairing_rank':rank(P,3),'nonzero_pairings':int(np.count_nonzero(P))}
 Adj=np.array([[int(U!=V and len(U&V)==2) for V in L[2]] for U in L[2]])
 ev,ct=np.unique(np.round(np.linalg.eigvalsh(Adj),8),return_counts=True);out['contact_spectrum']=[[float(a),int(b)] for a,b in zip(ev,ct)]
 counts=[math.comb(15,w)*(2**w+2*(-1)**w)//3 for w in range(16)];assert sum(counts)==3**14
 out['syndrome_energy_counts']=counts
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
