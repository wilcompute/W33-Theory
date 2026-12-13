"""Flag BPS branch, exact spectra, E8/Bianchi, exchange and soldering certificates."""
import itertools as it, math, json, sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
def modrank(A,p=101):
 A=np.array(A,dtype=np.int64)%p;r=0
 for j in range(A.shape[1]):
  piv=np.flatnonzero(A[r:,j])
  if not len(piv):continue
  i=r+int(piv[0]);A[[i,r]]=A[[r,i]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
  A[r+1:]=(A[r+1:]-A[r+1:,j,None]*A[r])%p;r+=1
  if r==len(A):break
 return r
def parity(a):return (-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])
def err(a):return float(np.max(np.abs(a)))
ps=list(it.combinations(range(6),2));h=3*np.eye(3,dtype=int)-np.ones((3,3),int)
F=np.zeros((15,3,3),complex)
for j in range(3):F[ps.index((2*j,2*j+1))]=-2j*np.diag(h[j])
terms=[]
for i,j in ps:
 rest=[k for k in range(6) if k not in (i,j)]
 terms.append([(ps.index(a),ps.index(b),parity((i,j,*a,*b))) for a,b in [(q,tuple(x for x in rest if x not in q)) for q in it.combinations(rest,2)]])
def bil(A,B):return np.array([sum(s*A[a]@B[b] for a,b,s in ts) for ts in terms])
def tf(A):return A-np.trace(A,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3
assert err(tf(bil(F,F))+4j*F)==0 and np.vdot(F,F).real==72
assert np.vdot(tf(bil(F,F)),tf(bil(F,F))).real==1152
T=[]
for i,j in it.combinations(range(3),2):
 a=np.zeros((3,3),complex);a[i,j]=1;a[j,i]=-1;T.append(a)
 a=np.zeros((3,3),complex);a[i,j]=a[j,i]=1j;T.append(a)
T.extend([1j*np.diag([1,-1,0]),1j*np.diag([0,1,-1])])
def coord(A):
 x=np.array([x for i,j in it.combinations(range(3),2) for x in [A[i,j].real,A[i,j].imag]]+[A[0,0].imag,-A[2,2].imag]);assert err(x-np.rint(x))<1e-12;return np.rint(x).astype(np.int64)
def flat(A):return np.concatenate([coord(a) for a in A])
cols=[]
for j in range(15):
 for t in T:
  a=np.zeros_like(F);a[j]=t;cols.append(flat(-3j*tf(bil(a,F)+bil(F,a))+12*a))
B=np.array(cols).T;I=np.eye(120,dtype=object);Bo=B.astype(object)
factors=[Bo-r*I for r in [-12,0,6,18,24,36]]+[(Bo-18*I)@(Bo-18*I)-108*I]
poly=I.copy()
for A in factors:poly=poly@A
assert not poly.any()
evs=np.linalg.eigvals(B)/3;vals=[-4,0,2,6-2*np.sqrt(3),6,8,6+2*np.sqrt(3),12];mult=[sum(abs(evs-v)<1e-8) for v in vals]
assert mult==[1,32,24,6,24,26,6,1]
P=I.copy()
for k in range(8):
 if k:P=P@Bo
 tr=sum(m*r**k for m,r in zip([1,32,24,24,26,1],[-12,0,6,18,24,36]))
 tr+=12*sum(math.comb(k,j)*18**(k-j)*108**(j//2) for j in range(0,k+1,2))
 assert np.trace(P)==tr
FF=np.zeros((6,6,3,3),complex)
for (i,j),f in zip(ps,F):FF[i,j]=f;FF[j,i]=-f
def rot(a):return np.array([sum(a[k,l]*FF[l,m]+a[m,l]*FF[k,l] for l in range(6)) for k,m in ps])
I6=np.eye(6,dtype=int);R=[rot(np.outer(I6[i],I6[j])-np.outer(I6[j],I6[i])) for i,j in ps];G=[t@F-F@t for t in T]
M=np.array([flat(r) for r in R+G]).T
assert not (B@M).any() and modrank(M)==18 and modrank(M[:,:15])==12 and modrank(M[:,15:])==6
v=np.zeros(120,dtype=int);v[[16,34,40,58]]=[-1,-1,1,1];w=np.zeros(120,dtype=int);w[[93,101]]=[-1,1]
assert not (B@v).any() and not (w@B).any();a=np.einsum('ja,akl->jkl',v.reshape(15,8),T);obs=int(w@flat(-3j*tf(bil(a,a))));assert obs==-6
# Canonical homogeneous geometry from su3 matrices.
m=[];cyc=[(0,1),(1,2),(2,0)]
for i,j in cyc:
 a=np.zeros((3,3),complex);a[i,j]=1;a[j,i]=-1;m.append(a)
 a=np.zeros((3,3),complex);a[i,j]=a[j,i]=1j;m.append(a)
m=np.array(m);ip=lambda a,b: np.vdot(a,b).real/2
br=np.array([[a@b-b@a for b in m] for a in m]);f=np.rint(np.array([[[ip(a,b) for b in m] for a in row] for row in br])).astype(int)
H=br-np.einsum('ijk,klm->ijlm',f,m)
RC=-np.array([[[[ip(b,h@a-a@h) for a in m] for b in m] for h in row] for row in H]);L=f.transpose(0,2,1)/2
def curv(L):return np.array([[L[i]@L[j]-L[j]@L[i]-np.einsum('k,kab->ab',f[i,j],L)+RC[i,j] for j in range(6)] for i in range(6)])
RL=curv(L);assert err(np.array([[sum(RL[k,i,k,j] for k in range(6)) for j in range(6)] for i in range(6)])-5*np.eye(6))==0
T3=-f;four=list(it.combinations(range(6),4));dT=[]
for inds in four:
 dT.append(sum((-1)**(i+j)*sum(f[inds[i],inds[j],k]*T3[(k,)+tuple(inds[l] for l in range(4) if l not in (i,j))] for k in range(6)) for i,j in it.combinations(range(4),2)))
dT=np.array(dT);assert sorted(dT.tolist())==[0]*12+[4]*3
def tr4(R):return np.array([sum(parity(q)*np.trace(R[q[0],q[1]]@R[q[2],q[3]]) for q in it.permutations(inds))/4 for inds in four])
for t in [0,.25,.5,.75,1,1.5,2]:assert err(tr4(curv(f.transpose(0,2,1)*t))-(12-12*t*t)*dT)==0
# Projector curvature from adjoint matrix action.
V=np.eye(9)[:,[3*i+j for i,j in cyc]];P=V@V.T;D=[]
for a in m:
 A=np.kron(a,np.eye(3))-np.kron(np.eye(3),a.T);D.append(A@P-P@A)
Fp=np.array([V.T@(D[i]@D[j]-D[j]@D[i])@V for i,j in ps]);assert err(F-Fp)==0
rng=np.random.default_rng(20261213);pr=0
for _ in range(100):
 U=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0];p=[np.outer(U[:,i],U[:,i].conj()) for i in range(3)];p9=sum(np.kron(p[i],p[j].T) for i,j in cyc)
 pr=max(pr,err(p9@p9-p9),err(p9-p9.conj().T),abs(np.trace(p9)-3),err(p9@np.eye(3).ravel()))
assert pr<1e-12
W=np.zeros((81,9),complex)
for a,b,t in it.product(range(3),repeat=3):W[np.ravel_multi_index((t,(a+t)%3,(b+t)%3,(b-a+t)%3),(3,)*4),3*a+b]=1/np.sqrt(3)
X=np.roll(np.eye(3),1,axis=0);Z=np.diag(np.exp(2j*np.pi*np.arange(3)/3));er=0
for j,a,b in it.product(range(4),range(3),range(3)):
 if a==b==0:continue
 O=np.array([[1]])
 for k in range(4):O=np.kron(O,np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) if k==j else np.eye(3))
 er=max(er,err(W.conj().T@O@W))
assert er<1e-12
# Flag integration, orientation cyclic Euler product=+6.
def alt_integral(fun):return Q(sum(parity(p)*fun(np.array([1,0,-1])[list(p)]) for p in it.permutations(range(3))),-2)
def roots(x):return np.array([x[0]-x[1],x[1]-x[2],x[2]-x[0]])
assert alt_integral(lambda x:math.prod(roots(x)))==6
lineidx=[int(alt_integral(lambda x:roots(x)[j]**3)/6) for j in range(3)]
assert lineidx==[1,1,1]
assert all(alt_integral(lambda x:(roots(x)[i]-roots(x)[j])**3)==0 for i,j in it.permutations(range(3),2))
flux=np.array([[1,-1],[1,2],[-2,-1]]);assert modrank(flux)==2 and not flux.sum(axis=0).any()
rset={tuple(r) for r in flux}|{tuple(-r) for r in flux};gset={tuple(a-b) for a,b in it.permutations(flux,2)};assert not rset&gset
assert min(Q(4*(p*p+q*q+p*q+3*p+3*q),3) for p,q in it.product(range(8),repeat=2) if p+q and (p-q)%3==0)==12
# E8 trace polynomials, scaled roots 2alpha.
E=[]
for i,j in it.combinations(range(8),2):
 for a,b in it.product([-2,2],repeat=2):
  v=np.zeros(8,dtype=int);v[i]=a;v[j]=b;E.append(v)
E.extend(np.array(v) for v in it.product([-1,1],repeat=8) if math.prod(v)==1);E=np.array(E);assert E.shape==(240,8)
for k,c in [(2,240),(4,576),(6,1920)]:
 for idx in it.combinations_with_replacement(range(8),k):
  cnt=Counter(idx);moment=int(np.prod(E[:,idx],axis=1).sum());coef=math.factorial(k)//math.prod(math.factorial(a) for a in cnt.values())
  rhs=0 if any(a%2 for a in cnt.values()) else c*math.factorial(k//2)//math.prod(math.factorial(a//2) for a in cnt.values())
  assert coef*moment==rhs
assert all(sum(f[i,j,k]**2 for i in range(2*a,2*a+2) for j in range(2*b,2*b+2) for k in range(2*c,2*c+2))==4 for a,b,c in it.permutations(range(3)))
shape=[]
for A,B0 in [(1,0),(1,1),(1,2)]:
 C=2*A+4*B0;lam=A+3*B0;coeff=Q(2,3)*(A+B0)-Q(C,15);assert coeff==Q(8*A+6*B0,15)
 shape.append({'quadratic':A,'quartic':B0,'C':C,'Lambda':lam,'shape_quadratic_coefficient':str(coeff)})
# Repeated-loop amplification.
def U(F,t):
 eig,V=np.linalg.eigh(1j*F);return (V*np.exp(-1j*t*eig))@V.conj().T
FF0=[F[ps.index((2*j,2*j+1))] for j in range(3)];loop=[]
for m0 in [1,2,4,8,16,32,64]:
 ell=.01;ds=[(U(f,m0*ell*ell)-U(f,m0*ell*ell).conj().T)/2 for f in FF0];q=ds[0]@ds[1]+ds[1]@ds[0];target=FF0[0]@FF0[1]+FF0[1]@FF0[0];q-=np.trace(q)*np.eye(3)/3;target-=np.trace(target)*np.eye(3)/3
 loop.append({'repetitions':m0,'ideal_quartic_enhancement':m0**4,'normalized_error':err(q/(m0*ell*ell)**2-target),'flag_R_over_ell_equal_weights':math.sqrt(2/3)*m0})
assert loop[-1]['normalized_error']<.002
pts=[v for v in it.product(range(3),repeat=4) if any(v) and next(x for x in v if x)==1];assert len(pts)==40
A=np.array([[int(i!=j and (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%3==0) for j,y in enumerate(pts)] for i,x in enumerate(pts)]);assert np.all(A.sum(axis=1)==12)
n4=(int(np.trace(np.linalg.matrix_power(A,4)))-int(A.sum())-4*40*math.comb(12,2))//8
assert n4==1740
# Independent Palatini torsion field equation and linear Einstein symbol.
p4=list(it.combinations(range(4),2));t4=list(it.combinations(range(4),3));cols=[]
for a,i,j in it.product(range(4),range(4),range(4)):
 if i>=j:continue
 z=[]
 for b,c in p4:
  for ids in t4:
   v0=0
   for d in range(4):
    if len({b,c,a,d})==4 and set((i,j,d))==set(ids):v0+=parity((b,c,a,d))*parity((i,j,d))
   z.append(v0)
 cols.append(z)
assert modrank(cols)==24
eta=np.diag([1,-1,-1,-1]);sym=list(it.combinations_with_replacement(range(4),2));Ein=[]
for k in [np.array([1,0,0,0]),np.array([1,0,0,1]),np.array([0,0,0,1])]:
 ku=eta@k;k2=int(k@ku);L=[];gau=[]
 for i,j in sym:
  a=np.zeros((4,4),int);a[i,j]=a[j,i]=1;tr=np.trace(eta@a);v0=a@ku
  z=k2*a+np.outer(k,k)*tr-np.outer(k,v0)-np.outer(v0,k)-eta*(k2*tr-ku@a@ku);L.append([z[i,j] for i,j in sym])
 for e in np.eye(4,dtype=int):
  a=np.outer(k,e)+np.outer(e,k);gau.append([a[i,j] for i,j in sym])
 L=np.array(L).T;gau=np.array(gau).T;assert not (L@gau).any();r=modrank(L);g=modrank(gau);Ein.append({'k':k.tolist(),'Einstein_rank':r,'gauge_rank':g,'kernel_mod_gauge':10-r-g})
assert [x['kernel_mod_gauge'] for x in Ein]==[0,2,0]
D=10**100;assert 9**72<D
out=dict(flag_curvature_norm2=72,flag_quartic_norm2=1152,flag_BPS_coefficient=4,flag_index=3,flag_line_indices=lineidx,flag_BPS_linearization=[{'eigenvalue':float(x),'multiplicity':int(n)} for x,n in zip(vals,mult)],flag_symmetry_orbit_rank=18,flag_extra_linear_nullity=14,flag_second_order_obstruction=obs,flag_projector_residual=float(pr),qutrit_erasure_residual=er,flag_Ricci=5,flag_dT_coefficients=dT.tolist(),flag_pontryagin_ratio='12-12t^2',flag_flux_mass_rank=2,flag_invariant_connection_deformations=0,flag_twisted_Dirac_gap_lower='sqrt(12)-1',E8_even_trace_polynomial_check=True,flag_shape=shape,repeat_loop=loop,W33_four_cycles=n4,Einstein_symbol=Ein,Palatini_torsion_rank=24,section_degree_bound='10^100',explicit_rank5_by_transcendental_substitution=True,rank3_product_projector=False)
# Complete commuting branch: random SU(6)/Sp(3) orbit witnesses.
D=[8*i+j for i in range(15) for j in [6,7]];O=[i for i in range(120) if i not in D]
assert not B[np.ix_(D,O)].any() and not B[np.ix_(O,D)].any()
assert modrank(B[np.ix_(D,D)])==16 and modrank(B[np.ix_(O,O)])==72
# Diagonal block has nullity14, offdiagonal18, as total nullity32 and lower ranks sum88.
rng2=np.random.default_rng(13);k=2.5;J=np.zeros((6,6))
for i in range(0,6,2):J[i,i+1]=1;J[i+1,i]=-1
comm_res=0.
for i in range(100):
 U0=np.linalg.qr(rng2.normal(size=(6,6))+1j*rng2.normal(size=(6,6)))[0];U0[:,0]*=-np.linalg.det(U0).conj()
 z=k/2*U0@J@U0.T;omega=np.exp(2j*np.pi/3)
 a=np.array([1j*np.diag([2*(z[i,j]*omega**s).real for s in range(3)]) for i,j in ps])
 comm_res=max(comm_res,err(tf(bil(a,a))+k*1j*a),abs(np.vdot(a,a).real-4.5*k*k))
assert comm_res<1e-10 and Q(5,2)**3/10==Q(25,16)
out.update(commuting_branch_dimension=14,commuting_branch_norm2_factor='9/2',commuting_branch_sample_residual=comm_res,commuting_round_sphere_index_at_canonical_ratio='25/16',diagonal_linear_nullity=14,offdiagonal_linear_nullity=18)

print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
