"""Exact finite S4 quantum gauge coupling of native syndrome triplet on triangle."""
import numpy as np,math,json
from collections import Counter
from itertools import product
from scipy.sparse import coo_matrix,csr_matrix,diags
from scipy.linalg import eigh
from triplet import PER,REP,TAU,idx,ONE,mul,inv

def cycles(p):
 seen=set();out=[]
 for i in range(4):
  if i in seen:continue
  j=i;k=0
  while j not in seen:seen.add(j);k+=1;j=p[j]
  out.append(k)
 return tuple(sorted(out))
CT=sorted(set(cycles(p) for p in PER))
classes={c:[p for p in PER if cycles(p)==c] for c in CT}
def monomial(R,a):
 i=int(np.flatnonzero(R[:,a])[0]);return i,int(R[i,a])
# gauge-fixed ambient residual gauge basis; neutral has d=1, charged mobile and
# static reference triplet d=3 each, both real as conjugate reps.
def setup(d,st=None):
 if st is None:st=d
 basis=list(product(range(3),PER,range(d),range(st)));ii={q:i for i,q in enumerate(basis)};n=len(ii)
 def O(g):return REP[g] if d==3 else np.ones((1,1),dtype=np.int64)
 # residual group action by signed permutations
 transforms=[]
 for g in PER:
  perm=[];sg=[]
  for x,h,a,b in basis:
   aa,s=monomial(O(g),a);bb,t=(monomial(O(g),b) if st==d else (0,1));k=mul(mul(g,h),inv(g))
   perm.append(ii[x,k,aa,bb]);sg.append(s*t)
  transforms.append((np.array(perm),np.array(sg)))
 # Project each ambient vector onto invariants. Signed orbit basis orthogonal.
 cols=[];seen=set()
 for j in range(n):
  if j in seen:continue
  C=Counter()
  for perm,sg in transforms:C[int(perm[j])]+=int(sg[j])
  seen.update(C)
  c=np.zeros(n)
  for i,v in C.items():c[i]=v
  norm=np.linalg.norm(c)
  if norm>0:cols.append(c/norm)
 V=np.column_stack(cols)
 assert np.max(abs(V.T@V-np.eye(len(cols))))<1e-12
 assert all(np.linalg.norm(sg[:,None]*V-V[perm])<1e-12 for perm,sg in transforms)
 def sparse_hop():
  rows=[];cols=[];data=[]
  for j,(x,h,a,b) in enumerate(basis):
   for y in [(x+1)%3,(x-1)%3]:
    g=h if (y,x)==(2,0) else inv(h) if (y,x)==(0,2) else ONE
    aa,sg=monomial(O(g),a)
    rows.append(ii[y,h,aa,b]);cols.append(j);data.append(-sg)
  return coo_matrix((data,(rows,cols)),shape=(n,n)).tocsr()
 H=sparse_hop();assert (H-H.T).nnz==0
 Es=[]
 # Each original link has left-transposition convolution, then exact
 # re-gauge the spanning tree (01,12) to identities. Tree shifts transport matter.
 for l in range(3):
  rows=[];cols=[];data=[]
  for j,(x,h,a,b) in enumerate(basis):
   rows.append(j);cols.append(j);data.append(1.)
   for t in TAU:
    g=t if (l==0 and x in (1,2)) or (l==1 and x==2) else ONE
    aa,s=monomial(O(g),a)
    rows.append(ii[x,mul(t,h),aa,b]);cols.append(j);data.append(-s/6)
  E=coo_matrix((data,(rows,cols)),shape=(n,n)).tocsr()
  assert np.max(abs((E-E.T).data),initial=0)<1e-12
  Es.append(E)
 # Native plaquette holonomy potential. Same link Hamiltonian neutral/charged.
 B=diags([int(h!=ONE) for x,h,a,b in basis],format='csr')
 def comp(A):
  C=V.T@(A@V);assert np.linalg.norm(A@V-V@C)<1e-10;return (C+C.T)/2
 HH=comp(H);EE=[comp(E) for E in Es];BB=comp(B)
 assert all(np.linalg.eigvalsh(E)[0]>-1e-10 for E in EE)
 return basis,ii,V,HH,EE,BB
def analyze(d):
 basis,ii,V,H,EE,B=setup(d);n=V.shape[1];E=sum(EE);eiggroups={}
 # Fixed flux (no electric terms); verify physical sector dimension and energy spectrum.
 # H preserves conjugacy classes; V has support in a single matter x and class.
 lab=[]
 for u in V.T:
  j=int(np.flatnonzero(abs(u)>1e-12)[0]);x,h,*_=basis[j];lab.append(cycles(h))
 for c in CT:
  ids=[i for i,l in enumerate(lab) if l==c];M=H[np.ix_(ids,ids)]
  eiggroups[str(c)]=dict(dim=len(ids),hopping_spectrum=np.linalg.eigvalsh(M).tolist())
 # init localized triplet at 0, static color singlet, h identity. Neutral d1 trivial.
 q=np.zeros(len(basis));q[[ii[0,ONE,a,a] for a in range(d)]]=1/math.sqrt(d)
 w=V.T@q;assert np.linalg.norm(V@w-q)<1e-12
 # Evolve full constrained link+matter Hamiltonian.
 curves=[]
 for t0,eps,K in [(0.,.7,.4),(.8,0.,.4),(.8,.7,.4),(1.6,.7,.4),(.8,.7,1.5)]:
  A=t0*H+eps*E+K*B;ev,U=eigh(A);initE=float(w@A@w)
  for tm in [1.,2.,4.]:
   z=U@(np.exp(-1j*tm*ev)*(U.T@w));psi=V@z
   D=np.zeros((3,len(CT)))
   for p,(x,h,a,b) in zip(abs(psi)**2,basis):D[x,CT.index(cycles(h))]+=p
   assert abs(D.sum()-1)<1e-12
   px=D.sum(1);ph=D.sum(0);nz=D>1e-14
   mi=float(np.sum(D[nz]*np.log(D[nz]/(px[:,None]*ph[None,:])[nz])))
   err=abs(float(np.vdot(z,A@z).real)-initE);assert err<1e-10
   curves.append(dict(hopping=t0,electric=eps,magnetic=K,time=tm,site_probability=px.tolist(),flux_probability=ph.tolist(),site_flux_mutual_information_nats=mi,electric_expectation=float(np.vdot(z,E@z).real),energy_residual=err))
 return dict(d=d,ambient_dimension=len(basis),physical_Gauss_dimension=n,flux_class_spectra=eiggroups,curves=curves)
def isolated():
 basis,ii,V,H,EE,B=setup(3,1);dims={str(c):0 for c in CT};lab=[]
 for u in V.T:
  j=int(np.flatnonzero(abs(u)>1e-12)[0]);x,h,*_=basis[j];c=cycles(h);dims[str(c)]+=1;lab.append(c)
 assert dims[str((1,1,1,1))]==dims[str((2,2))]==dims[str((4,))]==0
 # conjugacy classes with fixed directions: transposition and 3-cycle only
 assert dims[str((1,1,2))]==dims[str((1,3))]==3
 assert np.linalg.norm(B-np.eye(len(H)))<1e-12
 # Exact combinatorial overlap: n_t=(++--)/2 on moved pair, n_c is
 # -3 at fixed vertex and +1 elsewhere divided by 2 sqrt3.
 # For tau sharing a vertex with t, c=tau*t has fixed vertex outside t,
 # giving integer dot numerator4. Every original link re-gauge fixes that vertex.
 count=0
 for t in TAU:
  for u in TAU:
   c=mul(u,t)
   if cycles(c)!=(1,3):continue
   fixed=next(i for i in range(4) if c[i]==i)
   vt=np.array([1 if t[i]!=i else -1 for i in range(4)])
   vc=np.array([-3 if i==fixed else 1 for i in range(4)])
   assert vt@vc==4 and u[fixed]==fixed
   count+=1
 assert count==24
 J3=np.ones((3,3))-np.eye(3);E2=np.array([[1,-1/3],[-1/3,1]])
 assert np.linalg.norm(H+np.kron(J3,np.eye(2)))<1e-12
 assert all(np.linalg.norm(A-np.kron(np.eye(3),E2))<1e-12 for A in EE)
 # Compare neutral vacuum on the same quantum gauge lattice, t=0.
 bn,inn,Vn,Hn,En,Bn=setup(1,1)
 E=sum(EE);EG=sum(En);out=[]
 for t,eps,K in [(.8,.7,.4),(.8,.7,1.5),(.8,.2,2.),(1.6,.2,2.)]:
  vals,U=eigh(2*np.eye(len(H))+t*H+eps*E+K*B)
  # vacuum neutral gauge ground energy (mobile site degenerate spectator at t=0)
  Eg=np.linalg.eigvalsh(eps*EG+K*Bn)[0]
  neutral_gap=2-2*t;charged_gap=float(vals[0]-Eg)
  difference=charged_gap-neutral_gap
  assert abs(difference-(K+2*eps-Eg))<1e-10
  assert difference>=max((math.sqrt(3)-1)*eps,K-eps)-1e-10
  q=V@U[:,0];ph=[sum(float(abs(a)**2) for a,(_,h,*_) in zip(q,basis) if cycles(h)==c) for c in CT]
  out.append(dict(hopping=t,electric=eps,magnetic=K,gauge_vacuum_energy=float(Eg),neutral_gap=neutral_gap,isolated_screened_triplet_gap=charged_gap,gauge_dressing_mass_shift=difference,rigorous_mass_shift_lower_bound=max((math.sqrt(3)-1)*eps,K-eps),exact_mass_shift_formula_residual=abs(difference-(K+2*eps-Eg)),ground_flux_distribution=ph))
 return dict(physical_Gauss_dim=len(H),flux_dimensions=dims,screening_overlap_paths=count,exact_electric_block_eigenvalues=["2/3","4/3"],exact_total_electric_min=2,grounds=out)
if __name__=='__main__':
 out=isolated();print(json.dumps(out,indent=2));open('isolated.json','w').write(json.dumps(out,indent=2)+'\n')
