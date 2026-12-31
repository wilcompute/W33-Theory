"""Projected mirror atom embedded in a full normal Wilson chain: exact gap theorem controls."""
import numpy as np,itertools as it,json
from scipy.sparse import csr_matrix,eye,diags,kron
from scipy.linalg import eigh
N=10;n=1<<N;q0=(-9,-5,-1,7,8);q=np.repeat(q0,2)
def make(j,N):
 n=1<<N;cols=[x for x in range(n) if x>>j&1];rows=[x^(1<<j) for x in cols]
 return csr_matrix(([(-1)**((x&((1<<j)-1)).bit_count()) for x in cols],(rows,cols)),shape=(n,n),dtype=float)
c=[make(j,N) for j in range(N)];d=[x.T for x in c];I=eye(n,format='csr')
p=[d[2*i]@d[2*i+1] for i in range(5)]
B=lambda i,j:d[2*i]@d[2*j+1]-d[2*i+1]@d[2*j]
F=lambda i,j:d[2*i]@c[2*j]+d[2*i+1]@c[2*j+1]
T=[B(0,1)@p[3],p[4]@F(0,3),B(0,3)@p[2].T,B(0,2)@p[1].T,B(1,3)@p[2]]
E=[x+x.T for x in T];H4=-sum(E[1:],E[0]);n4=d[8]@c[8]+d[9]@c[9]-I;H6=n4@E[0]
charge=np.array([sum(q[j] for j in range(N) if x>>j&1) for x in range(n)]);Q=diags(charge.astype(float))
Splus=sum((d[2*i]@c[2*i+1] for i in range(5)),csr_matrix((n,n)))
Sz=np.array([sum((1 if j%2==0 else -1)/2 for j in range(N) if x>>j&1) for x in range(n)])
S2=Splus.T@Splus+diags(Sz*(Sz+1));par=diags([float((-1)**i.bit_count()) for i in range(n)])
H=H4+H6/2+40*(Q@Q+S2)
neutral=np.where(charge==0)[0];w,u=eigh(H[neutral,:][:,neutral].toarray());E0=float(w[0]);gap=float(w[1]-w[0]);psi=np.zeros(n);psi[neutral]=u[:,0]
gaplo=1010/1081;assert gap>gaplo and abs(E0+2.521459251)<1e-8
J=1.;g=1.;sx=np.array([[0,1],[1,0]]);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1])
controls=[]
for L in [1,2,3,4,6,8,12,16,32]:
 for k in [(0.,0.,0.),(.02,.01,.015),(.04,0,0),(.05,.02,.01)]:
  k=np.array(k);M=float(np.sum(1-np.cos(k)));sv=np.sin(k);s=float(np.linalg.norm(sv));D=sum((a*b for a,b in zip(sv,[sx,sy,sz])),np.zeros((2,2),complex))
  Tmat=np.zeros((L-1,L))
  for j in range(L-1):Tmat[j,j]=-M;Tmat[j,j+1]=J
  z=(M/J)**np.arange(L);z/=np.linalg.norm(z)
  assert np.linalg.norm(Tmat@z)<1e-14
  normal=np.block([[np.kron(np.eye(L),D),np.kron(Tmat.T,np.eye(2))],[np.kron(Tmat,np.eye(2)),-np.kron(np.eye(L-1),D)]])
  U=np.vstack([np.kron(z[:,None],np.eye(2)),np.zeros((2*(L-1),2))])
  assert np.max(abs(normal@U-U@D))<2e-14
  ew=np.linalg.eigvalsh(normal);target=np.sort(np.r_[-s,s, *[[-np.sqrt(x*x+s*s)]*2+[np.sqrt(x*x+s*s)]*2 for x in np.linalg.svd(Tmat,compute_uv=False)]] if L>1 else [-s,s])
  assert np.max(abs(ew-target))<2e-14
  if L>1:assert np.linalg.svd(Tmat,compute_uv=False).min()>=J-abs(M)-1e-14
  v=abs(M*z[-1]);eta=abs(M)*np.sqrt(max(0.,1-z[-1]**2))
  Delta=min(J-abs(M),g*gaplo-5*s)-20*eta;delta=Delta-10*s;nu=10*v
  assert delta>2*nu
  correction=nu**2/(delta-nu);leak=nu/(delta-nu)
  # Full SSH normal comparator at M=0: removing only B_last leaves one exact zero;
  # removing both projected halves of last layer leaves physical and relocated zeros.
  if M==0 and L>1:
   full=np.zeros((2*L,2*L))
   for j in range(L-1):full[j+1,L+j]=full[L+j,j+1]=J
   ponly=np.delete(np.delete(full,2*L-1,axis=0),2*L-1,axis=1)
   last=[L-1,2*L-1];whole=np.delete(np.delete(full,last,axis=0),last,axis=1)
   assert np.sum(abs(np.linalg.eigvalsh(ponly))<1e-14)==1
   assert np.sum(abs(np.linalg.eigvalsh(whole))<1e-14)==2
  controls.append(dict(L=L,k=k.tolist(),M=M,s=s,v=v,bulk_bond=eta,bath_gap_lb=Delta,band_gap_lb=delta-2*nu,energy_shift_ub=correction,leakage_amplitude_ub=leak))
# Fully interacting finite boundary test: atom+one complete spinful exterior flavor (4096 states).
# Bath alone exact, actual CAR hopping. This is the two-channel subcase of L=1.
# Restrict total conserved charge to all sectors containing an unperturbed physical occupation.
phys=[make(j,2) for j in range(2)];I4=eye(4,format='csr')
V=[]
for j in range(2):
 # exterior annihilators = parity(atom) tensor a; atom annihilator = c tensor I
 A=kron(par,phys[j],format='csr'); C=kron(c[4+j],I4,format='csr');x=C.T@A;V.append(x+x.T)
Hop=V[0]+V[1];base=kron(H,I4,format='csr');fullQ=np.repeat(charge,4)+np.tile(np.array([0,q[4],q[4],2*q[4]]),n)
fp=np.kron(psi[:,None],np.eye(4));mops=[kron(c[4+j],I4,format='csr') for j in range(2)]
# exact second-order shifts from atom Lehmann
coeff=[]
for j in [4,5]:
 a=d[j]@psi;b=c[j]@psi;i=np.where(charge==q[j])[0];k=np.where(charge==-q[j])[0]
 rp=float(a[i]@np.linalg.solve(H[i,:][:,i].toarray()-E0*np.eye(len(i)),a[i]));rm=float(b[k]@np.linalg.solve(H[k,:][:,k].toarray()-E0*np.eye(len(k)),b[k]))
 coeff.append((rp,rm))
ed=[]
for t in [.001,.005,.02,.05]:
 full=base+t*Hop;low=[]
 for qq,num in [(0,1),(int(q[4]),2),(2*int(q[4]),1)]:
  idx=np.where(fullQ==qq)[0];w,u=eigh(full[idx,:][:,idx].toarray(),subset_by_index=[0,num-1])
  for j,e in enumerate(w):
   a=np.zeros(4*n);a[idx]=u[:,j];low.append((float(e),a))
 low.sort(key=lambda x:x[0]);eigen=np.array([x[0] for x in low]);U=np.column_stack([x[1] for x in low])
 # PVP=0, separation Delta=gaplo. Norm ν<=2t for two channels.
 nu=2*t;delta=gaplo;kb=nu**2/(delta-nu);eps=nu/(delta-nu)
 assert eigen.max()<=E0+1e-9 and eigen.min()>=E0-kb-1e-9
 leaks=np.sqrt(np.maximum(0.,1-np.sum(abs(fp.T@U)**2,axis=0)));assert leaks.max()<=eps+1e-8
 weight=max(np.max(abs(U.T@(O@U))) for O in mops);assert weight<=2*eps+eps*eps+1e-8
 pred=sorted([-t*t*sum(coeff[j][0] if x>>j&1 else coeff[j][1] for j in range(2)) for x in range(4)])
 ed.append(dict(t=t,energies_relative=(eigen-E0).tolist(),second_order_pred=pred,max_second_order_error=float(np.max(abs(eigen-E0-pred))),leakage_max=float(leaks.max()),leakage_bound=eps,mirror_transition_max=float(weight)))
print(json.dumps(dict(atom_E0=E0,atom_gap=gap,atom_gap_rational_lower=gaplo,normal_chain_cases=controls,finite_interacting_boundary_controls=ed,physical_band_dimension=1024),indent=2))
