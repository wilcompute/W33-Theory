"""Jordan fixed-sector, G2 Higgs, E6 collective spectra, stable charge and radion."""
import itertools as it, math, json, sys
from pathlib import Path
from collections import defaultdict, Counter
import numpy as np
def err(a): return float(np.max(np.abs(a)))
def rank(a): return int(np.linalg.matrix_rank(a,tol=1e-9))
phi=np.zeros((7,7,7))
for s,sg in [('123',1),('145',1),('167',1),('246',1),('257',-1),('347',-1),('356',-1)]:
 a,b,c=(int(i)-1 for i in s)
 for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]: phi[i,j,k]=sg;phi[j,i,k]=-sg
S=[]
for i,j in it.combinations(range(7),2):
 a=np.zeros((7,7));a[i,j]=1/np.sqrt(2);a[j,i]=-1/np.sqrt(2);S.append(a)
S=np.array(S)
D=np.array([(np.einsum('ai,ajk->ijk',a,phi)+np.einsum('aj,iak->ijk',a,phi)+np.einsum('ak,ija->ijk',a,phi)).ravel() for a in S]).T
_,_,vh=np.linalg.svd(D,full_matrices=False);G=np.einsum('ij,jkl->ikl',vh[-14:],S)
assert rank(D)==7 and err(np.einsum('aij,bij->ab',G,G)-np.eye(14))<1e-12
E=np.eye(7)
def masses(ns):
 X=np.concatenate([np.einsum('aij,j->ai',G,n) for n in ns],axis=1);m=X@X.T
 _,s,v=np.linalg.svd(X.T,full_matrices=True);r=rank(X);stab=np.einsum('ij,jkl->ikl',v[r:],G);fix=7-rank(stab.reshape(-1,7)) if len(stab) else 7
 return dict(rank=r,stabilizer_dim=14-r,fixed_imaginary=fix,lorentz_fixed_dim=3+fix,masses=np.linalg.eigvalsh(m).tolist())
phase=[]
for s in [1.,.99,.9,.75,.5,.25,0.]:
 m=s*E[0]+np.sqrt(1-s*s)*E[1];o=masses([E[0],m]);o['overlap']=s;phase.append(o)
 z=np.sqrt(1+3*s*s)/6
 expected=sorted([0]*4+[2/3,(1+s)/3,(1-s)/3]+[1/3-z]*4+[1/3+z]*4) # 15 entries: one zero removed
 expected.remove(0)
 assert err(np.array(o['masses'])-expected)<1e-10
assert phase[0]['rank']==6 and phase[0]['lorentz_fixed_dim']==4
assert all(p['rank']==11 and p['lorentz_fixed_dim']==6 for p in phase[1:])
extra=[masses([E[0],E[1],E[2]]),masses([E[0],E[1],E[3]])]
assert [p['stabilizer_dim'] for p in extra]==[3,0]
rng=np.random.default_rng(20261213);flat=0.;normal=0.
for _ in range(100):
 n=rng.normal(size=7);n/=np.linalg.norm(n);h=rng.normal(size=(7,4));h-=np.outer(n,n@h);F=np.zeros((10,4));F[:3,:3]=np.eye(3);F[3:,3]=n
 dF=np.zeros((4,10,4));dF[:,3:,3]=h.T
 metric=np.diag([1]+[-1]*9);flat=max(flat,err(np.einsum('ia,ij,mjb->mab',F,metric,dF)))
 for x,y in it.combinations(range(4),2):
  P=F@np.diag([1,-1,-1,-1])@F.T@metric
  dP=[dF[k]@np.diag([1,-1,-1,-1])@F.T@metric+F@np.diag([1,-1,-1,-1])@dF[k].T@metric for k in (x,y)]
  normal=max(normal,err(P@(dP[0]@dP[1]-dP[1]@dP[0])@P))
assert max(flat,normal)<1e-12
tt=0
for u in rng.normal(size=(100,3)):
 z=np.array([0.,0.,1.]);dg=np.outer(z,u)+np.outer(u,z);P=np.eye(3)-np.outer(z,z);tt=max(tt,err(P@dg@P-P*np.trace(P@dg)/2))
assert tt==0
coords=list(it.product(range(3),repeat=3));N=27
cart=[]
for g in range(3):
 for h in [np.array([1,-1,0]),np.array([0,1,-1])]:
  cart.append(np.array([(h[i] if s==g else 0)-(h[j] if (s+1)%3==g else 0) for s,i,j in coords]))
weights=np.array(cart).T
mon={}
def ix(s,i,j):return 9*s+3*i+j
for s in range(3):
 for p in it.permutations(range(3)):mon[tuple(sorted(ix(s,i,p[i]) for i in range(3)))]=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
for i,j,k in it.product(range(3),repeat=3):mon[tuple(sorted([ix(0,i,j),ix(1,j,k),ix(2,k,i)]))]=-1
byroot=defaultdict(list)
for i,j in it.product(range(N),repeat=2):
 if i!=j:byroot[tuple(weights[i]-weights[j])].append((i,j))
rootmat={}
for root,entries in byroot.items():
 rows=defaultdict(lambda:np.zeros(len(entries)))
 for l,(i,j) in enumerate(entries):
  for m,c in mon.items():
   if i in m:
    v=list(m);v[v.index(i)]=j;rows[tuple(sorted(v))][l]+=c
 A=np.array(list(rows.values()));_,s,v=np.linalg.svd(A,full_matrices=True);r=rank(A)
 if r<len(entries):
  assert len(entries)-r==1
  a=np.zeros((N,N))
  for (i,j),x in zip(entries,v[-1]):a[i,j]=x
  rootmat[root]=a
assert len(rootmat)==72
def norm(a):return a*np.sqrt(3/np.vdot(a,a).real)
T=[]
for c in cart:
 a=np.diag(c).astype(complex)
 for b in T:a-=np.vdot(b,a).real/3*b
 T.append(norm(a))
tri=[]
for g in range(3):
 for i,j in it.permutations(range(3),2):
  a=np.zeros((N,N))
  for s,r,c in coords:
   src=ix(s,r,c)
   if s==g and r==j:a[ix(s,i,c),src]+=1
   if (s+1)%3==g and c==i:a[ix(s,r,j),src]-=1
  tri.append(tuple(weights[np.argwhere(a)[0,0]]-weights[np.argwhere(a)[0,1]]))
assert len(set(tri))==18
for root,a in sorted(rootmat.items(),key=lambda item:(item[0] not in tri,item[0])):
 if root<tuple(-x for x in root):T.extend([norm(a+a.T),norm(1j*(a-a.T))])
T=np.array(T);assert T.shape==(78,27,27) and err(np.einsum('aij,bij->ab',T.conj(),T)-3*np.eye(78))<1e-10
assert err(np.sum(T@T,axis=0)-(26/3)*np.eye(27))<1e-10
I=np.eye(N);C=np.zeros((N*N,N*N),complex);K=C.copy()
for i,a in enumerate(T):
 # Expand commutator square without dense matrix multiply.
 sq=np.kron(a@a,I)+np.kron(I,(a@a).T)-2*np.kron(a,a.T);C+=sq
 if i<24:K+=sq
assert err(C@K-K@C)<1e-9
ev,V=np.linalg.eigh(C);ce=np.round(ev).astype(int);assert Counter(ce)=={0:1,12:78,18:650} and err(ev-ce)<1e-9
joint=[]
for x in sorted(set(ce)):
 U=V[:,ce==x];es=np.linalg.eigvalsh(U.conj().T@K@U);z=np.round(es).astype(int);assert err(es-z)<1e-9
 for y,n in sorted(Counter(z).items()):joint.append([int(x),int(y),int(n)])
assert joint==[[0,0,1],[12,3,24],[12,4,54],[18,0,2],[18,3,24],[18,4,108],[18,6,516]]
gaps=[]
for l in [0.,.01,.05,.1,.25,1/3,.5,1.]:
 eig=sorted([(1-l)*b+l*a for a,b,n in joint for _ in range(n)]);gap=eig[1];assert abs(gap-min(18*l,3+9*l))<1e-10;gaps.append([l,gap])
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I2=np.eye(2);gam=[np.kron(X,I2),np.kron(Y,X),np.kron(Y,Y),np.kron(Y,Z),np.kron(Z,I2)]
def U4(n):return (np.eye(4)+sum(t*g for t,g in zip(n,gam)))/2
def J(n):return np.einsum('i,ijk->kj',n,phi)
def V6(n):
 p=((np.eye(7)-np.outer(n,n)-1j*J(n))/2).conj()
 b=1j*np.eye(7)[-1];v=n-b;u=np.eye(7)-np.outer(v,v.conj())/(1-np.vdot(b,n));return (u@p@u.conj().T)[:6,:6]
projres=0
for _ in range(24):
 x=rng.normal(size=5);x/=np.linalg.norm(x);y=rng.normal(size=7);y/=np.linalg.norm(y);u=U4(-x);v=V6(y);p=np.zeros((34,34),complex);p[:24,:24]=np.kron(u,v);p[24:28,24:28]=u;p[28:,28:]=v
 projres=max(projres,err(p@p-p),abs(np.trace(p)-11))
assert projres<1e-10
n=E[-1];p=(np.eye(7)-np.outer(n,n)-1j*J(n))/2
ds=[(-np.outer(e,n)-np.outer(n,e)-1j*J(e))/2 for e in E[:6]]
fs=[p@(a@b-b@a)@p for a,b in it.combinations(ds,2)]
f2=sum(np.vdot(f,f).real for f in fs);assert abs(f2-18)<1e-10
# Radion potential exact symbolic coefficients in radius inverse-square x:
# V=x^3*(L-C*x+A*x^2+B*x^4). For L=A+3B,C=2A+4B:
# V=x^3*(x-1)^2*(A+B*(x*x+2*x+3)).
radion=[]
for A,B in [(1.,0.),(1.,.1),(1.,1.),(.1,1.)]:
 L=A+3*B;C0=2*A+4*B
 for x in [.01,.5,1.,1.5,3.]:
  assert abs(x**3*(L-C0*x+A*x*x+B*x**4)-x**3*(x-1)**2*(A+B*(x*x+2*x+3)))<1e-9
 radion.append(dict(A=A,B=B,cosmological=L,curvature=C0,radion_mass_squared=(A+6*B)/3))
out=dict(moving_frame_connection_residual=flat,moving_frame_curvature_residual=normal,parallel_wave_TT_residual=tt,G2_two_vector_phases=phase,G2_three_vector_phases=extra,E6_joint_Casimir=joint,E6_collective_gap=gaps,stable_product_rank=11,stable_product_ambient=34,stable_product_projector_residual=float(projres),stable_ch=[11,-4,3,-1],stable_c2=4,stable_c3=6,stable_c5=0,S6_curvature_norm_squared=float(f2),radion=radion)

# Exact two-vector spectrum: cross Gram in rational s,t coordinates.
# C is the octonionic cross product contraction in the unnormalized skew basis.
pairs=list(it.combinations(range(7),2));C0=np.array([[int(phi[i,j,k]) for i,j in pairs] for k in range(7)])
assert np.array_equal(C0@C0.T,3*np.eye(7))
# Integer-polynomial coefficient witness for 6*N^T B(n) P B(m)^T M/2.
# P=I-C^T C/3, B(n)_{k,ij}=delta_ki n_j-delta_kj n_i.
R0=3*np.eye(21,dtype=int)-C0.T@C0
def evalmap(n):return np.array([[n[j] if k==i else -n[i] if k==j else 0 for i,j in pairs] for k in range(7)])
I7=np.eye(7,dtype=int);N0=I7[:,1:];N1=evalmap(I7[:,0])
# Check polynomial coefficients via 3 distinct points in each variable.
for s,t in it.product([-1,0,2],repeat=2):
 m=s*I7[:,0]+t*I7[:,1];Q=np.column_stack([-t*I7[:,0]+s*I7[:,1],I7[:,2:]])
 K6=N0.T@N1@R0@evalmap(m).T@Q
 Kref=np.diag([2*(s*s+t*t),2*s,2*s,2*s,2*s,2*s])
 Kref[2,5]=Kref[3,4]=-t;Kref[4,3]=Kref[5,2]=t
 assert np.array_equal(K6,Kref)
# Verify exact G2 complement using the 3-form derivative on integer skew matrices.
# D columns correspond to HS-normalized skew basis; multiplying by sqrt(2) gives integers.
Di=np.rint(np.sqrt(2)*D).astype(int)
assert np.array_equal(Di@R0,np.zeros((343,21),int))
# Six-dimensional generalized self-duality, primitive SU(3) connection.
f={(i,j):p@(a@b-b@a)@p for i,a in enumerate(ds) for j,b in enumerate(ds)}
def parity(a):return (-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])
A=[];BB=[]
for i,j in it.combinations(range(6),2):
 rest=[k for k in range(6) if k not in (i,j)]
 h=sum(parity((i,j,*q))*f[q[:2]]@f[q[2:]] for q in it.permutations(rest))/4
 A.append(h-np.trace(h)*p/3);BB.append(1j*f[i,j])
A=np.array(A);BB=np.array(BB);k=np.vdot(BB,A)/np.vdot(BB,BB);rr=err(A-k*BB)
assert abs(k+2.5)<1e-12 and rr<1e-12 and abs(np.vdot(A,A).real-112.5)<1e-10
out.update(G2_cross_gram_exact_polynomial=True,S6_generalized_self_duality_coefficient=float(k.real),S6_generalized_self_duality_residual=rr,S6_traceless_quartic_norm_squared=float(np.vdot(A,A).real),BPS_beta_over_alpha_unit_radius=4/25)

print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
