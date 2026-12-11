"""Characteristic-zero lift of the actual Tian-Yau Yoneda pencils.
All coefficients in Q(omega), omega²+omega+1=0. Reconstruct the
anticanonical map from the two-prime formula and certify geometry
by exact Fermat identity and the six exceptional tangent lines."""
import itertools as it, numpy as np, sympy as sp
from math import comb
from functools import lru_cache
from sympy.polys.matrices import DomainMatrix
K=sp.QQ.algebraic_field((-1+sp.sqrt(3)*sp.I)/2);w=K.unit
def ar(x):
 A=np.array(x,dtype=object)
 return np.vectorize(lambda v:v if isinstance(v,type(w)) else K.convert(int(v)),otypes=[object])(A)
def zz(shape):return ar(np.zeros(shape,dtype=int))
def eye(n):return ar(np.eye(n,dtype=int))
def eq(a,b):return not np.any(a-b)
def dm(A):return DomainMatrix(ar(A).tolist(),A.shape,K)
def mm(a,b):return np.array(dm(a).to_sparse().matmul(dm(b).to_sparse()).to_list(),dtype=object)
def rr(A):
 R,pv=dm(A).rref();return np.array(R.to_list(),dtype=object)[:len(pv)],list(pv)
def null(A):
 R,pv=rr(A);n=A.shape[1];f=[j for j in range(n) if j not in pv];N=zz((n,len(f)));N[f,np.arange(len(f))]=K.one;N[pv,:]=-R[:,f];return N,f
def quot(B):
 R,pv=rr(B.T);f=[j for j in range(B.shape[0]) if j not in pv];Q=eye(B.shape[0])[f];Q[:,pv]=-R[:,f].T;assert not np.any(mm(Q,B));return Q,eye(B.shape[0])[:,f]
def inv(A):
 n=len(A);R,pv=rr(np.c_[A,eye(n)]);assert pv==list(range(n));return R[:,n:]
def rightinv(A):
 _,pv=rr(A);assert len(pv)==A.shape[0];R=zz((A.shape[1],A.shape[0]));R[pv]=inv(A[:,pv]);assert eq(mm(A,R),eye(A.shape[0]));return R
@lru_cache(None)
def mons(d,n=3):return [e for e in it.product(range(d+1),repeat=n) if sum(e)==d]
@lru_cache(None)
def midx(d,n=3):return {e:i for i,e in enumerate(mons(d,n))}
def poly_mul(a,d,b,e,n=3):
 c=zz(len(mons(d+e,n)));ix=midx(d+e,n)
 for i in np.flatnonzero(a):
  for j in np.flatnonzero(b):
   k=ix[tuple(x+y for x,y in zip(mons(d,n)[i],mons(e,n)[j]))];c[k]+=a[i]*b[j]
 return c
def norm(x):
 x=ar(x);return tuple(x/x[np.flatnonzero(x)[0]])
pts=[(K.one,w**a,-w**b) for a,b in [(2,2),(1,0),(0,1),(2,0),(0,2),(1,1)]]
D=ar([1,w,w*w]);ex=np.array([0,0,1,2]);offset=0
ch=lambda d:np.array([(e[1]+2*e[2])%3 for e in mons(d)])
xpol=ar([[w-1,0,0,w*w-1,0,0,0,0,0,2*w+1],[2*w+1,0,0,w+2,0,0,0,0,0,w-1],[0,0,-3*(w+1),0,3*(w+1),0,0,0,3*(w+1),0],[0,-3*(w+1),0,0,0,0,-3*(w+1),3*(w+1),0,0]])
assert rr(xpol)[0].shape[0]==4
assert not np.any(sum(poly_mul(poly_mul(v,3,v,3),6,v,3) for v in xpol))
assert eq(xpol*ar([w**int(i) for i in ch(3)])[None,:],ar([w**int(i) for i in ex])[:,None]*xpol)
# General position of six points: no collinear triple, no conic.
assert all(dm(ar(t)).det() for t in it.combinations(pts,3))
assert dm(ar([[np.prod([x[i]**e[i] for i in range(3)]) for e in mons(2)] for x in pts])).det()
# Derivative at each base point spans image of exceptional curve.
ls=[]
for (i,j),(k,l) in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))):
 for a,b in it.product(range(3),repeat=2):
  z=zz((2,4));z[0,i]=-w**a;z[0,j]=K.one;z[1,k]=-w**b;z[1,l]=K.one;ls.append(z)
ids=[]
for x in pts:
 assert not np.any(xpol@ar([np.prod([x[i]**e[i] for i in range(3)]) for e in mons(3)]))
 T=ar([[sum(v*e[j]*np.prod([x[i]**(e[i]-int(i==j)) for i in range(3)]) for v,e in zip(row,mons(3)) if e[j]) for row in xpol] for j in (1,2)])
 assert len(rr(T)[1])==2
 ids.append(next(i for i,L in enumerate(ls) if len(rr(np.vstack([T,L]))[1])==2))
assert sorted(ids)==[11,13,15,18,23,25]
print('exact Fermat anticanonical map, six exceptional lines',ids,flush=True)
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
   rows.append([comb(e[b],i)*comb(e[c],j)*x[b]**(e[b]-i)*x[c]**(e[c]-j) if e[b]>=i and e[c]>=j else 0 for e in mons(d)])
 return ar(rows)
@lru_cache(None)
def jetaction(d,k):
 B=jetbasis(k);n=len(B);T=zz((6*n,6*n))
 for a,x in enumerate(pts):
  i=next(i for i,t in enumerate(x) if t);j,l=[v for v in range(3) if v!=i];b=pts.index(norm(np.array(x)*D));lam=D[i]
  for r,(u,v) in enumerate(B):T[a*n+r,b*n+r]=lam**(d-u-v)*D[j]**u*D[l]**v
 assert eq(T@ev(d,k),ev(d,k)*np.array([w**int(a) for a in ch(d)]))
 return T
def jm(f,deg,k,r):
 K=k+r;bs=jetbasis(k);bt=jetbasis(K);n=len(bs);m=len(bt);v=(ev(deg,K)@f).reshape(6,m);M=zz((6*m,6*n))
 assert not np.any(v[:,[bt.index(q) for q in jetbasis(r)]])
 for a in range(6):
  for i,(u,vv) in enumerate(bt):
   for j,(x,y) in enumerate(bs):
    if u>=x and vv>=y:M[a*m+i,a*n+j]=v[a,bt.index((u-x,vv-y))]
 return M
def pm(f,d,e):return np.column_stack([poly_mul(f,d,v,e) for v in eye(len(mons(e)))])
# b_j coefficient of y_j in the CY bilinear.
match=[0,1,3,2];bpol=np.zeros_like(xpol)
for i,j in enumerate(match):bpol[j]=(i+1)*xpol[i]
# Relative pushforwards E1=O^4/O(-H), E2=Sym² O^4/(b O^4(-H)).
# Ext12=H0(2H E2*) = symmetric matrices a_ij in H0(2H)
# with a b=0. Ext23=H1(3R E1). Serre-dual Ext31 is
# H1((3E'-H) E1*)=H0(3E') / b.H0(3E'-H)^4.
xx=[poly_mul(xpol[i],3,xpol[j],3) for i,j in it.combinations_with_replacement(range(4),2)];assert rr(np.array(xx))[0].shape[0]==10
P=[pm(b,3,6) for b in bpol];pairs=list(it.combinations_with_replacement(range(4),2));n9=len(mons(9));M=zz((4*n9,100))
for q,(i,j) in enumerate(pairs):
 M[i*n9:(i+1)*n9,10*q:10*(q+1)]=P[j]@np.array(xx).T
 if i!=j:M[j*n9:(j+1)*n9,10*q:10*(q+1)]=P[i]@np.array(xx).T
A,afree=null(M);assert A.shape==(100,24)
aex=np.array([(int(ex[k]+ex[l])+2*offset-int(ex[i]+ex[j]))%3 for i,j in pairs for k,l in pairs])
assert eq((np.array([w**int(v) for v in aex])[:,None]*A),(A*np.array([w**int(v) for v in aex[afree]])[None,:]))
E6=ev(6,3);assert rr(E6)[0].shape[0]==28
boundary=np.column_stack([np.kron(eye(4),E6),np.vstack([jm(b,3,2,1) for b in bpol])]);QB,VB=quot(boundary);assert QB.shape==(24,144)
Gb=np.kron(np.diag([w**int(v) for v in ex]),jetaction(6,3));GB=QB@Gb@VB;assert not np.any(QB@Gb@boundary)
E12=ev(12,5);R12=rightinv(E12);K12,_=null(E12);assert K12.shape==(91,1)
E15=ev(15,6);K15,free15=null(E15);assert K15.shape==(136,10)
PB=[pm(b,3,12) for b in bpol];B15=np.column_stack([M@K12 for M in PB]);assert not np.any(E15@B15)
QT,VT=quot(B15[free15]);assert QT.shape==(6,10)
GT=QT@np.diag([w**int(v) for v in ch(15)[free15]])@VT
# Naturality: for jet rep v_j of Ext23, a_ij v_j yields jets
# in (12,5), whose evaluation map is surjective. Lift to p_i
# polynomial, f=sum b_i p_i lies in H0(15,6) because a b=0.
# Quotient f by b_i H0(12,5). Test all input boundaries.

# Precontract connecting map and multiplication; sparse exact matrix
# arithmetic avoids repeated large dense rational products.
J=[jm(v,6,3,2) for v in xx]
# C maps lifted jets to target; Echeck verifies vanishing of full f.
C=[mm(mm(QT,M[free15]),R12) for M in PB]
Vfull=np.column_stack([VB,boundary]);T=[]
CJ=[[mm(c,j) for j in J] for c in C]
for a in A.T:
 blocks=[zz((6,36)) for _ in range(4)]
 for q,(i,j) in enumerate(pairs):
  aa=a[q*10:(q+1)*10]
  blocks[j]+=sum(v*k for k,v in zip(aa,CJ[i]) if k)
  if i!=j:blocks[i]+=sum(v*k for k,v in zip(aa,CJ[j]) if k)
 v=mm(np.hstack(blocks),Vfull);assert not np.any(v[:,24:]);T.append(v[:,:24])
T=np.array(T);print('exact tensor and all boundary checks completed',flush=True)
AS=[np.flatnonzero(aex[afree]==i) for i in range(3)]
BS=[null(GB-eye(24)*w**i)[0] for i in range(3)]
TS=[null(GT-eye(6)*w**i)[0] for i in range(3)]
assert list(map(len,AS))==[8]*3 and [v.shape[1] for v in BS]==[8]*3 and [v.shape[1] for v in TS]==[2]*3
IT=inv(np.column_stack(TS));t=sp.symbols('t')
def rank(a):return len(rr(a)[1])
def det(a):return dm(a).det()
def min_indices(M):
 prev=0;last=0;out=[]
 for d in range(8):
  B=zz((8*(d+2),8*(d+1)))
  for j in range(d+1):
   B[8*j:8*j+8,8*j:8*j+8]=M[0]
   B[8*j+8:8*j+16,8*j:8*j+8]=M[1]
  h=B.shape[1]-rank(B);s=h-prev
  out += [d]*(s-last);prev=h;last=s
  if len(out)==2:return out
 raise AssertionError('minimal indices')
pencils={}
for i,j in it.product(range(3),repeat=2):
 k=(i+j)%3;V=np.array([mm(mm(IT,T[a]),BS[j]) for a in AS[i]])
 assert not np.any(np.delete(V,[2*k,2*k+1],axis=1));V=V[:,2*k:2*k+2,:].transpose(1,0,2);pencils[i,j]=V.copy()
 vals=ar([det(V[0]+a*V[1]) for a in range(9)])
 c=mm(inv(ar([[a**b for b in range(9)] for a in range(9)])),vals[:,None])[:,0]
 poly=sp.Poly(sum(K.to_sympy(v)*t**b for b,v in enumerate(c)),t,extension=K.ext.as_expr())
 print('characters',i,j,'ranks',rank(V[0]),rank(V[1]),'degree',poly.degree(),flush=True)
 if i==j:
  assert poly.is_zero and all(rank(V[0]+a*V[1])==6 for a in range(9))
  # all 7-minors deg<=7 vanish at 9 points; normal rank exactly6.
  ri=min_indices(V);li=min_indices(V.transpose(0,2,1))
  reg=6-sum(ri)-sum(li)
  print('exact singular KCF right',ri,'left',li,'regular size',reg,flush=True)
  b=null(V[0])[0][:,0];a=null(np.vstack([V[0].T,(V[1]@b)[None,:]]))[0][:,0]
  assert np.any(a) and np.any(b) and not np.any(V[0]@b) and not np.any(a@V[0]) and not (a@V[1]@b)
  print('exact all-arrow F-flat cubic witness',list(map(K.to_sympy,a)),list(map(K.to_sympy,b)),[1,0],flush=True)
 else:
  assert poly.degree()==8 and rank(V[0])==rank(V[1])==8
  fac=sp.factor_list(poly)[1]
  print('exact factor degrees/multiplicities',[(f.degree(),m) for f,m in fac],flush=True)
  for f,m in fac:
   if f.degree()!=1:continue
   root=K.from_sympy(-f.nth(0)/f.nth(1));N=mm(inv(V[1]),V[0])+eye(8)*root
   P=N.copy();nul=[]
   for d in range(1,m+1):
    h=8-rank(P);nul.append(h)
    if h==m:break
    P=mm(P,N)
   print('elementary-divisor nullity sequence',nul,flush=True)
print('PASS exact characteristic-zero Yoneda and pencil structure; higher Massey products unresolved')
