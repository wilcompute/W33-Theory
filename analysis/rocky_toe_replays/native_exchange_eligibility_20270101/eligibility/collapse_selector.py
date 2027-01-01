"""Exact native band collapse certificate and prime-sector comparison."""
import itertools as it,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.special import logsumexp
from hex_records import EDGES
from flat_records import frame
RES=frame(EDGES[0])[2]
Q=F(9,17)
def sqrtint(x,d=40):
 P=10**d;a=math.isqrt(x.numerator*P*P//x.denominator)
 return F(a,P),F(a+1,P)
def moments(K,axes):
 # Exact integer walk counters in periodic box longer than max walk displacement.
 # For each of 7 line roots, all walks through length 2K. Count fits int64.
 n=2*K+1;assert 3**(2*K)<2**63
 shape=(14,)+(n,)*len(axes);routes=[]
 for i,(a,b)in enumerate(EDGES):
  axis=axes.index(RES.index(i))if i in RES and RES.index(i)in axes else None
  routes.append((a,b,axis))
 M=[0]*(K+1)
 for root in range(7,14):
  u=np.zeros(shape,dtype=np.int64);u[(root,)+(0,)*len(axes)]=1
  M[0]+=1
  for s in range(1,2*K+1):
   v=np.zeros_like(u)
   for a,b,k in routes:
    if k is None:v[b]+=u[a];v[a]+=u[b]
    else:v[b]+=np.roll(u[a],1,axis=k);v[a]+=np.roll(u[b],-1,axis=k)
   u=v
   if not s%2:M[s//2]+=int(u[(root,)+(0,)*len(axes)])
 assert M[:3]==[7,21,105]
 return M
def cert(K,axes):
 M=moments(K,axes)
 mu=[sum(F(math.comb(k,j))*F(2,9)**j*(-1)**(k-j)*M[j]for j in range(k+1))for k in range(K+1)]
 assert all(abs(x)<=7 for x in mu)
 coeff=F(1);S=mu[0]
 for k in range(1,K+1):
  coeff*=F(3-2*k,2*k);S+=coeff*Q**k*mu[k]
 tail=7*Q**(K+1)/(1-Q);lo,hi=sqrtint(F(17,8))
 interval=(-hi*(S+tail),-lo*(S-tail))
 return interval,dict(axes=axes,moments=M,K=K,interval=[float(x)for x in interval],
  exact_interval=[str(x)for x in interval],width=float(interval[1]-interval[0]))
def normal(p):
 return np.array([(0,)*j+(1,)+tail for j in range(3)for tail in it.product(range(p),repeat=2-j)])
def energy(k):
 shape=k.shape[:-1];k=k.reshape(-1,3);B=np.zeros((len(k),7,7),complex)
 for i,(a,b)in enumerate(EDGES):
  B[:,a,b-7]=np.exp(1j*k[:,RES.index(i)])if i in RES else 1
 return (-np.sqrt(1+np.linalg.eigvalsh(B.conj().transpose(0,2,1)@B)/4).sum(axis=1)).reshape(shape)
def vectors(R):
 return np.array([v for v in it.product(range(-R,R+1),repeat=3)
 if 0<sum(map(abs,v))<=R and next(x for x in v if x)!=-abs(next(x for x in v if x))],dtype=int)
def prime_rows(p):
 a=normal(p);V=vectors(3);S=(a@V.T)%p==0
 en=[]
 for a0 in np.array_split(a,max(1,len(a)//128)):
  k=(2*np.pi/p)*a0[:,None,:]*np.arange(p)[None,:,None]
  en.extend(energy(k).mean(axis=1))
 e=np.array(en);r=[]
 for beta in (0.,1.,10.,100.):
  w=-beta*p*e;z=logsumexp(w)
  r.append(dict(beta=beta,mean_band=float(np.exp(w-z)@e),
   probs_no_relation=[float(np.exp(logsumexp(w[~np.any(S[:,np.sum(abs(V),axis=1)<=R],axis=1)])-z))for R in (1,2,3)]))
 return dict(prime=p,kernels=len(a),emin=float(e.min()),emax=float(e.max()),
  rows=r)
def main():
 K=19;ints=[];records=[]
 for axes in ((0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)):
  x,row=cert(K,axes);ints.append(x);records.append(row)
 diff=ints[-1][0]-ints[0][1];assert diff>F(8,1000)
 # Distinct connected prime kernels: for any two pairs not sharing one
 # supplied short relation endpoint Hamming gap >= p/||w||_1.
 ham=[]
 for p in (31,127,509,2039):
  m=int(round(p**(1/3)))
  while m**3>p:m-=1
  while (m+1)**3<=p:m+=1
  a=np.array([1,5%p,13%p])
  seen={};v=None
  for x in it.product(range(m+1),repeat=3):
   r=int(np.dot(a,x)%p)
   if r in seen:v=np.array(x)-np.array(seen[r]);break
   seen[r]=x
  assert v is not None and v@a%p==0 and np.any(v)
  b=next(np.array(z)for z in normal(p)if np.dot(z,v)%p!=0)
  # Explicit random relabelings on both systems; no accidental shared coordinate assumption.
  rng=np.random.default_rng(2027+p);maxd=[]
  I=np.arange(p)
  for _ in range(4):
   k=rng.permutation(p);inv=np.argsort(k);qa=[(I+x)%p for x in a];qb=[k[(inv+x)%p]for x in b]
   ds=[np.count_nonzero(x!=y)for x,y in zip(qa,qb)]
   assert int(abs(v)@ds)>=p
   maxd.append(int(max(ds)))
  ham.append(dict(prime=p,short_relation=v.tolist(),differing_kernel=b.tolist(),universal_max_entry_hamming_lower=p/int(abs(v).sum()),label_control=maxd,share_fraction=(p+1)/(p*p+p+1)))
 out=dict(rational_band_certs=records,collapse_advantage_lower=float(diff),
  quotient_hamming_controls=ham,prime_gibbs_rows=[prime_rows(p)for p in (13,31,61)])
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print('PASS energy intervals',[(x['axes'],x['interval'])for x in records],'advantage',float(diff))
if __name__=='__main__':main()
