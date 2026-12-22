import itertools,json
from collections import Counter
# n matter sites, n logical flux bits (boundary + internal edges), each encoded in 3 rails.
def parity(x):return x.bit_count()%2
def syn(n,x,z):
 gauss=[]
 for i in range(n):
  mask=7<<(3*i)
  if i+1<n:mask|=7<<(3*(i+1))
  gauss.append(parity(x&mask))
 rep=[]
 for i in range(n):
  rep.extend([parity(z&(3<<(3*i))),parity(z&(6<<(3*i)))])
 return tuple(gauss+rep)
def stabequiv(n,x,z):
 # Products of X_i X_j within individual bundles only.
 return z==0 and all(parity(x&(7<<(3*i)))==0 for i in range(n))
rows=[]
for n in range(1,9):
 N=3*n;tab={syn(n,0,0):(0,0)};count=0
 for a in range(N):
  for x,z in [(1<<a,0),(0,1<<a),(1<<a,1<<a)]:
   key=syn(n,x,z);count+=1
   if key in tab:
    u,v=tab[key];assert stabequiv(n,x^u,z^v)
   else:tab[key]=(x,z)
 # Every pair of single Pauli errors with same syndrome differs only by a stabilizer;
 # explicit weight-2 undetectable error search.
 bad=0;zero=0
 for a,b in itertools.combinations(range(N),2):
  for (x,z),(u,v) in itertools.product([(1,0),(0,1),(1,1)],repeat=2):
   X=(x<<a)|(u<<b);Z=(z<<a)|(v<<b)
   if not any(syn(n,X,Z)):
    zero+=1
    if not stabequiv(n,X,Z):bad+=1
 assert bad==0
 assert not any(syn(n,0,7)) and not stabequiv(n,0,7)
 rows.append(dict(n=n,physical_rails=N,single_errors=count,syndromes=len(tab),undetected_weight2_stabilizers=zero,undetected_weight2_logicals=bad,exact_ancilla_only_distance=3))
# Check that X on any one rail is the exact logical parity flip: codewords are 4-term equal sums.
for b in [0,1]:
 C={x for x in range(8) if parity(x)==b};other={x for x in range(8)if parity(x)==1-b}
 for j in range(3):assert {x^(1<<j) for x in C}==other
print(json.dumps(rows,indent=2))
