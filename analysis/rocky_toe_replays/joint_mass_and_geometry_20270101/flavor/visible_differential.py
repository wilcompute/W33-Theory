"""Exact Q Cech-Koszul higher differential for visible wedge^3.
Computes rank/cup product alignment in the actual lifted bundle."""
from rational_massey import *
from fractions import Fraction as Fq
from functools import lru_cache
from collections import defaultdict
import sys
fp=[{m:Fq(v)for m,v in a.items()}for a in f];gp=[{m:Fq(v)for m,v in a.items()}for a in g];ps=[{m:Fq(v)for m,v in a.items()}for a in p]
@lru_cache(None)
def labels3(r):
 return [(a,B,c)for a in range(4)for c in range(4-a)for B in itertools.combinations(range(7),3-a-c)if c-a==r]
def monlab(l):
 a,B,c0=l;return -a+sum(db[i]for i in B)+2*c0, sum(sb[i]for i in B)-c0
@lru_cache(None)
def edges(r,l,k,kl):
 a,B,c0=l;R=[]
 if a:
  for i in range(7):
   if i not in B:
    sg=(-1)**sum(j<i for j in B)
    R.extend((r+1,(a-1,tuple(sorted(B+(i,))),c0),k,kl,m,a*sg*v)for m,v in gp[i].items())
 for tst,i in enumerate(B):
  R.extend((r+1,(a,B[:tst]+B[tst+1:],c0+1),k,kl,m,(-1)**tst*v)for m,v in fp[i].items())
 if k==-2:
  for j,poly,sg in [(0,ps[1],-1),(1,ps[0],1)]:
   R.extend((r,l,-1,j,m,v*sg*(-1 if r%2 else 1))for m,v in poly.items())
 elif k==-1:R.extend((r,l,0,0,m,v*(-1 if r%2 else 1))for m,v in ps[kl].items())
 return R
@lru_cache(None)
def negmask(m):return sum(1<<i for i,a in enumerate(m)if a<0)
def verify_d2():
 count=0
 for r in range(-3,4):
  for l in labels3(r):
   for k,kl in [(-2,0),(-1,0),(-1,1),(0,0)]:
    d=defaultdict(Fq)
    for rr,ll,kk,jj,m,v in edges(r,l,k,kl):
     for r2,l2,k2,j2,n,w in edges(rr,ll,kk,jj):d[r2,l2,k2,j2,add(m,n)]+=v*w
    assert not any(d.values());count+=1
 return count
def b5(a,ch):
 B=[]
 for r in range(-3,4):
  k=a-r
  if k not in [-2,-1,0]:continue
  for l in labels3(r):
   d,w=monlab(l)
   for kl in range(2 if k==-1 else 1):
    for m in mons(-d-3*k-6):
     ex=tuple(-1-v for v in m)
     if (wt(ex)+w)%3==ch:B.append((r,l,k,kl,ex,63))
 return B
def matr(S,T):
 ix={v:i for i,v in enumerate(T)};A=s.zeros(len(T),len(S))
 for j,(r,l,k,kl,ex,I)in enumerate(S):
  for rr,ll,kk,jj,m,v in edges(r,l,k,kl):
   e=add(ex,m)
   if negmask(e)==63:
    z=(rr,ll,kk,jj,e,63);A[ix[z],j]+=s.Rational(v)
 return A
def initial(ch):
 S=b5(-4,ch);T=b5(-3,ch);U=b5(-5,ch)
 A=matr(S,T);B=matr(U,S);assert A*B==s.zeros(A.rows,B.cols)
 rr=B.columnspace();rk=len(rr);out=[]
 for v in A.nullspace():
  if s.Matrix.hstack(*rr,v).rank()>len(rr):
   rr.append(v);out.append({a:Fq(b)for a,b in zip(S,v)if b})
 return out,dict(source_matrices=[list(B.shape),list(A.shape)],cycle_dimension=len(A.nullspace()),boundary_dimension=rk)
def dh(vec,h=True):
 out=defaultdict(Fq)
 for (r,l,k,kl,ex,I),a in vec.items():
  for rr,ll,kk,jj,m,b in edges(r,l,k,kl):
   e=add(ex,m);N=negmask(e)
   if h:
    if N==63:continue
    t=((~N)&63)&-((~N)&63)
    if not I&t:continue
    J=I^t;sg=(-1)**((I&(t-1)).bit_count())
    if not J:continue
   else:
    if N or I!=1:continue
    J=I;sg=1
   out[rr,ll,kk,jj,e,J]+=a*b*sg
 return {k:v for k,v in out.items()if v}
def run(ch):
 starts,meta=initial(ch);print('start',ch,len(starts),meta,file=sys.stderr,flush=True)
 M,ix,R,piv,free=quot[ch];vs=[];sizes=[]
 for v in starts:
  ss=[]
  for _ in range(5):
   v=dh(v);ss.append(len(v))
  v=dh(v,False);ss.append(len(v));sizes.append(ss)
  d={}
  for (r,l,k,kl,ex,I),a in v.items():
   if r==2 and k==0:
    a0,B,c0=l;assert a0==0 and len(B)==1 and c0==2
    j=ix[B[0],ex];d[j]=d.get(j,0)+s.Rational(a)
  z=rem_sparse(d,R,piv,len(M));vs.append(s.Matrix([[z[i]for i in free]]));print(ss,file=sys.stderr,flush=True)
 span=s.Matrix.vstack(*vs)if vs else s.zeros(0,len(free))
 d_rank=span.rank()
 if ch==0:
  C=s.Matrix.vstack(*qd);AA=s.Matrix.vstack(*mats)
  meta.update(differential_rank=d_rank,Qd_surviving_rank=s.Matrix.vstack(span,C).rank()-d_rank,Massey_surviving_rank=s.Matrix.vstack(span,AA).rank()-d_rank,Massey_plus_Qd_surviving_rank=s.Matrix.vstack(span,C,AA).rank()-d_rank)
  SR,spiv=span.rref();rQ=next(rem(C[i,:],SR,list(spiv))for i in range(C.rows)if any(rem(C[i,:],SR,list(spiv))))
  j=next(i for i,a in enumerate(rQ)if a)
  coeff=[rem(C[i,:],SR,list(spiv))[j]/rQ[j]for i in range(C.rows)]
  dmat=s.Matrix(3,3,coeff);meta.update(down_matrix=[[str(v)for v in dmat.row(i)]for i in range(3)],down_rank=dmat.rank())
  L=s.Matrix.vstack(span,C);LR,lpiv=L.rref(); mats_e=[]
  for e in e_basis:
   E=s.Matrix.vstack(*[repr_prod(b,e,0)for b in b0])
   Pj=s.Matrix.vstack(*[rem(E[i,:],LR,list(lpiv))for i in range(E.rows)])
   mats_e.append(Pj)
  meta.update(e_times_bar_projected_ranks=[x.rank()for x in mats_e],lepton_rank=s.Matrix([list(x)for x in mats_e]).rank())
 elif ch==2:
  AA=s.Matrix.vstack(*rrm);meta.update(differential_rank=d_rank,RRRR_surviving_rank=s.Matrix.vstack(span,AA).rank()-d_rank,first_nonzero_RRRR=next((list(t)for t,a in zip(itertools.product(range(3),repeat=3),rrm)if s.Matrix.vstack(span,a).rank()>d_rank),None))
 return dict(ch=ch,source_dimension=len(starts),history_sizes=sizes,**meta)
ncheck=verify_d2()
out=[run(0),run(2)]
print(json.dumps(dict(chain_d2_checks=ncheck,rows=out),indent=2))
