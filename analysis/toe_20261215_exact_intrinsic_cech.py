"""Characteristic-zero intrinsic cup on the *actual* integral a matrices.
Compute via Cech contraction rather than divisor interpolation. Q(omega).
Also reduces to F10009 in the same exact coordinate frame."""
import itertools as it,json,numpy as np,sympy as sp
from pathlib import Path
from collections import defaultdict
P=Path(__file__).parent
# Use certified anticanonical map and exact jet primitives, not expensive
# unrelated full Yoneda pencil calculation.
src=(P/'toe_20261211_tianyau_exact_cyclotomic_yoneda.py').read_text()
exec(src.split('# Relative pushforwards')[0])
zero=K.zero;one=K.one
def dic(v,d):return {e:c for e,c in zip(mons(d),v) if c}
def add(*ds):
 r=defaultdict(lambda:zero)
 for d in ds:
  for e,c in d.items():r[e]+=c
 return {e:v for e,v in r.items() if v}
def scale(d,k):return {e:v*k for e,v in d.items() if v*k}
def mul(a,b):
 r=defaultdict(lambda:zero)
 for e,v in a.items():
  for f,z in b.items():r[tuple(i+j for i,j in zip(e,f))]+=v*z
 return {e:v for e,v in r.items() if v}
def vec(d,n):
 assert all(min(e)>=0 and sum(e)==n for e in d)
 return np.array([d.get(e,zero) for e in mons(n)],dtype=object)
def solve(A,B):
 _,pv=rr(A);ids=rr(A.T)[1];x=zz((A.shape[1],B.shape[1]));x[pv]=inv(A[np.ix_(ids,pv)])@B[ids];assert eq(A@x,B);return x
pairs=[(0,1),(0,2),(1,2)]
bd=[dic(q,3) for q in bpol]
alphas=[]
for k in range(3):
 t={tuple(-1-int(i==k) for i in range(3)):one};a=[[{} for _ in range(4)] for _ in range(3)]
 for j in range(4):
  for e,c in mul(bd[j],t).items():
   r=next(i for i in range(3) if e[i]>=0);pair=tuple(i for i in range(3) if i!=r);a[pairs.index(pair)][j][e]=(-1)**r*c
  assert add(a[0][j],scale(a[1][j],-1),a[2][j])==mul(bd[j],t)
 alphas.append(a)
def lift(co):
 assert not add(co[0],scale(co[1],-1),co[2])
 out=[{} for _ in range(3)]
 for e in set().union(*co):
  d=[v.get(e,zero) for v in co];neg=[i for i,z in enumerate(e) if z<0];assert len(neg)<=1
  if not neg:q=[zero,d[0],d[1]]
  elif neg==[0]:q=[-d[0],zero,zero]
  elif neg==[1]:q=[zero,d[0],zero]
  else:q=[zero,zero,d[1]]
  assert [q[j]-q[i] for i,j in pairs]==d
  for i,v in enumerate(q):
   if v:out[i][e]=v
 return out
def jet(d):
 out=[]
 for q in pts:
  for i,j in jetbasis(2):
   out.append(sum((c*comb(e[1],i)*comb(e[2],j)*q[1]**(e[1]-i)*q[2]**(e[2]-j) for e,c in d.items() if e[1]>=i and e[2]>=j),zero))
 return np.array(out,dtype=object)
R0,_=null(ev(5,2));B=np.column_stack([pm(q,3,5)@R0 for q in bpol]);N,_=null(B);assert N.shape==(12,3)
secs=[[dic(v,5) for v in (R0@N[:,j].reshape(4,3).T).T] for j in range(3)]
Q,V=quot(ev(4,2));J=jetaction(4,2);G=Q@J@V
# choose H1 obstruction eigenbasis; Serre pairing uses coordinates in this basis.
rhs=[]
for i in range(3):
 z=V@null(G-eye(3)*w**i)[0][:,0];z=(z+(J@z)*w**((-i)%3)+(J@J@z)*w**((-2*i)%3))/3;rhs.append(z)
Ji=inv(np.column_stack([Q@z for z in rhs]))
def cupco(co):return Ji@Q@jet(lift(co)[0])
T=zz((3,3,3))
for i,s in enumerate(secs):
 for j,a in enumerate(alphas):T[i,j]=cupco([add(*(mul(s[k],z[k]) for k in range(4))) for z in a])
def identification(T):
 equations=[]
 for i,j,k in it.product(range(3),repeat=3):
  if j>k:continue
  Q0=zz((3,3));Q0[:,k]+=T[i,j]
  if k!=j:Q0[:,j]+=T[i,k]
  equations.append(Q0.ravel())
 M,_=null(np.array(equations));assert M.shape==(9,1)
 M=M[:,0].reshape(3,3);assert rr(M)[1]==[0,1,2];return M
M=identification(T)
def ser(a):
 q=a.to_list();return [str(t) for t in q] # descending coefficients in omega
def red(a,p=10009):
 W=next(x for x in range(2,p) if pow(x,3,p)==1)
 return sum(int(t.numerator)*pow(int(t.denominator),-1,p)*pow(W,len(a.to_list())-1-j,p) for j,t in enumerate(a.to_list()))%p
def dot(a,b):return add(*(mul(x,y) for x,y in zip(a,b)))
def evaluate(rows):
 out=[];Rinv=rightinv(ev(5,2));xx=[poly_mul(xpol[i],3,xpol[j],3) for i,j in it.combinations_with_replacement(range(4),2)]
 for a in rows:
  ap=[[None]*4 for _ in range(4)];av=ar(a['matrix_coefficients'])
  for k,(i,j) in enumerate(it.combinations_with_replacement(range(4),2)):ap[i][j]=ap[j][i]=dic(sum(x*t for t,x in zip(av[10*k:10*k+10],xx)),6)
  lifts=[]
  for al in alphas:
   co=[[dot(ap[i],z) for i in range(4)] for z in al];beta=[lift([co[k][i] for k in range(3)]) for i in range(4)]
   for i in range(4):
    cor=dic(Rinv@jet(beta[i][0]),5);beta[i]=[add(z,scale(cor,-1)) for z in beta[i]];assert not np.any(jet(beta[i][0]))
   bp=[add(*(mul(bd[i],beta[i][j]) for i in range(4))) for j in range(3)];assert bp[0]==bp[1]==bp[2]
   cor=solve(B,vec(bp[0],8)[:,None])[:,0]
   for i in range(4):
    d=dic(R0@cor[3*i:3*i+3],5);beta[i]=[add(z,scale(d,-1)) for z in beta[i]]
   assert all(not add(*(mul(bd[i],beta[i][j]) for i in range(4))) for j in range(3));lifts.append(beta)
  S=zz((3,3,3))
  for h,k in it.product(range(3),repeat=2):
   co=[]
   for idx,(i,j) in enumerate(pairs):
    alpha=alphas[h][idx];alp=alphas[k][idx]
    bh=[q[i] for q in lifts[h]];bk=[q[i] for q in lifts[k]]
    co.append(add(dot(bh,alp),dot(alpha,bk),add(*(mul(alpha[t],dot(ap[t],alp)) for t in range(4)))))
   S[h,k]=cupco(co)
  assert eq(S,S.transpose(1,0,2))
  C=defaultdict(lambda:zero)
  for j,k,l in it.product(range(3),repeat=3):C[tuple([j,k,l].count(i) for i in range(3))]+=S[j,k]@M[:,l]
  C={e:c for e,c in C.items() if c}
  print('branch',a['char'],'support',list(C),'reduction',[(e,red(c)) for e,c in C.items()],flush=True)
  out.append({'char':a['char'],'coefficients':[{'exponents':e,'Qomega':ser(c),'mod10009':red(c)} for e,c in C.items()],'YYZ':[[[ser(c) for c in row] for row in h] for h in S],'Y_to_Z':[[ser(c) for c in row] for row in M]})
 return {'field':'Q(omega), omega^2+omega+1=0','cochain':'beta_i^T alpha_prime + alpha^T beta_prime_i + alpha^T a alpha_prime','rows':out,'scope':'exact cup on intrinsic filtered component in explicit blowdown Cech frame; full remaining XZZ,YZZ,ZZZ not computed'}
def main():
 return evaluate(json.loads((P/'toe_20261215_tianyau_spectral_curve_results.json').read_text())['rows'])
if __name__=='__main__': (P/'toe_20261215_exact_intrinsic_cech_results.json').write_text(json.dumps(main(),indent=2)+'\n')
