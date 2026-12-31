"""Native four-state fermionic cell, exact protected finite-lattice Wilson embedding and local averaging."""
import itertools as it, json
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
def maxabs(a):return float(np.max(np.abs(a)))
def act(s,kills,makes):
 s=list(s);g=1
 for i in kills:
  if i not in s:return None
  k=s.index(i);g*=(-1)**k;s.pop(k)
 for i in makes:
  if i in s:return None
  k=sum(j<i for j in s);g*=(-1)**k;s.insert(k,i)
 return tuple(s),g
st={n:list(it.combinations(range(9),n)) for n in (2,3,4)}
ix={n:{s:i for i,s in enumerate(st[n])} for n in st}
def matrix(n,m,kill,make):
 a=np.zeros((len(st[m]),len(st[n])))
 for j,s in enumerate(st[n]):
  o=act(s,kill,make)
  if o:a[ix[m][o[0]],j]=o[1]
 return a
def local():
 C=np.zeros((84,4))
 pts=list(it.product(range(3),repeat=2))
 for d,v in enumerate([(1,k)for k in range(3)]+[(0,1)]):
  u=set(pts)
  while u:
   a=min(u);line=[((a[0]+t*v[0])%3,(a[1]+t*v[1])%3)for t in range(3)]
   z=[pts.index(p)for p in line];C[ix[3][tuple(sorted(z))],d]=(-1)**sum(x>y for x,y in it.combinations(z,2));u.difference_update(line)
 H=np.hstack([matrix(3,2,[i],[])@C for i in range(9)])
 P=np.hstack([matrix(3,4,[],[i])@C for i in range(9)])
 assert maxabs(H.T@H-np.eye(36))==0 and maxabs(P.T@P-2*np.eye(36))==0
 # 00,10,01,11; select hole tag0,d2; neutral d0,d1; positive tag0,d3
 W=np.zeros((512,4))
 def fill(col,n,vec):
  for s,a in zip(st[n],vec):W[sum(1<<i for i in s),col]=a
 fill(0,2,H[:,2]);fill(1,3,C[:,0]/np.sqrt(3));fill(2,3,C[:,1]/np.sqrt(3));fill(3,4,P[:,3]/np.sqrt(2))
 assert maxabs(W.T@W-np.eye(4))<1e-14
 a=np.zeros((2,4,4));a[0,0,1]=a[0,2,3]=a[1,0,2]=1;a[1,1,3]=-1
 b=[W@v@W.T for v in a];Q=W@W.T
 car=[]
 for i,j in it.product(range(2),repeat=2):
  car.extend([maxabs(b[i]@b[j].T+b[j].T@b[i]-(Q if i==j else 0)),maxabs(b[i]@b[j]+b[j]@b[i])])
 n=np.array([k.bit_count() for k in range(512)])
 num=max(maxabs(n[:,None]*v-v*n[None,:]+v) for v in b)
 parity=maxabs((-1.)**n[:,None]*W-W*np.array([1,-1,-1,1])[None,:])
 # Rank theorem from previous transport; exhibit actual quintic synthesis of both local annihilators.
 terms=[];raw=[]
 for degree in (1,3,5):
  for kill in it.combinations(range(9),(degree+1)//2):
   for make in it.combinations(range(9),(degree-1)//2):
    h=matrix(3,2,kill,make);p=matrix(4,3,kill,make)
    terms.append((kill,make));raw.append(np.concatenate([(H.T@h@C).ravel(),(C.T@p@P).ravel()]))
 V=np.array(raw).T;target=np.zeros((288,2))
 target[2*4+0,0]=np.sqrt(3);target[144+1*36+3,0]=np.sqrt(6)
 target[2*4+1,1]=np.sqrt(3);target[144+0*36+3,1]=-np.sqrt(6)
 coeff=np.linalg.lstsq(V,target,rcond=None)[0]
 residual=maxabs(V@coeff-target);assert residual<1e-10
 assert max(car+[num,parity])<1e-12
 return dict(physical_modes=9,encoded_modes=2,physical_dimension=512,car_residual=max(car),charge_commutator_residual=num,parity_residual=parity,quintic_terms=len(terms),quintic_matrix_residual=residual,coefficient_l1=[float(sum(abs(coeff[:,j]))) for j in range(2)])
def fockchain(L,m=.3):
 M=2*L;bits=[sum(1<<i for i in s) for s in it.combinations(range(M),L)]
 idx={b:i for i,b in enumerate(bits)}
 Z=np.diag([1.,-1.]);X=np.array([[0,1],[1,0]])
 T=(-Z-1j*X)/2
 h=np.kron(np.eye(L),(m+1)*Z).astype(complex)
 for x in range(L-1):
  h[2*x:2*x+2,2*x+2:2*x+4]=T
  h[2*x+2:2*x+4,2*x:2*x+2]=T.conj().T
 rows=[];cols=[];vals=[];E=[];PAIR=[];charge=[];gauss=0
 links=[]
 for a,b in zip(*np.where(abs(h)>1e-12)):links.append((a,b,h[a,b]))
 occ=np.array([[(b>>i)&1 for i in range(M)]for b in bits])
 q=occ.reshape(-1,L,2).sum(axis=2)-1
 fields=np.cumsum(q,axis=1)[:,:-1];E=np.sum(fields**2,axis=1)
 for col,b in enumerate(bits):
  for i,j,v in links:
   if i==j:
    if b>>i&1:rows.append(col);cols.append(col);vals.append(v)
   elif b>>j&1 and not b>>i&1:
    y=(b^(1<<j))|(1<<i);dest=idx[y]
    sign=(-1)**((b&(((1<<max(i,j))-1)^((1<<(min(i,j)+1))-1))).bit_count())
    rows.append(dest);cols.append(col);vals.append(v*sign)
    # left→right electron lowers E, opposite raises; onsite leaves E.
    ed=np.zeros(L-1,dtype=int)
    if i//2>j//2:ed[j//2:i//2]=-1
    elif i//2<j//2:ed[i//2:j//2]=1
    assert np.array_equal(fields[dest]-fields[col],ed);gauss+=1
 H=sp.csr_matrix((vals,(rows,cols)),shape=(len(bits),len(bits)));assert maxabs((H-H.getH()).data) < 1e-12 if (H-H.getH()).nnz else True
 x=np.zeros(len(bits),complex);x[idx[sum(1<<(2*j+1)for j in range(L))]]=1
 out=[]
 for t in (.5,1.5,3.):
  U=expm(-1j*t*h);f=U[:,1::2];rho=f@f.conj().T
  # Slater check at zero electric coefficient, including local native defect probabilities.
  ncell=np.array([rho[2*j:2*j+2,2*j:2*j+2]for j in range(L)])
  pplus=np.linalg.det(ncell).real;pminus=np.linalg.det(np.eye(2)[None,:,:]-ncell).real
  for g in (0.,1.,4.):
   y=expm_multiply(-1j*t*(H+g*sp.diags(E,dtype=float)),x);p=abs(y)**2
   mean_plus=p@(q==1);mean_minus=p@(q==-1)
   assert abs(sum(mean_plus)-sum(mean_minus))<1e-10
   err=None if g else max(maxabs(mean_plus-pplus),maxabs(mean_minus-pminus))
   if err is not None:assert err<1e-10
   out.append(dict(time=t,electric_coefficient=g,native_pair_density=float(sum(mean_plus)/L),electric_length_energy=float(p@E),normalization_error=float(abs(sum(p)-1)),slater_defect_error=err))
 return dict(cells=L,gauss_sector_dimension=len(bits),gauss_hopping_checks=gauss,runs=out)
def wilson3(L=24,m=.3,r=1.):
 sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]);I=np.eye(2)
 alpha=[np.kron(sx,s)for s in (sx,sy,sz)];beta=np.kron(sz,I)
 k=2*np.pi*np.fft.fftfreq(L);q=np.meshgrid(k,k,k,indexing='ij')
 H=sum(np.sin(qj)[...,None,None]*a for qj,a in zip(q,alpha))+(m+r*sum(1-np.cos(qj)for qj in q))[...,None,None]*beta
 E2=sum(np.sin(qj)**2 for qj in q)+(m+r*sum(1-np.cos(qj)for qj in q))**2
 assert maxabs(H@H-E2[...,None,None]*np.eye(4))<1e-12
 E=np.sqrt(E2);corners=[]
 for b in it.product((0,L//2),repeat=3):corners.append(float(E[b]))
 # charge perturbations on top of the same many-body valence product:
 # one extra electron or one hole creates ± rank-one covariance difference.
 distance=sum((np.minimum(np.arange(L),L-np.arange(L)).reshape(tuple(L if j==d else 1 for j in range(3))))**2 for d in range(3))
 out=[]
 for t in (1.,2.,4.,6.):
  U=np.cos(E*t)[...,None,None]*np.eye(4)-1j*(np.sin(E*t)/E)[...,None,None]*H
  vals=[]
  for s in (0,2):
   amp=np.fft.ifftn(U[...,s],axes=(0,1,2));p=np.sum(abs(amp)**2,axis=-1)
   assert abs(p.sum()-1)<1e-12
   vals.append(float(np.sum(p*distance)))
  # Stagger-free onsite occupation transfer between bare valence and conduction bands.
  pair=float(np.mean(np.sum(abs(U[...,:2,2:])**2,axis=(-2,-1))))
  out.append(dict(time=t,positive_charge_excess_mean_squared_radius=vals[0],negative_charge_excess_mean_squared_radius=vals[1],bare_conduction_occupation_per_coarse_cell=pair))
 return dict(coarse_cells=L**3,physical_affine_subcells=2*L**3,corner_gaps=sorted(corners),dispersion_residual=maxabs(H@H-E2[...,None,None]*np.eye(4)),runs=out)
def averaging():
 # Direct finite-region operator norm validation. Parent is sum of local
 # binary projector penalties, V contains neutral exchange and leakage.
 X=np.array([[0.,1],[1,0]]);Z=np.diag([1.,-1.]);I=np.eye(2)
 rows=[]
 for L in (2,3,4,5):
  def put(v,i):
   a=np.ones((1,1))
   for j in range(L):a=np.kron(a,v if j==i else I)
   return a
  N=sum(put((I-Z)/2,i)for i in range(L));V=sum(.17*put(X,i)+.11*put(Z,i)for i in range(L))
  for i in range(L-1):V+=.23*put(X,i)@put(X,i+1)
  d=np.diag(N);V0=V*(d[:,None]==d[None,:]);v=np.linalg.norm(V,2)
  for gap in (10,40,160):
   for t in (.2,1.):
    U=expm(1j*t*gap*N)@expm(-1j*t*(gap*N+V))
    U0=expm(-1j*t*V0);err=np.linalg.norm(U-U0,2)
    bound=6*v/gap*(1+2*v*t)
    assert err<=bound+1e-10
    rows.append(dict(region_cells=L,delta=gap,time=t,error=float(err),finite_region_bound=float(bound)))
 return rows
if __name__=='__main__':
 print(json.dumps(dict(local=local(),chain=[fockchain(L)for L in (4,6,8)],wilson3=wilson3(),averaging=averaging()),indent=2))
