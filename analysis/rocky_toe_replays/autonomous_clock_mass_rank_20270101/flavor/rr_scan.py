import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).with_name("upstream")))
import toe_pass13203_bicubic as G,toe_pass13203_down as D,toe_pass13203_members as E,toe_pass13194_four as F
import toe_pass13203_quartic as S
import numpy as np,itertools,json,sys,time
def build(s,p,seed):
 D.P=E.P=p;G.prime(p);return D.build(s,2,seed)
def rr(v):
 # exact polynomial representation: ten bases chosen from quotient free.
 P=F.P;tens={}
 for ch in range(3):
  ix,A,pv,fr=v.ten(ch);T=list(ix);tens[ch]=[T[i][1]for i in fr]
 Q,u,e=tens[2],tens[1],tens[0]
 if [len(Q),len(u),len(e)]!=[3]*3:return None
 # QQ and ue lie in C² char1, solve output relation plus ideal.
 src,tgt=v.BC(),v.C2();ix=v.space(tgt,1);rows,lab=v.image(src,{("b",j):[("cc",v.f[j])]for j in range(7)},1,ix)
 N=len(rows);R=np.array(rows+v.ideal(tgt,1,ix),np.int64);A=R.T.copy();num=A.shape[0];allmono=list(ix)
 def prod(a,b):
  y=np.zeros(num,np.int64);y[ix["cc",F.add(a,b)]]=1;return y
 U=np.stack([prod(a,b)for a in u for b in e],axis=1)
 M=np.hstack([A,U]);B,piv=F.rref(M)
 if any(j>=A.shape[1]for j in piv):return dict(no_primitive=True)
 X=np.zeros((A.shape[1],9),np.int64)
 for i,j in enumerate(piv):X[j]=B[i,A.shape[1]:]
 assert np.all((A@X-U)%P==0)
 prim=[{(lab[i][0][1],lab[i][1]):int(X[i,j])for i in range(N)if X[i,j]}for j in range(9)]
 # row-zero B C² in char2 modulo incoming/ideal.
 ix,A,pv,fr=v.three(2);n=len(ix)
 def product(poly,q):
  x=np.zeros(n,np.int64)
  for (i,m),w in poly.items():x[ix[("b",i),F.add(m,q)]]=(x[ix[("b",i),F.add(m,q)]]+w)%P
  return (x-x[pv]@A)%P
 assoc=[]
 for i,j,k in itertools.product(range(3),repeat=3):
  assoc.append((product(prim[3*i+j],u[k])-product(prim[3*k+j],u[i]))%P)
 # physical pairing class not necessarily whole row0 after d4.
 R=np.array(assoc,np.int64);rank=F.rank(R.copy()); non=[list(t)for t,r in zip(itertools.product(range(3),repeat=3),R)if r.any()]
 # Same-candidate cubic u x d classes in identical row-zero quotient.
 bars=v.bars(1);dp=[D.comp(b)for b in bars];ud=[]
 for b in dp:
  poly={(i,m):c for i,f in enumerate(b)for m,c in f.items()}
  for q in u:ud.append(product(poly,q))
 ud_rank=F.rank(np.array(ud,np.int64).copy())if ud else 0
 return dict(rank=int(rank),nonzero=non,Ud_rank=int(ud_rank),d_count=len(bars))
