"""Unprojected quintic invariant affine fermion cell and reciprocal tetrahedral gauge dynamics."""
import numpy as np,itertools as it, json, math
from scipy.linalg import lstsq,solve
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
from fractions import Fraction
def act(s,kills,makes):
 s=list(s);g=1
 for i in kills:
  if i not in s:return None
  k=s.index(i);g*=(-1)**k;s.pop(k)
 for i in makes:
  if i in s:return None
  k=sum(j<i for j in s);g*=(-1)**k;s.insert(k,i)
 return tuple(s),g
st={n:list(it.combinations(range(9),n))for n in range(1,6)}
ix={n:{s:i for i,s in enumerate(st[n])}for n in st}
def matrix(n,m,kill,make):
 A=np.zeros((len(st[m]),len(st[n])),dtype=np.int64)
 for j,s in enumerate(st[n]):
  o=act(s,kill,make)
  if o:A[ix[m][o[0]],j]=o[1]
 return A
def native():
 pts=list(it.product(range(3),repeat=2));C=np.zeros((84,4),dtype=np.int64)
 for d,v in enumerate([(1,k)for k in range(3)]+[(0,1)]):
  u=set(pts)
  while u:
   a=min(u);line=[((a[0]+t*v[0])%3,(a[1]+t*v[1])%3)for t in range(3)]
   z=[pts.index(p)for p in line];C[ix[3][tuple(sorted(z))],d]=(-1)**sum(x>y for x,y in it.combinations(z,2));u.difference_update(line)
 H=matrix(3,2,[0],[])@C[:,2];P=matrix(3,4,[],[0])@C[:,3]
 vecs=[H,C[:,0],C[:,1],P];ns=[2,3,3,4];norms=[1.,np.sqrt(3),np.sqrt(3),np.sqrt(2)]
 a=np.zeros((2,4,4),dtype=np.int64);a[0,0,1]=a[0,2,3]=a[1,0,2]=1;a[1,1,3]=-1
 # Output map on unnormalized vectors, both A and A^dagger, all leakage coordinates.
 lengths=[len(st[n+d])for n in ns for d in (-1,1)];starts=np.cumsum([0]+lengths)
 targets=np.zeros((int(starts[-1]),4),dtype=np.int64)
 # targets columns j*2+0 and j*2+1 multiply sqrt(3)/6 and sqrt(6)/6 respectively
 for j,ai in enumerate(a):
  for k,n in enumerate(ns):
   for z,(v,d)in enumerate(zip((ai[:,k],ai.T[:,k]),(-1,1))):
    for i,w in enumerate(v):
     if not w:continue
     # unnormalized action target norm(v_k)/norm(v_i)
     s=(i,k)
     if s in ((0,1),(0,2)):rad=0;fac=6
     elif s in ((1,0),(2,0)):rad=0;fac=2
     elif s in ((1,3),(2,3)):rad=1;fac=2
     elif s in ((3,1),(3,2)):rad=1;fac=3
     else:raise ValueError(s)
     targets[starts[2*k+z]:starts[2*k+z+1],j*2+rad]+=int(w)*fac*vecs[i]
 terms=[];columns=[];cubic=None
 for degree in (1,3,5):
  for kill in it.combinations(range(9),(degree+1)//2):
   for make in it.combinations(range(9),(degree-1)//2):
    z=[]
    for n,v in zip(ns,vecs):
     z.append(matrix(n,n-1,kill,make)@v)
     z.append(matrix(n+1,n,kill,make).T@v)
    terms.append((kill,make));columns.append(np.concatenate(z))
  if degree==3:cubic=np.array(columns).T
 V=np.array(columns).T
 # Exact upper rank bound from four independent forward/adjoint bilinear consistency relations.
 # The unnormalized vectors make these linear relations integer.
 relations=np.zeros((4,V.shape[0]),dtype=np.int64)
 rr=0
 for k in (1,2):
  relations[rr,starts[2*k]:starts[2*k+1]]=vecs[0]
  relations[rr,starts[1]:starts[2]]=-vecs[k];rr+=1
 for k in (1,2):
  relations[rr,starts[6]:starts[7]]=vecs[k]
  relations[rr,starts[2*k+1]:starts[2*k+2]]=-vecs[3];rr+=1
 assert np.all(relations@V==0) and np.all(relations@targets==0)
 assert np.linalg.matrix_rank(relations.astype(float))==4
 # Certified rank by row/column pivots modulo prime (integer arithmetic).
 def pivots(M,p):
  A=(M.copy()%p).astype(np.int64);rows=np.arange(A.shape[0]);r=0;cols=[]
  for c in range(A.shape[1]):
   k=np.flatnonzero(A[r:,c])
   if not len(k):continue
   k=int(k[0]+r);A[[r,k]]=A[[k,r]];rows[[r,k]]=rows[[k,r]]
   A[r,c:]=A[r,c:]*pow(int(A[r,c]),-1,p)%p
   A[r+1:,c:]=(A[r+1:,c:]-A[r+1:,c,None]*A[r,c:])%p
   cols.append(c);r+=1
   if r==A.shape[0]:break
  return rows[:r],np.array(cols)
 rows,cols=pivots(V,257);assert len(cols)==623
 rows2,cols2=pivots(V,509);assert len(cols2)==623
 # Exact sparse solution discovered from the pivot-minor reconstruction.
 # Hard-code the resulting integer witness so replay never depends on LAPACK
 # choosing a particular underdetermined solution.
 witness=[
 ((1,4),(5,),[2,0,0,0]),((1,6),(7,),[0,0,2,0]),
 ((2,3),(5,),[0,0,2,0]),((2,8),(7,),[2,0,0,0]),
 ((3,5),(8,),[0,-1,0,0]),((4,5),(6,),[0,0,0,-1]),
 ((6,7),(4,),[0,-1,0,0]),((7,8),(3,),[0,0,0,1]),
 ((0,3,4),(1,6),[0,2,0,0]),((0,3,5),(1,7),[0,0,0,2]),
 ((0,3,6),(5,7),[-2,0,0,0]),((0,4,8),(5,7),[0,0,-2,0]),
 ((0,6,7),(2,5),[0,0,0,2]),((0,6,8),(2,3),[0,2,0,0])]
 cc=np.array([terms.index((k,m))for k,m,_ in witness])
 nums=np.array([v for _,_,v in witness],dtype=np.int64)
 den=[1,1,1,1]
 assert np.array_equal(V[:,cc]@nums,targets)
 rational=(cc,nums,den)
 # rank certificate proves feasibility regardless of numerical reconstruction.
 rad=np.array([np.sqrt(3)/6,np.sqrt(6)/6]*2)
 fulltarget=(targets*rad).reshape(V.shape[0],2,2).sum(axis=2)
 c,_,_,_=lstsq(V.astype(float),fulltarget,lapack_driver='gelsy',cond=1e-10)
 ccubic,_,r3,_=lstsq(cubic.astype(float),fulltarget,lapack_driver='gelsy',cond=1e-10)
 err=float(np.max(abs(V@c-fulltarget)))
 assert err<1e-10
 out=dict(rows=V.shape[0],quintic_monomials=V.shape[1],rank_mod257=len(cols),rank_mod509=len(cols2),integer_adjoint_constraints=int(relations.size),cubic_rank_numerical=int(r3),cubic_max_fit_residual=float(np.max(abs(cubic@ccubic-fulltarget))),unprojected_quintic_max_fit_residual=err,numerical_l1=np.sum(abs(c),axis=0).tolist())
 if rational is not None:
  cc,nums,den=rational
  out['exact_rational_synthesis']={'denominators':den,'nonzero_coefficients':np.sum(nums!=0,axis=0).tolist(),'verified_integer_equalities':int(V.shape[0]*4),'l1_radical_bound':[float(np.sum(abs(nums[:,2*j]))/den[2*j]*rad[2*j]+np.sum(abs(nums[:,2*j+1]))/den[2*j+1]*rad[2*j+1])for j in range(2)]}
  # Keep sparse coefficients directly in portable certificate.
  out['exact_rational_synthesis']['terms']=[{'annihilate':list(terms[k][0]),'create':list(terms[k][1]),'numerators':nums[j].tolist()}for j,k in enumerate(cc)if np.any(nums[j])]
 else:out['exact_rational_synthesis']=None
 return out
def tetra(M):
 # tetrahedron with 6 edge variables and 4 triangular plaquettes; star tree gauge elimination.
 E=list(it.combinations(range(4),2));ei={e:j for j,e in enumerate(E)}
 G=np.zeros((4,6),int)
 for j,(a,b)in enumerate(E):G[a,j]=1;G[b,j]=-1
 F=[]
 for a,b,c in it.combinations(range(4),3):
  f=np.zeros(6,int);f[ei[a,b]]=1;f[ei[b,c]]=1;f[ei[a,c]]=-1;F.append(f)
 assert all(np.all(G@f==0)for f in F)
 bits=[sum(1<<i for i in s)for s in it.combinations(range(8),4)]
 tree=[ei[(0,i)]for i in (1,2,3)];chord=[i for i in range(6)if i not in tree]
 # Gauss convention G e=q, electron hop a→b decreases e_(a,b).
 states=[];qs=[]
 for b in bits:
  q=np.array([((b>>(2*x))&3).bit_count()-1 for x in range(4)])
  for c in it.product(range(-M,M+1),repeat=3):
   e=np.zeros(6,int);e[chord]=c
   e[tree]=-(q-G@e)[1:]
   if np.max(abs(e))>M:continue
   assert np.array_equal(G@e,q)
   states.append((b,tuple(e)));qs.append(q)
 k={s:i for i,s in enumerate(states)};dim=len(states)
 # Hermitian charge transfer with orbital conversion across all edges
 # (not a rotationally invariant 3D Dirac regulator; tetrahedral interacting cell).
 Z=np.diag([1.,-1.]);X=np.array([[0.,1.],[1.,0.]])
 T=(-Z-1j*X)/2
 hr=[];hc=[];hv=[];fr=[];fc=[];fv=[];hc_count=0;fc_count=0;blocked_h=0;blocked_f=0
 for j,(b,e0)in enumerate(states):
  e=np.array(e0)
  en=1.3*sum((1 if i%2==0 else -1)for i in range(8)if b>>i&1)
  hr.append(j);hc.append(j);hv.append(en)
  for l,(u,v)in enumerate(E):
   for a,beta in it.product(range(2),repeat=2):
    for i,s,amp,de in ((2*u+a,2*v+beta,T[a,beta],1),(2*v+beta,2*u+a,T[a,beta].conjugate(),-1)):
     if not b>>s&1 or b>>i&1:continue
     eb=e.copy();eb[l]+=de
     if abs(eb[l])>M:blocked_h+=1;continue
     bb=b^(1<<i)^(1<<s);ind=k[(bb,tuple(eb))]
     sg=(-1)**((b&(((1<<max(i,s))-1)^((1<<(min(i,s)+1))-1))).bit_count())
     assert np.array_equal(G@eb,qs[ind]);hc_count+=1
     hr.append(ind);hc.append(j);hv.append(amp*sg)
  for f in F:
   for sign in (-1,1):
    eb=e+sign*f
    if np.max(abs(eb))>M:blocked_f+=1;continue
    ind=k[(b,tuple(eb))];assert np.array_equal(G@eb,qs[ind]);fc_count+=1
    fr.append(ind);fc.append(j);fv.append(.5)
 H=sp.csr_matrix((hv,(hr,hc)),shape=(dim,dim));P=sp.csr_matrix((fv,(fr,fc)),shape=(dim,dim))
 assert (H-H.getH()).nnz==0 and (P-P.T).nnz==0
 e2=np.array([sum(x*x for x in e)for b,e in states]);q=np.array(qs)
 init=np.zeros(dim,complex);init[k[(170,(0,)*6)]]=1
 out=[];vectors={}
 for U,K in ((0.,0.),(1.,0.),(1.,1.),(4.,1.)):
  A=H+U*sp.diags(e2,dtype=float)-K*P
  for t in (.5,1.5,3.):
   y=expm_multiply(-1j*t*A,init);p=abs(y)**2
   out.append(dict(electric=U,magnetic=K,time=t,defect_pair_density=float(p@np.sum(q==1,axis=1)/4),electric_energy=float(p@e2),mean_plaquette_cos=float(np.vdot(y,P@y).real/4),norm_residual=float(abs(p.sum()-1)),native_pair_balance=float(p@(np.sum(q==1,axis=1)-np.sum(q==-1,axis=1)))))
   if t==1.5:vectors[(U,K)]=y
 return dict(cutoff=M,gauss_sector_dimension=dim,gauss_matter_updates=hc_count,gauss_plaquette_updates=fc_count,blocked_matter=blocked_h,blocked_plaquette=blocked_f,runs=out),states,vectors
def rotor_tail():
 # Single compact U(1) link: exact finite reference and smaller truncations.
 from scipy.stats import poisson
 def state(M,g,t):
  e=np.arange(-M,M+1,dtype=float)
  H=sp.diags([np.full(2*M,.3),g*e*e,np.full(2*M,.3)],[-1,0,1],format='csr')
  x=np.zeros(2*M+1,complex);x[M]=1
  return expm_multiply(-1j*t*H,x)
 out=[]
 for g,t in it.product((0.,2.),(.5,2.)):
  ref=state(30,g,t)
  for M in (2,4,6,8):
   x=state(M,g,t);z=np.zeros(61,complex);z[30-M:31+M]=x
   J=.6;bound=math.exp(J*t)*poisson.sf(M-1,J*t)
   tail=float(np.linalg.norm(ref[np.abs(np.arange(-30,31))>=M]))
   err=float(np.linalg.norm(z-ref))
   assert tail<=bound+1e-12 and err<=2*J*t*bound+1e-12
   out.append(dict(electric=g,time=t,cutoff=M,tail_amplitude=tail,tail_bound=bound,cutoff_error=err,cutoff_bound=2*J*t*bound))
 return out
if __name__=='__main__':
 n=native()
 t1,s1,v1=tetra(1);t2,s2,v2=tetra(2)
 idx={s:i for i,s in enumerate(s2)};idxs=[idx[s]for s in s1]
 compare=[]
 for k in v1:
  a=v1[k];b=v2[k];z=np.zeros(len(b),complex);z[idxs]=a
  compare.append(dict(electric=k[0],magnetic=k[1],state_error_at_t1_5=float(np.linalg.norm(z-b)),out_of_M1_probability=float(max(0.,1-np.sum(abs(b[idxs])**2)))))
 print(json.dumps(dict(native=n,tetra=[t1,t2],cutoff_compare=compare,rotor_tail=rotor_tail()),indent=2))
