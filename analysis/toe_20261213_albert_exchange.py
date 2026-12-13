"""Protected Albert/complex Cayley geometry, locality, index and composite gauge replay."""
import numpy as np
import itertools as it
import json,sys,math
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
rng=np.random.default_rng(20261213)
M=np.zeros((8,8,8),int)
for i in range(8):M[0,i,i]=M[i,0,i]=1
for i in range(1,8):M[i,i,0]=-1
for s,sg in [('123',1),('145',1),('167',1),('246',1),('257',-1),('347',-1),('356',-1)]:
 a,b,c=map(int,s)
 for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]:M[i,j,k]=sg;M[j,i,k]=-sg
def mx(a,b):return np.einsum('ija,jkb,abc->ikc',a,b,M,optimize=True)
def err(a):return float(np.max(np.abs(a)))
def rank(a):return int(np.linalg.matrix_rank(np.asarray(a),tol=1e-8))
def comm(a,b):return a@b-b@a
def curvature(T,Ds):return np.array([(T@comm(comm(D,T),comm(E,T))@T).ravel() for D,E in it.combinations(Ds,2)])
def algebra(d):
 B=[]
 for i in range(3):
  x=np.zeros((3,3,8));x[i,i,0]=1;B.append(x)
 for i,j in [(0,1),(0,2),(1,2)]:
  for k in range(d):
   x=np.zeros((3,3,8));x[i,j,k]=1/np.sqrt(2);x[j,i,k]=(-1 if k else 1)/np.sqrt(2);B.append(x)
 B=np.array(B);n=len(B);I=np.eye(n)
 L=np.array([[np.einsum('aijk,ijk->a',B,(mx(x,y)+mx(y,x))/2) for y in B] for x in B]).transpose(0,2,1)
 assert err(L-L.transpose(0,2,1))<1e-12
 p=I[0];T=4*L[0]@(I-L[0]);assert err(T@T-T)<1e-12
 tang=range(3,3+2*d);Ds=[4*comm(L[i],L[0]) for i in tang];assert max(err(D@p-I[i]) for i,D in zip(tang,Ds))<1e-12
 f=curvature(T,Ds);Dall=np.array([comm(a,b).ravel() for a,b in it.combinations(L,2)]);dr=rank(Dall)
 tr=np.r_[np.ones(3),np.zeros(n-3)]
 def grad(x):return ((np.dot(tr,x)**2-np.dot(x,x))*tr-2*np.dot(tr,x)*x+2*np.einsum('i,ijk,k->j',x,L,x))/2
 traceless=[L[0]-L[1],L[1]-L[2],*L[3:]]
 X=rng.normal(size=(15,n))+1j*rng.normal(size=(15,n));res=max(abs(grad(x)@(a@x)) for x in X for a in traceless);assert res<1e-9
 overlaps=[]
 for theta in np.linspace(0,np.pi/2,9):
  c,s=np.cos(theta),np.sin(theta);q=c*c*I[0]+s*s*I[1]+np.sqrt(2)*c*s*I[3]
  lq=np.einsum('i,ijk->jk',q,L);tq=4*lq@(I-lq);assert err(tq@tq-tq)<1e-12
  eig=np.linalg.eigvalsh(T@tq@T)[-2*d:];assert err(eig-sorted([1.]*(d-1)+[np.cos(2*theta)**2]+[c*c]*d))<1e-10
  overlaps.append([float(theta),eig.tolist()])
 K=[float(abs(a.reshape(n,n)[j,i])) for a,(i,j) in zip(f,it.combinations(tang,2))]
 return dict(d=d,dimension=n,tangent_rank=2*d,curvature_rank=rank(f),derivation_rank=dr,compact_cubic_lie_dimension=dr+n-1,cubic_residual=float(res),sectional_basis_min=min(K),sectional_basis_max=max(K),overlap=overlaps),L,T,Dall
results=[]
for d in [1,2,4,8]:
 r,L,T,Dall=algebra(d);results.append(r)
assert [r['curvature_rank'] for r in results]==[1,4,13,36]
assert [r['derivation_rank'] for r in results]==[3,8,21,52]
# Complex Peirce bundle.
Ds=[4*comm(L[i],L[0]) for i in range(3,19)]+[2j*L[i] for i in range(3,19)]
f=curvature(T,Ds);cr=rank(np.c_[f.real,f.imag]);assert cr==46
charge=4*L[0]-2*L[1]-2*L[2];assert err(np.linalg.eigvalsh(charge)-sorted([4]+[1]*16+[-2]*10))<1e-12
# [[5,3,2]] qutrit code.
weights=np.array([1,1,1,1,2]);V=np.zeros((243,27),complex)
for j,(a,b,c) in enumerate(it.product(range(3),repeat=3)):
 x=np.array([0,a,b,c,(a+b+c)%3]);assert weights@x%3==0
 for t in range(3):V[np.ravel_multi_index(tuple((x+t)%3),(3,)*5),j]=1/np.sqrt(3)
assert err(V.conj().T@V-np.eye(27))<1e-12
omega=np.exp(2j*np.pi/3);er=0.;coords=np.array(list(it.product(range(3),repeat=5)))
for site in range(5):
 for a,b in it.product(range(3),repeat=2):
  if a==b==0:continue
  dst=coords.copy();dst[:,site]=(dst[:,site]+a)%3;U=np.zeros_like(V);U[np.ravel_multi_index(dst.T,(3,)*5)]=omega**(b*coords[:,site,None])*V
  er=max(er,err(V.conj().T@U))
assert er<1e-12
# Normalizer and minimum physical Pauli weights for all logical Weyls.
wt={}
for a in it.product(range(3),repeat=5):
 if weights@a%3:continue
 for b in it.product(range(3),repeat=5):
  if sum(b)%3:continue
  key=tuple((a[i]-a[0])%3 for i in [1,2,3])+tuple((b[i]+b[4])%3 for i in [1,2,3]);w=sum(x!=0 or y!=0 for x,y in zip(a,b));wt[key]=min(w,wt.get(key,6))
assert Counter(wt.values())=={0:1,2:80,3:504,4:144}
_,_,vh=np.linalg.svd(Dall,full_matrices=False);G=np.concatenate([vh[:52].reshape(52,27,27).astype(complex),1j*np.array([L[0]-L[1],L[1]-L[2],*L[3:]])])
coords=np.array(list(it.product(range(3),repeat=3)));coeff=[];wlist=[]
for key,w in wt.items():
 a,b=np.array(key[:3]),np.array(key[3:]);dest=np.ravel_multi_index(((coords+a)%3).T,(3,)*3);coeff.append(np.sum(G[:,dest,np.arange(27)]*omega**(-coords@b),axis=1)/27);wlist.append(w)
coeff=np.array(coeff);wlist=np.array(wlist);dims={}
for k in range(1,6):
 C=coeff[wlist>k];dims[k]=78-rank(np.r_[C.real,C.imag]) if len(C) else 78
assert dims=={1:0,2:0,3:4,4:78,5:78}
C=coeff[wlist>3];_,ss,vv=np.linalg.svd(np.r_[C.real,C.imag],full_matrices=True);A=np.einsum('ij,jkl->ikl',vv[-4:],G);B=[]
def extend(a):
 a=a.copy()
 for b in B:a-=np.vdot(b,a).real*b
 z=np.linalg.norm(a)
 if z>1e-8:B.append(a/z)
for a in A:extend(a)
i=0
while i<len(B):
 for j in range(i):extend(comm(B[i],B[j]))
 i+=1
assert len(B)==6
# Topological indices.
p2,p4=Q(6),Q(39);ch4=-p2/6;ch8=(2*p2*p2-4*p4)/20160;ahat4=-p2/1440;twisted=ch8+ch4*ahat4;assert twisted==0
def degree(d,m):return sum((-1)**j*math.comb(d,j) for j in range(d+1) if m+d-2*j>0)
indices=[dict(m=m,degree=degree(6,m),c3=-2*degree(6,m),index=-degree(6,m)) for m in range(-7,8,2)]
# Ring exchange from exact four-step trace.
def unitary():
 q,r=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)));q[:,0]/=np.linalg.det(q);return q
links=[unitary() for _ in range(4)];H=np.zeros((12,12),complex)
for i,u in enumerate(links):
 j=(i+1)%4;H[3*i:3*i+3,3*j:3*j+3]=u;H[3*j:3*j+3,3*i:3*i+3]=u.conj().T
W=links[0]@links[1]@links[2]@links[3];tr4=np.trace(np.linalg.matrix_power(H,4)).real;assert abs(tr4-(72+8*np.trace(W).real))<1e-10
ring=[]
for eps in [.1,.05,.025,.0125]:
 logdet=np.linalg.slogdet(np.eye(12)-eps*H)[1];coef=(logdet+12*eps**2+18*eps**4)/eps**4
 ring.append(dict(eps=eps,coefficient=float(coef),target=float(-2*np.trace(W).real)))
# Polar overlap on S6.
phi=M[1:,1:,1:]
def P(n):return (np.eye(7)-np.outer(n,n)-1j*np.einsum('i,ijk->kj',n,phi))/2
def frame(n):return np.linalg.eigh(P(n))[1][:,-3:]
def polar(a):u,s,v=np.linalg.svd(a);return u@v
plaquettes=[]
for eps in [.1,.05,.025,.0125]:
 ns=[np.array([x,y,0,0,0,0,1.]) for x,y in [(0,0),(eps,0),(eps,eps),(0,eps)]];vs=[frame(n/np.linalg.norm(n)) for n in ns];w=np.eye(3,dtype=complex)
 for i in range(4):w=w@polar(vs[i].conj().T@vs[(i+1)%4])
 plaquettes.append(dict(eps=eps,action=float((3-np.trace(w).real)/eps**4),det_phase=float(np.angle(np.linalg.det(w)))))
output=dict(algebras=results,parent_kl_residual=er,EIII_curvature_rank=cr,charge_multiplicities={'4':1,'1':16,'-2':10},logical_Pauli_minimum_weights=dict(Counter(wt.values())),E6_k_local_intersection=dims,E6_3local_lie_closure=len(B),E6_3local_constraint_sv_tail=ss[-8:].tolist(),indices_T6=indices,OP2_tangent_twisted_index=str(twisted),OP2_ch4=str(ch4),OP2_ch8=str(ch8),OP2_Ahat4=str(ahat4),ring=ring,plaquettes=plaquettes)
# Resolve the six-dimensional accessible control algebra.
br=np.array([[np.vdot(b,comm(a,c)).real for b in B] for a,c in it.product(B,repeat=2)]).reshape(6,6,6)
center=6-rank(br.transpose(1,2,0).reshape(36,6));derived=rank(br.reshape(36,6))
assert (center,derived)==(3,3)
_,_,vbr=np.linalg.svd(br.reshape(36,6),full_matrices=False)
db=np.einsum('ij,jkl->ikl',vbr[:3],np.array(B))
cas=-sum(a@a for a in db);scale=np.linalg.norm(comm(db[0],db[1]))**2
spin_cas=np.linalg.eigvalsh(cas)/scale
assert err(spin_cas-sorted([0.]*15+[.75]*12))<1e-10
output.update(E6_3local_center=center,E6_3local_derived=derived,E6_3local_spin_multiplicity={'singlet':15,'doublet':6},E6_3local_normalized_casimir=spin_cas.tolist())

if __name__=='__main__':
 print(json.dumps({k:v for k,v in output.items() if k!='algebras'},indent=2))
 if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(output,indent=2)+'\n')
