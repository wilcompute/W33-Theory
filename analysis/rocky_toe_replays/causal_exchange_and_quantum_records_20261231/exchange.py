"""Native gauge-parity whole-Fock exchange and charged affine payload walk."""
import itertools as it, math,json
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
pi=math.pi;q=3;M=9
def mx(x):return float(np.max(np.abs(x)))
def swap(s):
 a=sum(i<M for i in s);b=len(s)-a
 return tuple(sorted((i+M)%(2*M)for i in s)),(-1)**(a*b)
def rotate_column(s):
 # numerator of Γ(e^{-iπσ_y/4}) for fixed flavor occupancy pattern.
 # Doubly occupied flavors contribute determinant one.
 S=set(s);single=[i for i in s if (i+M)%(2*M) not in S]
 ix={i:k for k,i in enumerate(single)};z={}
 for mask in range(1<<len(single)):
  w=[];sg=1
  for i in s:
   if i in ix and mask>>ix[i]&1:
    w.append((i+M)%(2*M));sg*=(-1 if i>=M else 1)
   else:w.append(i)
  sg*=(-1)**sum(a>b for a,b in it.combinations(w,2))
  z[tuple(sorted(w))]=sg
 return z
def exact_parity():
 rows=[]
 for N in range(4,9):
  checked=0;cols=0;maxk=0
  for s in it.combinations(range(18),N):
   z=rotate_column(s);b=sum(i>=9 for i in s);par=(-1)**b
   k=int(round(math.log2(len(z))));maxk=max(maxk,k)
   # S R = R P_B, exact integer column identity. Since R is exterior
   # power of a specified orthogonal one-particle rotation, this implies
   # R P_B R† = S on the entire sector. Each coefficient is /sqrt(2^k).
   for t,a in z.items():
    w,sg=swap(t);assert w in z and z[w]*sg==par*a
    E0=3-b;E1=3-sum(i>=9 for i in t)
    assert E1-E0==b-sum(i>=9 for i in t)
    checked+=1
   cols+=1
  rows.append(dict(total_particles=N,determinants=cols,integer_parity_identity_entries=checked,max_single_occupied_flavors=maxk))
 return rows
def local():
 pts=list(it.product(range(3),repeat=2));ix={p:i for i,p in enumerate(pts)}
 st={n:list(it.combinations(range(M),n))for n in (2,3,4)};loc={n:{x:i for i,x in enumerate(v)}for n,v in st.items()}
 P=np.zeros((len(st[3]),4))
 for d,v in enumerate([(1,k)for k in range(3)]+[(0,1)]):
  u=set(pts)
  while u:
   a=min(u);ls=[((a[0]+t*v[0])%3,(a[1]+t*v[1])%3)for t in range(3)];z=[ix[p]for p in ls]
   P[loc[3][tuple(sorted(z))],d]=(-1)**sum(i>j for i,j in it.combinations(z,2))/np.sqrt(3);u.difference_update(ls)
 def ann(n,i):
  r=[];c=[];v=[]
  for j,s in enumerate(st[n]):
   if i in s:
    k=s.index(i);r.append(loc[n-1][s[:k]+s[k+1:]]);c.append(j);v.append((-1)**k)
  return sp.csr_matrix((v,(r,c)),shape=(len(st[n-1]),len(st[n])))
 E=np.hstack([np.sqrt(3)*ann(3,i)@P for i in range(9)])
 A=np.hstack([np.sqrt(3/2)*ann(4,i).T@P for i in range(9)])
 assert mx(E.T@E-np.eye(36))<1e-14 and mx(A.T@A-np.eye(36))<1e-14
 return st,{2:E,3:P,4:A}
def sector(N):
 states=list(it.combinations(range(18),N));ix={s:i for i,s in enumerate(states)}
 b=np.array([sum(i>=9 for i in s)for s in states]);a=N-b
 rr=[];cc=[];vv=[];Srow=[];Ssg=[]
 for j,s in enumerate(states):
  sw,sg=swap(s);Srow.append(ix[sw]);Ssg.append(sg)
  for i in s:
   if i>=9 or i+9 in s:continue
   dst=tuple(sorted((set(s)-{i})|{i+9}));k=ix[dst]
   assert b[k]==b[j]+1
   rr.append(k);cc.append(j);vv.append((-1)**sum(i<x<i+9 for x in s))
 T=sp.csr_matrix((vv,(rr,cc)),shape=(len(states),len(states)),dtype=float)
 J=T-T.T;S=sp.csr_matrix((Ssg,(Srow,range(len(states)))),shape=J.shape)
 return states,ix,a,b,J,S
def physical():
 st,D=local();rows=[]
 rng=np.random.default_rng(33)
 for N in range(4,9):
  states,ix,a,b,J,S=sector(N)
  # Entire native good manifold grouped by local number, sparse isometry.
  parts=[];inputs=[];descriptions=[]
  for n in (2,3,4):
   m=N-n
   if m not in D:continue
   p=sp.kron(sp.csr_matrix(D[n]),sp.csr_matrix(D[m]),format='csr')
   inds=[ix[s+tuple(i+9 for i in t)]for s,t in it.product(st[n],st[m])]
   r,c=p.nonzero();Z=sp.csr_matrix((p.data,(np.array(inds)[r],c)),shape=(len(states),p.shape[1]))
   parts.append(Z)
   # Each logical direction combination, and all nine defect tag pairs sampled diagonally.
   active=[(d,e)for d,e in it.product(range(4),repeat=2)]
   for d,e in active:
    for i in (0,4,8):
     c1=d if n==3 else 4*i+d;c2=e if m==3 else 4*((i+2)%9)+e
     k=c1*D[m].shape[1]+c2
     inputs.append(Z[:,k].toarray()[:,0]);descriptions.append((n,m,d,e,i))
  P=sp.hstack(parts,format='csr')
  X=np.column_stack(inputs);v=rng.normal(size=X.shape[1])+1j*rng.normal(size=X.shape[1]);v/=np.linalg.norm(X@v)
  X=np.column_stack([X,X@v])
  def rot(t,V):return expm_multiply(t*J,V,traceA=0.)
  def G(V,inverse=False):
   # R D R†; D=e^{-iπ/2(N_B−3)^2}, global phase removed.
   Y=rot(-pi/4,V)
   Y=np.exp((1j if inverse else -1j)*pi/2*(b-3)**2)[:,None]*Y
   return np.exp((-1j if inverse else 1j)*pi/4)*rot(pi/4,Y)
  g=G(X);target=(X-1j*S@X)/np.sqrt(2)
  err=mx(g-target);assert err<1e-12
  Z=rot(-pi/4,X);proj=P.T@Z
  intermediate=np.min(np.sum(abs(proj)**2,axis=0))
  def Zrot(phi,V):return np.exp(-1j*phi*(b-3)**2)[:,None]*V
  maxerr=0.;leak=0.
  for theta in (.23,.61):
   Y=Zrot(-pi/2,X);Y=G(Y,True);Y=Zrot(2*theta,Y);Y=G(Y);Y=Zrot(pi/2,Y)
   Y=np.exp(1j*theta*((a-3)**2+(b-3)**2))[:,None]*Y
   one=((a!=3)^(b!=3)).astype(float)[:,None]
   want=(1-one)*X+one*(np.cos(theta)*X-1j*np.sin(theta)*S@X)
   maxerr=max(maxerr,mx(Y-want));leak=max(leak,float(np.max(abs(np.sum(abs(P.T@Y)**2,axis=0)-1))))
  assert maxerr<1e-12 and leak<1e-12
  rows.append(dict(N=N,physical_dimension=len(states),native_good_dimension=P.shape[1],tested_input_columns=X.shape[1],sqrt_swap_residual=err,arbitrary_hop_residual=maxerr,final_projection_norm_error=leak,minimum_intermediate_fixed_parent_weight=float(intermediate)))
 return rows
def bloch(t1,t2,k):
 sx=np.array([[0,1],[1,0]],complex);sk=np.array([[0,np.exp(-1j*k)],[np.exp(1j*k),0]],complex)
 return (math.cos(t2)*np.eye(2)-1j*math.sin(t2)*sk)@(math.cos(t1)*np.eye(2)-1j*math.sin(t1)*sx)
def dispersion():
 checks=0;err=0.;M=.35;theta=.6;rows=[]
 for t1,t2 in ((.37,.44),(.6,.6),(.6,.3)):
  for k in np.linspace(-pi,pi,257):
   rhs=math.cos(t1)*math.cos(t2)-math.sin(t1)*math.sin(t2)*math.cos(k)
   err=max(err,abs(np.trace(bloch(t1,t2,k)).real/2-rhs));checks+=1
 sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1])
 B=math.sin(theta)**2*sz-math.sin(theta)*math.cos(theta)*sy
 for n in (8,16,32,64,128):
  dt=1/n;t1=theta+M*dt/2;t2=theta-M*dt/2;run=[];gen=[]
  for p in (0,.25,.5,1,2):
   U=bloch(t1,t2,pi+p*dt);E=math.acos(np.clip(np.trace(U).real/2,-1,1))/dt
   run.append(abs(E-math.sqrt(M*M+math.sin(theta)**2*p*p)))
   from scipy.linalg import expm
   gen.append(mx(U-expm(-1j*dt*(M*sx+p*B)))/dt)
  rows.append(dict(refinement=n,max_energy_error=max(run),max_generator_error=max(gen)))
 return dict(Bloch_checks=checks,trace_residual=err,mass=M,speed=math.sin(theta),refinement=rows)
def charge_walk():
 # two native defects opposite sign, each with fixed independent 4d logical
 # payload. Hopping-only macro moves complete local state; if both occupied
 # leaves bond alone. Open compact Gauss strings, neutral total.
 L=24;st=[(x,y)for x,y in it.product(range(L),repeat=2)if x!=y];ix={s:i for i,s in enumerate(st)}
 dis=np.array([abs(x-y)for x,y in st]);center=np.array([(x+y)/2 for x,y in st]);checks=0;payload=0
 # layers include edges starting at parity; no wrapping
 layers=[]
 for parity in (0,1):
  pairs=[]
  for x in range(parity,L-1,2):
   y=x+1;pp=[]
   for j,s in enumerate(st):
    occx=x in s;occy=y in s
    if occx==occy or not occx:continue
    spc=s.index(x);z=list(s);z[spc]=y;z=tuple(z);k=ix[z]
    rho=np.zeros(L,int);rho[s[0]]+=1;rho[s[1]]-=1
    rr=np.zeros(L,int);rr[z[0]]+=1;rr[z[1]]-=1
    E=np.cumsum(rho)[:-1];D=np.cumsum(rr)[:-1]-E
    target=np.zeros(L-1,int);target[x]=-1 if spc==0 else 1
    assert np.array_equal(D,target);checks+=1
    for a,b in it.product(range(4),repeat=2):
     labels=np.zeros(L,int);labels[s[0]]=a;labels[s[1]]=b
     labels[x],labels[y]=labels[y],labels[x]
     want=np.zeros(L,int);want[z[0]]=a;want[z[1]]=b
     assert np.array_equal(labels,want);payload+=1
    pp.append((j,k))
   pairs.extend(pp)
  layers.append(pairs)
 rows=[]
 for sigma in (0,.35,1.1,2.):
  X=np.zeros(len(st),complex);X[ix[11,12]]=1
  for _ in range(30):
   for pp in layers:
    for i,j in pp:
     a,b=X[i],X[j]
     X[i]=math.cos(.41)*a-1j*math.sin(.41)*b;X[j]=math.cos(.41)*b-1j*math.sin(.41)*a
   X*=np.exp(-1j*sigma*dis)
  p=abs(X)**2;m=float(p@center)
  rows.append(dict(string_phase=sigma,mean_separation=float(p@dis),adjacent_probability=float(sum(p[dis==1])),center_variance=float(p@(center-m)**2),norm_residual=abs(float(sum(p))-1)))
 return dict(sites=L,basis=len(st),Gauss_forward_checks=checks,payload_transport_checks=payload,steps=30,rows=rows)
def main():
 print(json.dumps(dict(exact_parity=exact_parity(),physical=physical(),dispersion=dispersion(),charge_walk=charge_walk()),indent=2))
if __name__=='__main__':main()
