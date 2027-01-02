"""Independent exact finite-field tensor flattenings and price-direction audit."""
import json,itertools
from pathlib import Path
import numpy as np
D=json.loads(Path(__file__).with_name('physical_inputs.json').read_text())
def rr(A,p):
 A=np.array(A,dtype=np.int64).copy()%p;r=0;pi=[]
 for j in range(A.shape[1]):
  z=np.flatnonzero(A[r:,j])
  if not len(z):continue
  k=r+z[0];A[[r,k]]=A[[k,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p;v=A[:,j].copy();v[r]=0;A=(A-v[:,None]*A[r])%p;r+=1;pi.append(j)
  if r==len(A):break
 return A[:r],pi
def rk(A,p):return len(rr(A,p)[1])
def null(A,p):
 R,pi=rr(A,p);n=np.shape(A)[1];N=[]
 for c in range(n):
  if c in pi:continue
  q=np.zeros(n,np.int64);q[c]=1
  for i,j in enumerate(pi):q[j]=-R[i,c]%p
  N.append(q)
 return np.array(N,dtype=np.int64).reshape(-1,n)
rows=[]
for x in D['slow']:
 p=x['prime'];U=np.array(x['tables']['U']);M=np.array(x['tables']['down']);C=np.array(x['tables']['ueu']);T=np.stack([C[:,i,j,:]for i,j in itertools.combinations(range(3),2)],1)
 ranks=[rk(np.moveaxis(T,j,0).reshape(3,-1),p)for j in range(3)]
 assert not ((C+C.transpose(0,2,1,3))%p).any()
 # Right down null direction exactly annihilates UuDe tensor
 nd=null(M,p);nu=null(U,p)
 d=bool((np.einsum('eijd,ad->eija',C,nd)%p).any());u=bool((np.einsum('eijd,ai->eajd',C,nu)%p).any())
 rows.append(dict(support=x['support'],seed=x['seed'],rank_up=rk(U,p),rank_down=rk(M,p),wedge_tensor_multilinear_ranks=ranks,down_null_dimension=len(nd),up_null_dimension=len(nu),couples_down_null=d,couples_up_null=u,QQQL_nonzero=bool(np.array(x['tables']['qqql']).any())))
R=np.array([[-1,0,0,-1,1,0,1],[0,-1,0,-1,0,0,2]])
price=[]
for x in D['price']:
 ex=R@np.array(x['power']);a,b=x['rows'][0],x['rows'][-1]
 slope=np.log(b['ct']/a['ct'])/np.log(b['k']/a['k']);partner=b['low'][1]/a['low'][1]
 price.append(dict(name=x['name'],invariant_powers=ex.tolist(),coordinate_only=not ex.any(),charm_log_slope=slope,colored_partner_proxy_ratio_100=partner))
print(json.dumps(dict(proton=rows,price=price,price_coordinate_only=sum(x['coordinate_only']for x in price)),indent=2))
