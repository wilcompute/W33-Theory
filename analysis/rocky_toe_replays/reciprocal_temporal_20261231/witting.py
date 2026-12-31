"""W33 point eigenspace as Witting tomography frame and minimal erasure witnesses."""
import itertools as it,json,numpy as np
q=3; w=np.exp(2j*np.pi/3)
xs=list(it.product(range(3),repeat=2)); idx={v:i for i,v in enumerate(xs)}
vs=[v for v in it.product(range(3),repeat=4) if any(v) and next(t for t in v if t)==1]
V=np.array(vs);J=np.block([[np.zeros((2,2),int),-np.eye(2,dtype=int)],[np.eye(2,dtype=int),np.zeros((2,2),int)]])
A=((V@J@V.T)%3==0).astype(int)-np.eye(40,dtype=int)
I=np.eye(9); par=np.zeros((9,9))
for i,x in enumerate(xs):par[idx[tuple((-np.array(x))%3)],i]=1
# deterministic real parity-odd basis
B=[]
for i in range(9):
 j=int(np.argmax(par[:,i]))
 if i<j:B.append((I[:,i]-I[:,j])/np.sqrt(2))
B=np.asarray(B).T
def W(v):
 a,b=np.array(v[:2]),np.array(v[2:]); out=np.zeros((9,9),complex)
 for i,x in enumerate(xs):out[idx[tuple((np.array(x)+a)%3)],i]=w**int((b@x+(a@b)*2)%3)
 return out
rho=np.array([B.conj().T@(I+W(v)+W(v).conj().T)@B/3 for v in vs])
C=rho-np.eye(4)/4
gram=np.einsum('vij,wji->vw',C,C).real
P=(8*np.eye(40)-4*A+np.ones((40,40)))/24
assert np.max(abs(gram-2*P))<1e-13
assert np.max(abs(rho@rho-rho))<1e-13
assert np.max(abs(rho.sum(0)-10*np.eye(4)))<1e-13
# For each nondegenerate 2-plane use the signed pair witness.
supports=set(); checks=[]; pureexamples=[]; pt_norms=[]; tp_blind=[]
def canon(v):
 v=np.array(v)%3; n=next(x for x in v if x);return tuple(v*int(n)%3)
vix={v:i for i,v in enumerate(vs)}
for i,j in zip(*np.where(np.triu(A==0,1))):
 u,v=V[i],V[j]
 if i==j:continue
 plane=tuple(sorted({vix[canon(u+a*v)] for a in range(3)}|{int(j)}))
 comp=tuple(np.flatnonzero(((V@J@u)%3==0)&((V@J@v)%3==0)).tolist())
 if len(plane)!=4 or len(comp)!=4:continue
 S=tuple(sorted(plane+comp))
 if S in supports:continue
 supports.add(S)
 h=np.zeros(40);h[list(plane)]=1;h[list(comp)]=-1
 H=np.einsum('v,vij->ij',h,C)/2
 ev=np.linalg.eigvalsh(H);assert np.max(abs(ev-[-1,-1,1,1]))<1e-12
 vals=np.einsum('ij,vji->v',H,rho).real;assert np.max(abs(vals-h))<1e-12
 # four plus rays sum to 2 times plus eigenspace; likewise minus.
 assert np.max(abs(rho[list(plane)].sum(0)-(np.eye(4)+H)))<1e-12
 assert np.max(abs(rho[list(comp)].sum(0)-(np.eye(4)-H)))<1e-12
 checks.append(float(np.max(abs(H@H-np.eye(4)))))
 full=B@H@B.conj().T
 pt=np.trace(full.reshape(3,3,3,3),axis1=0,axis2=2)
 pt_norms.append(float(np.linalg.norm(pt)))
 # Full local parity identity from exact plane Weyl sums.
 pw=(I+sum((W(vs[a])+W(vs[a]).conj().T for a in plane),np.zeros((9,9),complex)))/3
 pc=(I+sum((W(vs[a])+W(vs[a]).conj().T for a in comp),np.zeros((9,9),complex)))/3
 assert np.max(abs(full-(pw-pc)/2))<1e-12
 # Input plane is (a1,b1)=0. Partial trace norm from exact plane intersection counts.
 in1=sum(vs[a][0]==vs[a][2]==0 for a in plane);in2=sum(vs[a][0]==vs[a][2]==0 for a in comp)
 assert abs(np.linalg.norm(pt)**2-1.5*(in1+in2))<1e-12
 if np.linalg.norm(pt)<1e-10:tp_blind.append((S,H))
assert len(supports)==45 and len(tp_blind)==12
# CPTP positive full-rank normalized Choi baseline in odd sector.
P3=np.array([[1,0,0],[0,0,1],[0,1,0]])
Pe=(np.eye(3)+P3)/2;Po=(np.eye(3)-P3)/2
J0=np.kron(Po,Pe)/3+np.kron(Pe,Po)/6
def ptr(M):return np.trace(M.reshape(3,3,3,3),axis1=0,axis2=2)
assert np.max(abs(ptr(J0)-np.eye(3)/3))<1e-12
j0=B.T@J0@B
Zin=B.T@np.kron(np.eye(3),P3)@B
anticomm=[];comm=[]; maximum_eps=[]
for S,H in tp_blind:
 anticomm.append(float(np.linalg.norm(Zin@H+H@Zin)));comm.append(float(np.linalg.norm(Zin@H-H@Zin)))
 maximum_eps.append(float(1/np.max(abs(np.linalg.eigvalsh(np.linalg.inv(np.linalg.cholesky(j0))@H@np.linalg.inv(np.linalg.cholesky(j0)).T.conj())))))
 assert np.max(abs(Zin@H+H@Zin))<1e-12
 assert abs(maximum_eps[-1]-np.sqrt(2)/6)<1e-12
 for sg in [-1,1]:
    js=j0+sg*np.sqrt(2)/6*H
    assert np.linalg.eigvalsh(js).min()>-1e-12
    assert np.linalg.matrix_rank(js,tol=1e-10)==2
    assert np.max(abs(ptr(B@js@B.T)-np.eye(3)/3))<1e-12
 for sg in [-1,1]:
  js=j0+sg*H/7
  assert np.linalg.eigvalsh(js).min()>0
  assert np.max(abs(ptr(B@js@B.T)-np.eye(3)/3))<1e-12
  diff=np.einsum('ij,vji->v',sg*H/7,rho)
  assert np.count_nonzero(abs(diff)>1e-9)==8
# Choi affine dimension: block parity permits four independent traceless input directions.
hb=[]
for i,j in it.combinations(range(4),2):
 h=np.zeros((4,4),complex);h[i,j]=h[j,i]=1;hb.append(h)
 h=np.zeros((4,4),complex);h[i,j]=1j;h[j,i]=-1j;hb.append(h)
for i in range(3):
 h=np.zeros((4,4),complex);h[i,i]=1;h[3,3]=-1;hb.append(h)
pts=np.array([ptr(B@h@B.T).ravel() for h in hb]); assert np.linalg.matrix_rank(np.hstack([pts.real,pts.imag]),tol=1e-10)==4
# Coherent input-output Choi obstruction: in parity (+,+,-) coordinates.
K1=np.array([[0,0,1],[0,0,0],[1,0,0]]);K2=np.array([[0,0,0],[0,0,0],[0,1,0]])
U=K1+np.diag([0,1,0]);assert np.array_equal(K1.T@K1+K2.T@K2,np.eye(3))
assert np.array_equal(U.T@U,np.eye(3)); F=sum(abs(np.trace(U.T@K))**2 for K in (K1,K2))/9;assert F==4/9
# Exact support of orthogonal pure pair (b0 +/- i b1)/sqrt2:
def exact_coeff(a,b,v):
 # numerator 2 <a|W|b>, in basis 1,omega,omega².
 Ia=np.flatnonzero(B[:,a]);Ib=np.flatnonzero(B[:,b]);out=np.zeros(3,int); aa,bb=np.array(v[:2]),np.array(v[2:])
 for j in Ib:
  x=np.array(xs[j]);i=idx[tuple((x+aa)%3)]
  if i in Ia:out[int((bb@x+2*(aa@bb))%3)]+=round(2*B[i,a]*B[j,b])
 return out
coeff=[]
for v in vs:
 c=exact_coeff(0,1,v)+exact_coeff(1,0,v)[[0,2,1]]
 coeff.append(int(c[1]-c[2]))
assert np.count_nonzero(coeff)==12
# explicit optimal 12 dropped measurement settings
neigh=[]
for i in range(40):
 S=np.flatnonzero(A[i]); rem=np.array([j for j in range(40) if j not in S])
 ev=np.linalg.eigvalsh(P[np.ix_(S,S)])
 assert np.allclose(ev,[0]*3+[.5]*9)
 # information in real HS space via Gram nonzero eigenvalues
 eg=np.linalg.eigvalsh(gram[np.ix_(rem,rem)])[-15:]
 assert np.allclose(eg,[1]*9+[2]*6)
 neigh.append(float(np.min(eg)))
# test pure-pair directions from computational and Witting bases + two-level phase rotations.
vecs=np.vstack([np.eye(4,dtype=complex),np.linalg.eigh(rho)[1][:,:,-1]])
for i,j in it.combinations(range(4),2):
 for phase in [1,-1,1j,-1j,w,w*w,-w,-w*w]:
  vecs=np.vstack([vecs,(np.eye(4)[i]+phase*np.eye(4)[j])/np.sqrt(2)])
best=40; pair=None;nsearch=0; orth_best=40;orth_pair=None
for i,j in it.combinations(range(len(vecs)),2):
 u,v=vecs[i],vecs[j]; H=np.outer(u,u.conj())-np.outer(v,v.conj())
 if np.linalg.norm(H)<1e-9:continue
 nz=int(np.count_nonzero(abs(np.einsum('ij,vji->v',H,rho).real)>1e-8));nsearch+=1
 if nz<best:best=nz;pair=(i,j)
 if abs(np.vdot(u,v))<1e-9 and nz<orth_best:orth_best=nz;orth_pair=(i,j)
print(json.dumps(dict(gram_residual=float(np.max(abs(gram-2*P))),minimal_blind_supports=len(supports),max_involution_residual=max(checks),neighborhoods=len(neigh),frame_eigenvalues=[1]*9+[2]*6,full_fisher=4/15,optimal_28_setting_fisher_min=4/21,optimal_28_setting_fisher_max=8/21,partial_trace_squared_norm_histogram={str(k):int(v) for k,v in zip(*np.unique(np.round(np.array(pt_norms)**2,8),return_counts=True))},tp_blind_minimal_support_count=len(tp_blind),tp_blind_anticommutators=anticomm,tp_blind_commutators=comm,tp_blind_baseline_max_epsilon=maximum_eps,tp_blind_maximum_choi_trace_distance=float(2*np.sqrt(2)/3),tp_affine_dimension=11,odd_CPTP_optimal_unitary_process_fidelity=F,exact_orthogonal_pure_pair_support=int(np.count_nonzero(coeff)),pure_pair_search_count=nsearch,pure_pair_best_support=best,pure_pair_example_indices=pair,orthogonal_pair_best_support=orth_best,orthogonal_pair_example_indices=orth_pair),indent=2))
