"""Operational TOE: graph spectral decimation, recursive CSS access, modular response, overlap and QCA."""
import itertools as it, math, json, sys
from pathlib import Path
from collections import Counter
import numpy as np
import sympy as s
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
# 1. Exact two-terminal resolvent of W33, and an independent polar geometry control.
def projective(n):
 return [v for v in it.product(range(3),repeat=n) if any(v) and next(x for x in v if x)==1]
P=projective(4)
A=np.array([[int(i!=j and (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%3==0) for j,y in enumerate(P)] for i,x in enumerate(P)])
Q=[v for v in projective(5) if (v[0]*v[1]+v[2]*v[3]+v[4]**2)%3==0]
AQ=np.array([[int(i!=j and (x[0]*y[1]+x[1]*y[0]+x[2]*y[3]+x[3]*y[2]+2*x[4]*y[4])%3==0) for j,y in enumerate(Q)] for i,x in enumerate(Q)])
z=s.symbols('z')
def dec(A,adjacent):
 assert A.shape==(40,40) and np.all(A.sum(1)==12) and np.array_equal(A@A,8*np.eye(40,dtype=int)-2*A+4*np.ones((40,40),int))
 b=next(j for j in range(1,40) if bool(A[0,j])==adjacent);I=[i for i in range(40) if i not in [0,b]];B=A[np.ix_([0,b],I)];C=A[np.ix_(I,I)]
 vs=[s.Matrix(B[0])];M=s.Matrix(C)
 while True:
  w=M*vs[-1];K=s.Matrix.hstack(*vs)
  if K.row_join(w).rank()==K.rank():break
  vs.append(w)
 c=K.gauss_jordan_solve(w)[0];T=s.zeros(len(vs))
 for j in range(len(vs)-1):T[j+1,j]=1
 T[:,-1]=c
 R=K*(12*z*s.eye(len(vs))-T).inv()[:,0]
 f=s.factor((s.Matrix(B[0]).T*R)[0]);g=s.factor((s.Matrix(B[1]).T*R)[0]+int(adjacent));phi=s.factor((12*z-f)/g)
 assert len(vs)==3
 return f,g,phi,C,b
decim=[]
for adj in [False,True]:
 f,g,phi,C,b=dec(A,adj);assert (f,g,phi)==dec(AQ,adj)[:3]
 target=36*z*z-30*z-5
 assert s.factor(phi-(target/(3*z-2) if adj else target))==0
 scale=int(s.diff(phi,z).subs(z,1));assert scale==(39 if adj else 42)
 R=1/g.subs(z,1);assert R==s.Rational(scale,240)
 pole=float(np.linalg.eigvalsh(C)[-1]/12)
 decim.append(dict(adjacent=adj,f=str(f),g=str(g),phi=str(phi),time_scale=scale,resistance=str(R),spectral_dimension=2*math.log(240)/math.log(scale),interior_top_z=pole))
# Build second refinement of nonadjacent W33 and test low eigenvalues by exact extension plus sparse solver.
f,g,phi,C,b=dec(A,False)
term=[0,b];inside=[i for i in range(40) if i not in term];old_edges=list(zip(*np.where(np.triu(A,1))))
new_edges=[];nv=40
for i,j in old_edges:
 mp={0:int(i),b:int(j),**{v:nv+k for k,v in enumerate(inside)}};nv+=38
 new_edges.extend((mp[u],mp[v]) for u,v in old_edges)
assert nv==9160 and len(new_edges)==57600
rr=np.array(new_edges).T;G=coo_matrix((np.ones(2*len(new_edges)),(np.r_[rr[0],rr[1]],np.r_[rr[1],rr[0]])),shape=(nv,nv)).tocsr();degree=np.asarray(G.sum(1)).ravel()
L=diags(np.ones(nv))-diags(1/np.sqrt(degree))@G@diags(1/np.sqrt(degree))
inv=lambda l:2*l/(42+math.sqrt(42**2-144*l))
# Correct stable inverse: roots [42-sqrt(1764-144l)]/72 = 2l/(42+sqrt(...)).
gap=inv(10/12);low=eigsh(L,k=4,which='SM',return_eigenvectors=False,tol=1e-10)
assert abs(min(x for x in low if x>1e-8)-gap)<1e-9
for l in [0,10/12,16/12]:
 old_e,old_V=np.linalg.eigh(A/12);v=old_V[:,np.argmin(abs(old_e-(1-l)))];l2=inv(l);Z=1-l2;u=np.zeros(nv);u[:40]=v;B=A[np.ix_(inside,term)]
 R=np.linalg.solve(12*Z*np.eye(38)-C,B)
 for e,(i,j) in enumerate(old_edges):u[40+38*e:40+38*(e+1)]=R@v[[i,j]]
 assert np.max(abs((L@ (np.sqrt(degree)*u))-l2*np.sqrt(degree)*u))<1e-9
# 2. Concatenated protected access; CSS exact Pauli representatives.
W=np.zeros((81,3),complex);Wfull=np.zeros((81,9),complex)
for a,b,t in it.product(range(3),repeat=3):
 Wfull[np.ravel_multi_index((t,(a+t)%3,(b+t)%3,(b-a+t)%3),(3,)*4),3*a+b]=1/np.sqrt(3)
W=Wfull[:,::3]
Xrep=[set(i for i,x in enumerate(v) if x) for v in [(t,(t+1)%3,t,(t-1)%3) for t in range(3)]]
Zrep=[set(i for i,x in enumerate(v) if x) for v in it.product(range(3),repeat=4) if sum(v)%3==0 and (v[1]-v[3])%3==1]
def access(types):
 X={j for j,t in enumerate(types) if t&1};Z={j for j,t in enumerate(types) if t&2}
 return int(any(a<=X for a in Xrep))+2*int(any(a<=Z for a in Zrep))
table=[(t,access(t)) for t in it.product(range(4),repeat=4)]
rec=[]
for n in range(5):
 good=[]
 for E in it.combinations(range(4),n):
  R=tuple(i for i in range(4) if i not in E);Q0=W.reshape((3,)*5).transpose(E+R+(4,)).reshape(3**n,3**(4-n),3)
  T=np.einsum('ari,brj->abij',Q0,Q0.conj());res=np.max(abs(T-np.einsum('ab,ij->abij',np.trace(T,axis1=2,axis2=3)/3,np.eye(3))))
  typ=access(tuple(0 if i in E else 3 for i in range(4)))
  assert (res<1e-10)==(typ==3)
  if typ==3:good.append(list(E))
 rec.append(good)
assert rec[2]==[[0,2]]
def update(p):
 q=np.zeros(4)
 for t,o in table:q[o]+=math.prod(p[i] for i in t)
 return q
def trajectory(e,n=12):
 p=np.array([e,0,0,1-e]);o=[]
 for k in range(n+1):
  o.append([float(x) for x in p]);p=update(p);p/=p.sum()
 return o
traj={str(p):trajectory(p) for p in [.2,.29,.35,.4,.49,.5,.51,.6]}
# Exact marginal recursions: X success 2x^2? enumerate masks, derive polynomial.
x=s.symbols('x')
px=s.expand(sum(x**sum(t)*(1-x)**(4-sum(t)) for t in it.product([0,1],repeat=4) if access(t)&1))
pz=s.expand(sum(x**sum(t)*(1-x)**(4-sum(t)) for t in it.product([0,1],repeat=4) if access(tuple(2*i for i in t))&2))
# Marginal threshold controls joint via union bound.
print('access polynomials',px,pz,flush=True)
# 3. Modular Fisher geometry for the nine logical diagonal probabilities.
points=list(it.product(range(3),repeat=2));dirs=[(1,0),(0,1),(1,1),(1,-1)]
J=[]
for u,v in dirs:J.append(np.array([[int((u*a+v*b)%3==c) for a,b in points] for c in range(3)]))
assert np.array_equal(sum(j.T@j for j in J),3*np.eye(9,dtype=int)+np.ones((9,9),int))
rng=np.random.default_rng(20261213);p=np.ones(9)/9;delta=rng.normal(size=9);delta-=delta.mean()
assert abs(sum(np.sum((j@delta)**2/(j@p)) for j in J)-np.sum(delta**2/p))<1e-11
# Biased reference p(a,b)=pa(a)/3, pair (0,1) probabilities = pa(diff)/3.
pa=np.array([.6,.3,.1]);dpa=np.array([.1,-.04,-.06]);p=np.repeat(pa/3,3);delta=np.repeat(dpa/3,3)
def reduced_pair(p,ij):
 rho=(Wfull*p)@Wfull.conj().T;rem=tuple(i for i in range(4) if i not in ij)
 T=rho.reshape((3,)*8).transpose(ij+rem+tuple(i+4 for i in ij)+tuple(i+4 for i in rem)).reshape(9,9,9,9)
 return np.trace(T,axis1=1,axis2=3)
entropy=lambda x:-sum(y*math.log(y) for y in x if y>1e-15)
responses=[]
for ij in it.combinations(range(4),2):
 rho=reduced_pair(p,ij);dR=reduced_pair(delta,ij);e,U=np.linalg.eigh(rho);K=(U*(-np.log(e)))@U.conj().T
 response=float(np.trace(K@dR).real)
 numerical=(entropy(np.linalg.eigvalsh(rho+1e-5*dR))-entropy(np.linalg.eigvalsh(rho-1e-5*dR)))/2e-5
 assert abs(response-numerical)<1e-8
 responses.append(dict(pair=list(ij),entropy=entropy(e),mutual_information=2*math.log(3)-entropy(e),entropy_response=response))
# 4. Direct 4D overlap benchmark, integer Abelian flux, no family claim.
I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);gamma=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)];g5=np.linalg.multi_dot(gamma)
def overlap(n,m,L=4):
 pts=list(it.product(range(L),repeat=4));ix={p:i for i,p in enumerate(pts)};N=len(pts);D=np.zeros((4*N,4*N),complex)
 for mu in range(4):
  U=np.zeros((N,N),complex)
  for i,p in enumerate(pts):
   q=list(p);q[mu]=(q[mu]+1)%L;x,y=p[mu//2*2:mu//2*2+2];k=[n,m][mu//2];phase=k*x/L**2 if mu%2 else (-k*y/L if x==L-1 else 0)
   U[i,ix[tuple(q)]]=np.exp(2j*np.pi*phase)
  D+=np.kron(np.eye(N)-(U+U.conj().T)/2,np.eye(4))+np.kron((U-U.conj().T)/2,gamma[mu])
 G=np.kron(np.eye(N),g5);H=G@(D-np.eye(4*N));assert np.max(abs(H-H.conj().T))<1e-12
 e,V=eigh(H,check_finite=False);S=(V*np.sign(e))@V.conj().T;O=np.eye(4*N)+G@S
 idx=-int(round(np.sign(e).sum()/2));res=float(np.max(abs(G@O+O@G-O@G@O)));assert idx==-n*m and res<1e-9
 # Numerical exact zero singular modes using Hermitian gamma5 D.
 ev,vec=eigh(G@O,check_finite=False,subset_by_value=(-1e-7,1e-7));chir=np.linalg.eigvalsh(vec.conj().T@G@vec)
 return dict(flux=[n,m],index=idx,kernel_gap=float(min(abs(e))),GW_residual=res,zero_modes=len(ev),zero_chiralities=[round(float(a)) for a in chir])
over=[overlap(*f) for f in [(1,0),(1,1),(1,-1),(1,2),(1,3)]]
assert all(row['zero_modes']==abs(row['index']) for row in over if row['index'])
# 5. Autonomous split-step one-particle comparator, exact cone and gapped pi sector.
R=lambda theta:np.array([[math.cos(theta),-math.sin(theta)],[math.sin(theta),math.cos(theta)]])
walk=[]
for theta in [0,math.pi/6,math.pi/4,math.pi/3]:
 err=0.
 for k in np.linspace(-math.pi,math.pi,301):
  U=np.diag([1,np.exp(-1j*k)])@R(-theta)@np.diag([np.exp(1j*k),1])@R(theta)
  err=max(err,float(np.max(abs(U.conj().T@U-np.eye(2)))),abs(np.trace(U).real/2-(math.cos(theta)**2*math.cos(k)+math.sin(theta)**2)))
 assert err<1e-12
 walk.append(dict(theta=theta,velocity=math.cos(theta),pi_gap=2*theta,residual=err))
# 6. Additional exact coarse-graining comparison: diamond graph b branches length two.
control=[dict(branches=b,edges=2*b,resistance=2/b,time_scale=4,spectral_dimension=math.log(2*b,2)) for b in [2,4,8]]
out=dict(decimation=decim,dual_quadric_same_resolvent=True,level2_vertices=nv,level2_edges=len(new_edges),level2_gap=gap,level2_eigenvalues=sorted(map(float,low)),diamond_controls=control,erasure_recoverable=rec,access_x_polynomial=str(px),access_z_polynomial=str(pz),access_trajectories=traj,hard_erasure_threshold=1-1/math.sqrt(2),fisher_identity=True,modular_responses=responses,overlap=over,split_step=walk)

# Exact marginal phase thresholds and regional reference-information identity.
assert s.factor(px-x)==-x*(x-1)*(2*x*x-1)
assert s.factor(pz-x)==x*(x-1)*(2*x*x-4*x+1)
assert sum(len(r)==2 for r in Xrep)==1
assert len({tuple(sorted(r)) for r in Zrep if len(r)==2})==5
# The purification of the maximally mixed logical qutrit has exact accessible
# reference mutual information 0, log3 or 2log3, depending on the regional algebra.
ref=W.reshape((3,)*5);Irows=[]
for n in range(5):
 for S0 in it.combinations(range(4),n):
  R0=tuple(i for i in range(4) if i not in S0);C0=ref.transpose(S0+(4,)+R0).reshape(3**n,3,3**(4-n))/np.sqrt(3)
  joint=C0.reshape(3**(n+1),-1);rho=joint@joint.conj().T
  rr=np.einsum('arj,brj->ab',C0,C0.conj())
  mi=math.log(3)+entropy(np.linalg.eigvalsh(rr))-entropy(np.linalg.eigvalsh(rho))
  typ=access(tuple(3 if i in S0 else 0 for i in range(4)))
  expected=(bool(typ&1)+bool(typ&2))*math.log(3)
  assert abs(mi-expected)<1e-10
  Irows.append(dict(region=list(S0),type=typ,reference_mutual_information=mi))
# Closed-form inverse-branch scaling certificate at representative coarse eigenvalues.
seq=[]
for lam0 in [0.5,1,1.5,2]:
 l=lam0;v=[]
 for j in range(1,10):
  l=inv(l);v.append(l*42**j)
 assert all(b>=a for a,b in zip(v,v[1:])) and v[-1]<1.1*lam0
 seq.append(dict(coarse_lambda=lam0,rescaled_inverse_iterates=v))
out.update(access_erasure_phase_boundaries=[1-1/math.sqrt(2),1/math.sqrt(2)],reference_information_regions=Irows,
 min_logical_support_depth_formula='2^depth',minimal_X_support_count='1',minimal_Z_support_count='5^(2^depth-1)',scaled_inverse_branch=seq,
 nonadjacent_terminal_distance='2^depth',adjacent_terminal_distance='1',nonadjacent_global_volume_length_exponent=math.log(240,2),nonadjacent_walk_exponent=math.log(42,2),overlap_flux3_link_phase_stability_sufficient=over[-1]['kernel_gap']/8)

print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
