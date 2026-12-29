"""Native collision channel: exact exponent-three two-step boundary."""
import itertools,numpy as np,json
from prior_magic_pair import group
def program_map(rho,ad,su,A):
 n=len(A);B=np.zeros((n,n),complex)
 # x,j -> x-2j, x-j as an actual reversible map.
 for x,y in itertools.product(range(n),repeat=2):
  for u in range(n):
   v=ad[u,su[y,x]]
   B[su[x,ad[u,u]],su[y,ad[v,v]]]+=A[x,y]*rho[u,v]
 return B
def exact_two(ds,ridx):
 g,ad,su,half,ch=group(ds);n=len(g);r=ridx
 # rational scaled state rho = (|0>+|r>)(<0|+<r|)/2.
 # J scaled by 4n -> integral, calculate square by explicit matrix-unit paths.
 terms={}
 def act(x,y):
  for u,v in itertools.product((0,r),repeat=2):
   if su[x,u]==su[y,v]:
    yield su[x,ad[u,u]],su[y,ad[v,v]]
 for x,y in itertools.product(range(n),repeat=2):
  for u,v in act(x,y):
   for a,b in act(u,v):
    key=(x*n+a,y*n+b);terms[key]=terms.get(key,0)+1
 J=np.zeros((n*n,n*n),dtype='int64')
 for (i,j),v in terms.items():J[i,j]=v
 T=J.reshape(n,n,n,n).transpose(0,3,2,1).reshape(n*n,n*n)
 order=next(i for i in range(1,n+1) if np.all((i*g[r])%ds==0))
 if order>3:
  # one disjoint negative block for every x; check whole row action.
  for x in range(n):
   p=x*n+su[x,r];q=ad[x,r]*n+su[x,ad[r,r]]
   v=np.zeros(n*n,dtype='int64');v[p]=1;v[q]=-1
   assert np.array_equal(T@v,-v)
 else:
  assert order==3
 return dict(group=ds,n=n,programLabel=g[r].tolist(),order=order,exactNegativeMultiplicityLower=(n if order>3 else 0),negativeEigenvalue=(f'-1/{4*n}' if order>3 else None),supportEntries=len(terms),numericalPTMin=float(np.linalg.eigvalsh(T/(4*n)).min()))
def direct_checks(ds):
 g,ad,su,ha,ch=group(ds);n=len(g)
 rng=np.random.default_rng(845)
 c=rng.normal(size=n)+1j*rng.normal(size=n);c/=np.linalg.norm(c);p=np.outer(c,c.conj())
 # check exact linear permutation and unitary, arbitrary program and coherent inputs.
 seen=set()
 for x,j in itertools.product(range(n),repeat=2):
  y=su[x,ad[j,j]];e=su[x,j];assert (y,e) not in seen;seen.add((y,e))
 # native Choi is pair state
 from prior_magic_pair import pair
 J=np.zeros((n*n,n*n),complex)
 for x,y in itertools.product(range(n),repeat=2):
  A=np.zeros((n,n),complex);A[x,y]=1
  J[x*n:(x+1)*n,y*n:(y+1)*n]=program_map(p,ad,su,A)/n
 err=np.max(abs(J-pair(p,ad,su)));assert err<1e-14
 return dict(group=ds,permutationEntries=len(seen),choiResidual=float(err))
if __name__=='__main__':
 print(json.dumps(dict(exact=[exact_two(ds,1) for ds in ([3],[5],[7],[9],[11],[15],[3,3],[3,9])],dilation=[direct_checks(d) for d in ([3],[5],[9],[3,3])]),indent=2))
