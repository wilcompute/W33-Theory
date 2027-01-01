"""Basis-fixed Fubini-Study polynomial quotient comparator, NOT HYM kinetic metric."""
from rational_spectrum import *
from rational_up import Y,Q,u,quotient_free
import numpy as np, math
from fractions import Fraction
def sparse_matrix(rows,n):
 return s.SparseMatrix(len(rows),n,{(i,j):v for i,r in enumerate(rows)for j,v in r.items()if v})
def reduced(rows,n):
 A=sparse_matrix(rows,n);M=DomainMatrix.from_Matrix(A,fmt='sparse');R,piv=M.rref();return R.to_Matrix(),list(piv)
def rem(v,R,piv):
 return v-s.Matrix([[v[j]for j in piv]])*R[:len(piv),:] if piv else v
def rem_sparse(v,R,piv,n):
 a=s.zeros(1,n)
 for j,z in v.items():a[j]=z
 return rem(a,R,piv)
def bars(ch):
 T=basis(S1,ch);S=basis(S2,ch);n,m=len(T),len(S)
 ix={x:i for i,x in enumerate(T)}
 R=relations(S1,ch)+imrows(S0,S1,d0,ch);rr,piv=reduced(R,n)
 I=relations(S2,ch);ir,ip=reduced(I,m);M=[rem_sparse(x,ir,ip,m)for x in imrows(S1,S2,d1,ch)]
 N=DomainMatrix.from_Matrix(s.Matrix.vstack(*M).T).nullspace().to_Matrix();out=[]
 for a in N.tolist():
  v=rem(s.Matrix([a]),rr,piv)
  if not any(v):continue
  q=next(i for i,x in enumerate(v)if x);v=v/v[q]
  rr=s.Matrix.vstack(rr[:len(piv),:]-rr[:len(piv),q]*v,v)
  piv.append(q);out.append(v)
 return T,s.Matrix.vstack(*out),R
def FSweight(m):
 # Haar integral of |z^m|² on unit sphere S11:
 # lim projective invariant norm under Fubini-Study volume.
 return s.Rational(math.factorial(5)*math.prod(math.factorial(x)for x in m),math.factorial(5+sum(m)))
def gram(T,V,R):
 G=s.diag(*[FSweight(m)for _,m in T]);B,piv=reduced(R,len(T));B=B[:len(piv),:]
 K=V*G*V.T
 if B.rows:
  C=V*G*B.T;K-=C*(B*G*B.T).inv()*C.T
 assert K.det()>0
 return K
def ten_gram(ch):
 T=basis(C,ch);I={m:i for i,(_,m)in enumerate(T)};V=s.zeros(3,len(T))
 for i,m in enumerate(quotient_free(ch)):V[i,I[m]]=1
 return gram(T,V,imrows(B,C,ten,ch))
KQ=ten_gram(2);KU=ten_gram(1);T,V,R=bars(1);KD=gram(T,V,R)
# Same rational down raw matrix as previous exact visible differential.
D=s.Matrix([[0,1,-s.Rational(36176366582339976,621449761894727)],[0,s.Rational(7536743037987495,621449761894727),0],[0,0,0]])
def array(A):return np.array(A.tolist(),float)
def sqrt(K,exponent):
 l,U=np.linalg.eigh(array(K));assert min(l)>0;return (U*l**exponent)@U.T
def calc(U,D,KQ,KU,KD):
 A=sqrt(KU,-.5)@array(U.T)@sqrt(KQ,-.5)
 B=sqrt(KD,-.5)@array(D)@sqrt(KQ,-.5)
 _,su,VU=np.linalg.svd(A);_,sd,VD=np.linalg.svd(B)
 # reorder light first, then middle and heavy.
 V=VU[::-1]@VD[::-1].T
 return dict(up_singular_ratios=(su/su.max()).tolist(),down_singular_ratios=(sd/sd.max()).tolist(),CKM_abs=np.abs(V).tolist(),Q_kinetic_condition=float(np.linalg.cond(array(KQ))),u_kinetic_condition=float(np.linalg.cond(array(KU))),d_kinetic_condition=float(np.linalg.cond(array(KD))))
def rows(A):return [[str(x)for x in A.row(i)]for i in range(A.rows)]
out=dict(grams=dict(Q=rows(KQ),u=rows(KU),d=rows(KD)),orthonormal_raw=calc(Y,D,s.eye(3),s.eye(3),s.eye(3)),ambient_FS_quotient=calc(Y,D,KQ,KU,KD),basis='same polynomial free-column and bar quotient bases as prior rational packet',metric_boundary='ambient P5 monomial metric induced on algebraic quotient; not CY Ricci-flat/HYM or harmonic kinetic norm')
print(json.dumps(out,indent=2))
