"""Actual Tian-Yau singlet Yoneda tensor via blowdown jets.
Finite-field computation (two primes recommended). Not a characteristic
zero certificate of vanishing or repeated determinant roots.
The six base points and inverse anticanonical cubics are derived
from the selected Fermat determinantal syzygy, not random pencils."""
import itertools as it, numpy as np, sympy as sp,sys
from math import comb
from functools import lru_cache
p=int(sys.argv[1]) if len(sys.argv)>1 else 10009
assert sp.isprime(p) and p%3==1 and p<100000
w=next(a for a in range(2,p) if pow(a,3,p)==1)
def rr(A):
 A=np.array(A,dtype=np.int64)%p;m,n=A.shape;i=0;pv=[]
 for j in range(n):
  if i==m:break
  nz=np.flatnonzero(A[i:,j])
  if not len(nz):continue
  k=i+int(nz[0]);A[[i,k]]=A[[k,i]];A[i]=A[i]*pow(int(A[i,j]),-1,p)%p
  v=A[:,j].copy();v[i]=0;A=(A-np.outer(v,A[i]))%p;pv.append(j);i+=1
 return A[:i],pv
def null(A):
 R,pv=rr(A);n=A.shape[1];f=[j for j in range(n) if j not in pv];N=np.zeros((n,len(f)),np.int64);N[f,np.arange(len(f))]=1;N[pv,:]=-R[:,f]%p;return N,f
def quot(B):
 R,pv=rr(B.T);f=[j for j in range(B.shape[0]) if j not in pv];Q=np.eye(B.shape[0],dtype=np.int64)[f];Q[:,pv]=-R[:,f].T%p;assert not np.any(Q@B%p);return Q,np.eye(B.shape[0],dtype=np.int64)[:,f]
def inv(A):
 n=len(A);R,pv=rr(np.c_[A,np.eye(n,dtype=np.int64)]);assert pv==list(range(n));return R[:,n:]
def rightinv(A):
 _,pv=rr(A);assert len(pv)==A.shape[0];R=np.zeros((A.shape[1],A.shape[0]),np.int64);R[pv]=inv(A[:,pv]);assert np.array_equal(A@R%p,np.eye(A.shape[0],dtype=int));return R
@lru_cache(None)
def mons(d,n=3):return [e for e in it.product(range(d+1),repeat=n) if sum(e)==d]
@lru_cache(None)
def midx(d,n=3):return {e:i for i,e in enumerate(mons(d,n))}
def poly_mul(a,d,b,e,n=3):
 c=np.zeros(len(mons(d+e,n)),np.int64);ix=midx(d+e,n)
 for i in np.flatnonzero(a):
  for j in np.flatnonzero(b):
   k=ix[tuple(x+y for x,y in zip(mons(d,n)[i],mons(e,n)[j]))];c[k]=(c[k]+a[i]*b[j])%p
 return c
def evalpol(a,d,x):return sum(int(v)*int(np.prod([pow(int(t),j,p) for t,j in zip(x,e)],dtype=object)) for v,e in zip(a,mons(d,len(x))))%p
def norm(x):
 x=np.asarray(x,dtype=np.int64)%p;return tuple(x*pow(int(x[np.flatnonzero(x)[0]]),-1,p)%p)
ls=[]
for (i,j),(k,l) in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))):
 for a,b in it.product(range(3),repeat=2):
  z=np.zeros((2,4),int);z[0,i]=-w**a;z[0,j]=1;z[1,k]=-w**b;z[1,l]=1;ls.append(z%p)
qrows=[]
for j in [0,13,18]:
 for a,b in [(1,0),(0,1),(1,1)]:
  x=(a*ls[j][0]+b*ls[j][1])%p;qrows.append([evalpol(np.eye(10,dtype=int)[k],2,x) for k in range(10)])
Q,_=null(np.array(qrows));assert Q.shape==(10,3)
F=np.array([int(3 in e) for e in mons(3,4)])
C=np.column_stack([poly_mul(Q[:,i],2,np.eye(4,dtype=int)[k],1,4) for i in range(3) for k in range(4)]+[F]);N,_=null(C);assert N.shape==(13,3)
L=N[:12].reshape(3,4,3).transpose(0,2,1)[:,:,::-1].copy()
def Lv(x):return L@np.array(x)%p
def uof(x):
 N,_=null(Lv(x));assert N.shape==(3,1);return norm(N[:,0])
G=np.array([1,1,w,w*w%p]);rows=[]
for l in ls:
 for t in [(1,0),(0,1),(1,1),(1,2),(2,1)]:
  x=(t[0]*l[0]+t[1]*l[1])%p;a=uof(x);b=uof(x*G%p)
  for i,j in it.combinations(range(3),2):
   row=np.zeros((3,3),np.int64);row[i]=b[j]*np.array(a);row[j]=-b[i]*np.array(a);rows.append(row.ravel())
N,_=null(np.array(rows));assert N.shape==(9,1);g=N[:,0].reshape(3,3);g3=g@g%p@g%p
assert np.array_equal(g3,g3[0,0]*np.eye(3,dtype=int))
c=next(a for a in range(1,p) if pow(a,3,p)==g3[0,0]);g=g*pow(c,-1,p)%p
B=np.column_stack([null(g-pow(w,i,p)*np.eye(3,dtype=int))[0][:,0] for i in range(3)]);Bi=inv(B);D=np.array([1,w,w*w%p]);assert np.array_equal(Bi@g%p@B%p,np.diag(D))
pts=[]
for i in [11,13,15,18,23,25]:
 vals={norm(Bi@np.array(uof((a*ls[i][0]+b*ls[i][1])%p))%p) for a,b in [(1,0),(0,1),(1,1),(1,2)]}
 assert len(vals)==1;pts.append(next(iter(vals)))
assert len(set(pts))==6
# Signed maximal minors of L(x)B u give inverse anticanonical map.
M=np.einsum('ijk,jl->ikl',L,B)%p
xpol=[]
for k in range(4):
 cols=[j for j in range(4) if j!=k];v=np.zeros(10,np.int64)
 for sigma in it.permutations(range(3)):
  sg=(-1)**(k+sum(i>j for i,j in it.combinations(sigma,2)))
  q=np.array([1],np.int64)
  for i,j in enumerate(sigma):q=poly_mul(q,i,M[i,cols[j],::-1],1)
  v=(v+sg*q)%p
 xpol.append(v)
xpol=np.array(xpol);assert rr(xpol)[0].shape[0]==4
assert not any(evalpol(v,3,x) for x in pts for v in xpol)
assert not np.any(sum(poly_mul(poly_mul(v,3,v,3),6,v,3) for v in xpol)%p)
ch=lambda d:np.array([(e[1]+2*e[2])%3 for e in mons(d)])
ex=np.array([0,0,1,2]);offsets=[s for s in range(3) if np.all((xpol*np.array([pow(w,int(i),p) for i in ch(3)])[None,:]-np.array([pow(w,int((i+s)%3),p) for i in ex])[:,None]*xpol)%p==0)];assert len(offsets)==1;offset=offsets[0]
print('p',p,'w',w,'six blowdown points',pts,'anticanonical offset',offset,'xpol',xpol.tolist(),flush=True)
# On P2 blown up at six points, H1(dh-k sum e) = cokernel
# of polynomial-to-jets evaluation for d>=0,k>=0. H0 is kernel.
@lru_cache(None)
def jetbasis(k):return [(i,j) for i in range(k) for j in range(k-i)]
@lru_cache(None)
def ev(d,k):
 rows=[]
 for x in pts:
  a=next(i for i,t in enumerate(x) if t);b,c=[i for i in range(3) if i!=a]
  for i,j in jetbasis(k):
   rows.append([comb(e[b],i)*comb(e[c],j)*pow(int(x[b]),e[b]-i,p)*pow(int(x[c]),e[c]-j,p)%p if e[b]>=i and e[c]>=j else 0 for e in mons(d)])
 return np.array(rows,np.int64)
@lru_cache(None)
def jetaction(d,k):
 B=jetbasis(k);n=len(B);T=np.zeros((6*n,6*n),np.int64)
 for a,x in enumerate(pts):
  i=next(i for i,t in enumerate(x) if t);j,l=[v for v in range(3) if v!=i];b=pts.index(norm(np.array(x)*D%p));lam=int(D[i])
  for r,(u,v) in enumerate(B):T[a*n+r,b*n+r]=pow(lam,d-u-v,p)*pow(int(D[j]),u,p)*pow(int(D[l]),v,p)%p
 assert np.array_equal(T@ev(d,k)%p,ev(d,k)*np.array([pow(w,int(a),p) for a in ch(d)])%p)
 return T
def jm(f,deg,k,r):
 K=k+r;bs=jetbasis(k);bt=jetbasis(K);n=len(bs);m=len(bt);v=(ev(deg,K)@f%p).reshape(6,m);M=np.zeros((6*m,6*n),np.int64)
 assert not np.any(v[:,[bt.index(q) for q in jetbasis(r)]])
 for a in range(6):
  for i,(u,vv) in enumerate(bt):
   for j,(x,y) in enumerate(bs):
    if u>=x and vv>=y:M[a*m+i,a*n+j]=v[a,bt.index((u-x,vv-y))]
 return M
def pm(f,d,e):return np.column_stack([poly_mul(f,d,v,e) for v in np.eye(len(mons(e)),dtype=int)])
# b_j coefficient of y_j in the CY bilinear.
match=[0,1,3,2];bpol=np.zeros_like(xpol)
for i,j in enumerate(match):bpol[j]=(i+1)*xpol[i]%p
# Relative pushforwards E1=O^4/O(-H), E2=Sym² O^4/(b O^4(-H)).
# Ext12=H0(2H E2*) = symmetric matrices a_ij in H0(2H)
# with a b=0. Ext23=H1(3R E1). Serre-dual Ext31 is
# H1((3E'-H) E1*)=H0(3E') / b.H0(3E'-H)^4.
xx=[poly_mul(xpol[i],3,xpol[j],3) for i,j in it.combinations_with_replacement(range(4),2)];assert rr(np.array(xx))[0].shape[0]==10
P=[pm(b,3,6) for b in bpol];pairs=list(it.combinations_with_replacement(range(4),2));n9=len(mons(9));M=np.zeros((4*n9,100),np.int64)
for q,(i,j) in enumerate(pairs):
 M[i*n9:(i+1)*n9,10*q:10*(q+1)]=P[j]@np.array(xx).T%p
 if i!=j:M[j*n9:(j+1)*n9,10*q:10*(q+1)]=P[i]@np.array(xx).T%p
A,afree=null(M);assert A.shape==(100,24)
aex=np.array([(int(ex[k]+ex[l])+2*offset-int(ex[i]+ex[j]))%3 for i,j in pairs for k,l in pairs])
assert np.array_equal((np.array([pow(w,int(v),p) for v in aex])[:,None]*A)%p,(A*np.array([pow(w,int(v),p) for v in aex[afree]])[None,:])%p)
E6=ev(6,3);assert rr(E6)[0].shape[0]==28
boundary=np.column_stack([np.kron(np.eye(4,dtype=int),E6),np.vstack([jm(b,3,2,1) for b in bpol])]);QB,VB=quot(boundary);assert QB.shape==(24,144)
Gb=np.kron(np.diag([pow(w,int(v),p) for v in ex]),jetaction(6,3))%p;GB=QB@Gb@VB%p;assert not np.any(QB@Gb@boundary%p)
E12=ev(12,5);R12=rightinv(E12);K12,_=null(E12);assert K12.shape==(91,1)
E15=ev(15,6);K15,free15=null(E15);assert K15.shape==(136,10)
PB=[pm(b,3,12) for b in bpol];B15=np.column_stack([M@K12%p for M in PB]);assert not np.any(E15@B15%p)
QT,VT=quot(B15[free15]);assert QT.shape==(6,10)
GT=QT@np.diag([pow(w,int(v),p) for v in ch(15)[free15]])@VT%p
# Naturality: for jet rep v_j of Ext23, a_ij v_j yields jets
# in (12,5), whose evaluation map is surjective. Lift to p_i
# polynomial, f=sum b_i p_i lies in H0(15,6) because a b=0.
# Quotient f by b_i H0(12,5). Test all input boundaries.
J=[jm(v,6,3,2) for v in xx];Vfull=np.column_stack([VB,boundary]);Vfull=Vfull.reshape(4,36,-1);T=[]
for a in A.T:
 U=[np.zeros((90,Vfull.shape[2]),np.int64) for _ in range(4)]
 for q,(i,j) in enumerate(pairs):
  M=sum(int(k)*v for k,v in zip(a[q*10:(q+1)*10],J))%p
  U[i]=(U[i]+M@Vfull[j])%p
  if i!=j:U[j]=(U[j]+M@Vfull[i])%p
 F15=sum(PB[i]@((R12@U[i])%p)%p for i in range(4))%p
 assert not np.any(E15@F15%p)
 v=QT@F15[free15]%p;assert not np.any(v[:,24:]);T.append(v[:,:24])
T=np.array(T)
assert rr(T.reshape(24,-1))[0].shape[0]>0
AS=[np.flatnonzero(aex[afree]==i) for i in range(3)];BS=[null(GB-pow(w,i,p)*np.eye(24,dtype=int))[0] for i in range(3)];TS=[null(GT-pow(w,i,p)*np.eye(6,dtype=int))[0] for i in range(3)]
assert list(map(len,AS))==[8]*3 and [v.shape[1] for v in BS]==[8]*3 and [v.shape[1] for v in TS]==[2]*3
IT=inv(np.column_stack(TS));t=sp.symbols('t')
for i,j in it.product(range(3),repeat=2):
 k=(i+j+offset)%3;V=np.array([IT@T[a]@BS[j]%p for a in AS[i]])
 assert not np.any(np.delete(V,[2*k,2*k+1],axis=1));V=V[:,2*k:2*k+2,:].transpose(1,0,2)
 def det(A):
  A=A.copy()%p;n=len(A);d=1
  for i in range(n):
   q=next((j for j in range(i,n) if A[j,i]),None)
   if q is None:return 0
   if q!=i:A[[q,i]]=A[[i,q]];d=-d
   z=int(A[i,i]);d=d*z%p;A[i]=A[i]*pow(z,-1,p)%p
   for j in range(i+1,n):A[j]=(A[j]-A[j,i]*A[i])%p
  return d%p
 vals=np.array([det(V[0]+a*V[1]) for a in range(9)]);c=inv(np.array([[pow(a,b,p) for b in range(9)] for a in range(9)]))@vals%p
 for a in [11,19]:assert sum(int(v)*pow(a,b,p) for b,v in enumerate(c))%p==det(V[0]+a*V[1])
 poly=sp.Poly(sum(int(v)*t**b for b,v in enumerate(c)),t,modulus=p);rank0=rr(V[0])[0].shape[0];rank1=rr(V[1])[0].shape[0]
 print('characters',i,j,'target',k,'ranks',rank0,rank1,'det coeff low to high',c.tolist(),'gcd degree',sp.gcd(poly,poly.diff()).degree() if not poly.is_zero else 'zero',flush=True)
 print('stacked ranks',rr(np.vstack(V))[0].shape[0],rr(np.vstack(V.transpose(0,2,1)))[0].shape[0],'factor degree/multiplicity',[(f.degree(),m) for f,m in sp.factor_list(poly)[1]] if not poly.is_zero else [],flush=True)
 if i==j and p in (10009,10039):
  assert poly.is_zero and rank0==rank1==6
  # A nonzero all-arrow cubic F-flat solution in THIS field:
  # pick c=(1,0), b in right null M0, a in left null M0
  # also annihilating M1 b. Higher products not tested.
  b=null(V[0])[0][:,0];a=null(np.vstack([V[0].T,(V[1]@b%p)[None,:]]))[0][:,0]
  assert np.any(a) and np.any(b) and not np.any(V[0]@b%p) and not np.any(a@V[0]%p)
  assert a@V[1]@b%p==0
  print('finite-field nonzero all-three-arrow cubic F-flat witness',a.tolist(),b.tolist(),[1,0])
print('PASS actual cover Yoneda via blowdown jets and nine character pencils; mod p only, higher obstruction terms unresolved')
