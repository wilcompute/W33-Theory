"""Exact rational polynomial primitives and triple-product obstruction.
Uses degree-three exterior monad row-zero quotient; full cohomology question handled separately."""
from rational_spectrum import *
from rational_up import Y,Q,u,quotient_free
from collections import defaultdict
def sparse_matrix(rows,n):
 return s.SparseMatrix(len(rows),n,{(i,j):v for i,r in enumerate(rows)for j,v in r.items()if v})
def reduced(rows,n):
 A=sparse_matrix(rows,n);M=DomainMatrix.from_Matrix(A,fmt='sparse'); R,piv=M.rref();return R.to_Matrix(),list(piv)
def rem(v,R,piv):
 if piv:v=v-s.ones(1,1)*0 if False else v
 return v-s.Matrix([[v[j]for j in piv]])*R[:len(piv),:] if piv else v
def rem_sparse(v,R,piv,n):
 a=s.zeros(1,n)
 for j,z in v.items():a[j]=z
 return rem(a,R,piv)
def vector(row,n):
 a=s.zeros(1,n)
 for i,v in row.items():a[i]=v
 return a
# Extract actual H1 wedge² bar reps on row0.
def bars(ch):
 T=basis(S1,ch);S=basis(S2,ch);n,m=len(T),len(S)
 ix={x:i for i,x in enumerate(T)}
 R=relations(S1,ch)+imrows(S0,S1,d0,ch); rr,piv=reduced(R,n)
 I=relations(S2,ch);ir,ip=reduced(I,m);M=[rem_sparse(x,ir,ip,m)for x in imrows(S1,S2,d1,ch)]
 # imrows ordered by S1 basis, so rows correspond exactly T.
 mat=s.Matrix.vstack(*M)
 N=DomainMatrix.from_Matrix(mat.T).nullspace().to_Matrix()
 out=[]
 for a in N.tolist():
  v=rem(s.Matrix([a]),rr,piv)
  if not any(v):continue
  q=next(i for i,x in enumerate(v)if x);v=v/v[q]
  rr=s.Matrix.vstack(rr[:len(piv),:]-rr[:len(piv),q]*v,v)
  piv.append(q);out.append({T[i]:v[i]for i in range(n)if v[i]})
 return out
# Direct H2 wedge3 row0: S1' = B∧B C + A C², S2'=B C², S3'=C³.
T1=[((i,j),db[i]+db[j]+2,sb[i]+sb[j]+c)for i,j in pr]+[('ACC',3,2*c)]
T2=[(j,db[j]+4,sb[j]+2*c)for j in range(7)]
T3=[('CCC',6,3*c)]
dt1={(i,j):[(j,f[i],1),(i,f[j],-1)]for i,j in pr};dt1['ACC']=[(j,g[j],1)for j in range(7)]
dt2={j:[('CCC',f[j],1)]for j in range(7)}
quot={}
for ch in range(3):
 print('char',ch,file=__import__('sys').stderr,flush=True)
 M=basis(T2,ch);ix={v:i for i,v in enumerate(M)};n=len(M)
 rows=relations(T2,ch)+imrows(T1,T2,dt1,ch)
 R,piv=reduced(rows,n);free=[i for i in range(n)if i not in piv]
 # Compute outgoing rank on quotient free reps; source relation ideal etc.
 target=basis(T3,ch);ir,ip=reduced(relations(T3,ch),len(target));out=imrows(T2,T3,dt2,ch)
 O=[rem_sparse(out[i],ir,ip,len(target))for i in free]
 out_rank=DomainMatrix.from_Matrix(s.Matrix.vstack(*O)).rank()if O else 0
 quot[ch]=(M,ix,R,piv,free)
 print('quotient',ch,'dim',len(free),'closed',len(free)-out_rank,file=__import__('sys').stderr,flush=True)
def repr_prod(bpoly, qmono,ch):
 M,ix,R,piv,free=quot[ch];d={}
 for (j,m),v in bpoly.items():
  ind=ix[j,add(m,qmono)];d[ind]=d.get(ind,0)+v
 remv=rem_sparse(d,R,piv,len(M));return s.Matrix([[remv[i]for i in free]])
# All QQ pair products are exact, since H2 wedge² row0 char1 vanishes.
# Choose polynomial primitive h_ij in BC at char1 modulo defining cubics.
ch=1;T=basis(S1,ch);S=basis(S2,ch);ix={v:i for i,v in enumerate(S)}
I=relations(S2,ch);Arows=imrows(S1,S2,d1,ch)+I
A=sparse_matrix(Arows,len(S)).T
h={}
for i,j in itertools.combinations_with_replacement(range(3),2):
 b=s.zeros(len(S),1);b[ix['CC',add(Q[i],Q[j])]]=1
 sol,par=A.gauss_jordan_solve(b);sol=sol.subs({x:0 for x in par});assert A*sol==b
 h[i,j]=h[j,i]={T[k]:sol[k]for k in range(len(T))if sol[k]}
b1=bars(1);b0=bars(0)
assert len(b1)==3 and len(b0)==4
# Classes Qd, whose annihilator is the actual lepton subspace if their span is one.
qd=[repr_prod(b,q,0)for b in b1 for q in Q]
qd_rank=s.Matrix.vstack(*qd).rank()
# Associator from two choices of exact QQ primitive: (h_ij Q_k-Q_i h_jk).
mats=[];triples=[]
for i,j,k in itertools.product(range(3),repeat=3):
 a=repr_prod(h[i,j],Q[k],0)-repr_prod(h[j,k],Q[i],0)
 mats.append(a);triples.append((i,j,k))
base=s.Matrix.vstack(*qd);extra=s.Matrix.vstack(*qd,*mats)
# U d classes: if zero already in this quotient, exotic udd vanishes exactly.
ud=[repr_prod(b,q,2)for b in b1 for q in u]
# RRRR counterpart: u e products have bundle character1, same exact
# primitive solve. Their antisymmetrized triple associator pairs with d.
e_basis=quotient_free(0)
hh={}
for i,j in itertools.product(range(3),repeat=2):
 b=s.zeros(len(S),1);b[ix["CC",add(u[i],e_basis[j])]]=1
 sol,par=A.gauss_jordan_solve(b);sol=sol.subs({x:0 for x in par});assert A*sol==b
 hh[i,j]={T[k]:sol[k]for k in range(len(T))if sol[k]}
rrm=[]
for i,j,k in itertools.product(range(3),repeat=3):
 r=repr_prod(hh[i,j],u[k],2)-repr_prod(hh[k,j],u[i],2)
 rrm.append(r)
out=dict(quotient_dims={str(ch):len(quot[ch][-1])for ch in range(3)},Qd_rank=qd_rank,Ud_rank=s.Matrix.vstack(*ud).rank(),RRRR_associator_rank=s.Matrix.vstack(*rrm).rank(),Massey_rank=s.Matrix.vstack(*mats).rank(),Massey_plus_Qd_rank=extra.rank(),first_outside=next((list(t)for t,a in zip(triples,mats)if s.Matrix.vstack(base,a).rank()>qd_rank),None),mass_basis='raw polynomial cohomology, not harmonic normalized')
if __name__=="__main__":print(json.dumps(out,indent=2))
