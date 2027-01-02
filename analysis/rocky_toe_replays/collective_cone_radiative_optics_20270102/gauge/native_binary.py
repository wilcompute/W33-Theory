"""Exact S=1/2 pure kinetic induced-square ring on native labelled axial quotient."""
import numpy as np, json
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh,cg,LinearOperator
from scipy.linalg import eigh_tridiagonal
from itertools import product,combinations
from pathlib import Path
D=((0,0,0),(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1));ds={d:j for j,d in enumerate(D)}
SQ=[]
for p,q in combinations(D,2):
 for j in D:
  w=tuple(a-b for a,b in zip(p,j));k=tuple(a-b for a,b in zip(q,w))
  if not any(w) or next(x for x in w if x)<0 or k not in ds:continue
  SQ.append(((0,ds[p],1),(0,ds[q],-1),(w[0],ds[k],1),(w[0],ds[j],-1)))
assert len(SQ)==9

def cfg(L):
 out=[];inds=[0,2,3,5,6]
 for s in product([0,1],repeat=L):
  row=[]
  for x in range(L):
   a=s[x];b=s[(x-1)%L];row.append([(a<<1)|(b<<4)|sum(1<<i for i in I)for I in combinations(inds,3-a-b)])
  for v in product(*row):
   # fixed total transverse winding zero
   if sum(((u>>2)&1)-((u>>5)&1)for u in v) or sum(((u>>3)&1)-((u>>6)&1)for u in v):continue
   out.append(sum(u<<(7*x)for x,u in enumerate(v)))
 return np.array(sorted(out),dtype=np.int64)
def mat(st,L):
 rr=[];cc=[];ph=[];k=2*np.pi/L
 for x,c in product(range(L),SQ):
  p=sum(1<<(7*((x+y)%L)+i)for y,i,a in c if a==1);m=sum(1<<(7*((x+y)%L)+i)for y,i,a in c if a==-1)
  if p.bit_count()!=2 or m.bit_count()!=2 or p&m:continue
  good=np.where(((st&p)==p)&((st&m)==0))[0];dest=np.searchsorted(st,st[good]^(p|m))
  assert np.array_equal(st[dest],st[good]^(p|m))
  rr.extend(good);cc.extend(dest);rr.extend(dest);cc.extend(good)
 H=coo_matrix((-np.ones(len(rr)),(rr,cc)),shape=(len(st),len(st))).tocsr()
 assert not (H-H.T).nnz
 return H

def run(L):
 st=cfg(L);H=mat(st,L);nc,lab=connected_components(H);cnt=np.bincount(lab)
 # Because fragmentation, check all clusters' ground energies with row-degree lower bounds;
 # direct eigenvalues for candidates that could beat largest component.
 groups=np.argsort(cnt)[::-1];best=None;E=0.;tested=0;skipped=0
 for j in groups:
  ix=np.where(lab==j)[0];h=H[ix][:,ix];deg=-np.asarray(h.sum(axis=1)).ravel()
  if max(deg)<=-E+1e-11:skipped+=1;continue
  if len(ix)==1:continue
  if len(ix)<=3:
   ee,v=np.linalg.eigh(h.toarray());e=ee[0];g=v[:,0]
  else:
   ee,v=eigsh(h,k=1,which='SA',v0=np.ones(len(ix)),tol=1e-11);e=ee[0];g=v[:,0]
  tested+=1
  if e<E-1e-10: E=float(e);best=(ix,h,g)
 assert best is not None
 ix,h,g=best;g=abs(g);st=st[ix];k=2*np.pi/L
 spec=[]
 for a,b in ((2,5),(3,6)):
  f=sum(np.exp(1j*k*x)*((((st>>(7*x+a))&1)-((st>>(7*x+b))&1)).astype(float))for x in range(L))/np.sqrt(2*L)
  f-=np.dot(g*g,f);src=f*g;weight=np.vdot(src,src).real
  if weight<1e-13:continue
  A=h-E*coo_matrix((np.ones(len(g)),(np.arange(len(g)),np.arange(len(g)))),shape=h.shape).tocsr()
  m1=np.vdot(src,A@src).real
  # ground rank-one regularization, leaves orthogonal probe unchanged
  M=LinearOperator(A.shape,matvec=lambda v:A@v+g*np.dot(g,v),dtype=complex)
  u,info=cg(M,src,rtol=1e-11,maxiter=3000);assert info==0
  chi=2*np.vdot(src,u).real
  # exact probe-seeded finite Krylov up to residual tolerance
  nrm=np.sqrt(weight);v=src/nrm;old=np.zeros_like(v);bb=0;al=[];be=[];Q=[]
  for it in range(70):
   Q.append(v);w=A@v-bb*old;aa=np.vdot(v,w).real;w-=aa*v
   for _ in range(2):
    for q in Q:w-=q*np.vdot(q,w)
   al.append(aa);bb=np.linalg.norm(w)
   if bb<1e-12 or it==69:break
   be.append(bb);old=v;v=w/bb
  ev,U=eigh_tridiagonal(al,be);ww=U[0]**2*weight
  assert abs(ww@ev-m1)<1e-9 and abs(2*sum(ww/ev)-chi)<1e-7
  spec.append(dict(variance=float(weight),m1=float(m1),chi=float(chi),mean=float(m1/weight),harmonic_mean=float(2*weight/chi),m1_over_khat2=float(m1/(4*np.sin(k/2)**2)),low_poles=[[float(e),float(w),float(w/weight)]for e,w in zip(ev,ww)if w/weight>1e-4][:10]))
 return dict(L=L,states=int(H.shape[0]),components=int(nc),largest=int(cnt.max()),ground_component=len(g),tested=tested,lower_bound_skipped=skipped,E=E,k=float(k),transverse=spec)
if __name__=='__main__':
 out=[]
 for L in (2,3,4,5):
  r=run(L);out.append(r);print('L',L,r,flush=True);Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
