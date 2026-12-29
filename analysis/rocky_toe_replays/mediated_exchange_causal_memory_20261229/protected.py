"""Three-share and concatenated mixed finite-ring CSS secret-sharing code."""
import itertools as it, collections,json,pathlib
P=pathlib.Path(__file__).parent
u=[1,1,4];v=[1,-1,0]
assert sum(x*x for x in u)==18 and sum(a*b for a,b in zip(u,v))==0 and sum(x*x for x in v)==2
assert all((u[i]*v[j]-u[j]*v[i])%3!=0 for i,j in it.combinations(range(3),2))
# Concatenated generator: coefficients of j,a0,a1,a2,a3
M=[]
for i,k in it.product(range(3),repeat=2):
 row=[v[k]*v[i],v[k]*u[i],0,0,0];row[2+i]=u[k];M.append(row)
def solv(A,b,p):
 A=[list(map(lambda x:x%p,row))+[y%p] for row,y in zip(A,b)]
 if not A:return True
 n=len(A);m=len(A[0])-1
 # units first, then divide by 3 to solve residual field equations.
 pos=0
 while pos<n and pos<m:
  pivot=next(((i,j)for i in range(pos,n)for j in range(pos,m)if A[i][j]%3),None)
  if pivot is None:break
  i,j=pivot;A[pos],A[i]=A[i],A[pos]
  for row in A:row[pos],row[j]=row[j],row[pos]
  z=pow(A[pos][pos],-1,p);A[pos]=[(z*x)%p for x in A[pos]]
  for i in range(n):
   if i!=pos:
    z=A[i][pos];A[i]=[(x-z*y)%p for x,y in zip(A[i],A[pos])]
  pos+=1
 B=[row[pos:] for row in A[pos:]]
 if p==3:return all(row[-1]==0 for row in B)
 if any(row[-1]%3 for row in B):return False
 return solv([[x//3 for x in row[:-1]] for row in B],[row[-1]//3 for row in B],3)
def can(indices,p,shift=1):
 return solv([M[i][1:] for i in indices],[shift*M[i][0] for i in indices],p)
counts={3:collections.Counter(),9:collections.Counter()}
for mask in range(512):
 E=[i for i in range(9)if mask>>i&1];R=[i for i in range(9)if not mask>>i&1]
 expected=sum(sum(j in R for j in range(3*i,3*i+3))>=2 for i in range(3))>=2
 for p in (3,9):
  observed=can(E,p) and all(not can(R,p,shift) for shift in range(1,p))
  assert observed==expected,(p,E,observed,expected)
  if observed:counts[p][len(E)]+=1
# all stabilizer generators are self orthogonal for mixed group Z9 modulo; recursion:
# X and Z patterns u on each triple, outer u_i times v inner (same for both).
S=[]
for i in range(3):
 s=[0]*9;s[3*i:3*i+3]=u;S.append(s)
S.append([u[i]*v[k] for i,k in it.product(range(3),repeat=2)])
assert all(sum(x*y for x,y in zip(a,b))%9==0 for a in S for b in S)
L=[v[i]*v[k] for i,k in it.product(range(3),repeat=2)]
assert all(sum(x*y for x,y in zip(a,L))%9==0 for a in S)
assert sum(x*x for x in L)==4
o={'mixed_ring_erasure_counts':{p:dict(c)for p,c in counts.items()},'patterns_checked':512*2,'distance':4,'stabilizer_patterns':S,'logical_pattern':L,'logical_pairing_multiplier':4,'primitive_share_pair_determinants':[u[i]*v[j]-u[j]*v[i]for i,j in it.combinations(range(3),2)]}
(P/'protected.json').write_text(json.dumps(o,indent=2)+'\n');print(json.dumps(o,indent=2))
