"""Exact 2m-1 orbital quotient for binary hyperbolic frame noncollinearity graph."""
import itertools,json,collections
import sympy as sp
def basis(vec):
 p={}
 for a in vec:
  while a:
   k=a.bit_length()-1
   if k in p:a^=p[k]
   else:p[k]=a;break
 return list(p.values())
def span(v):
 s=[0]
 for x in v:s += [y^x for y in s]
 return s
def nullspace(M,n):
 # row elimination pivot at high index
 rows=basis(M);p={x.bit_length()-1:x for x in rows};free=[i for i in range(n) if i not in p];B=[]
 for i in free:
  z=1<<i
  for k,row in sorted(p.items()):
   if (row&z).bit_count()%2:z^=1<<k
  B.append(z)
 assert all((x&y).bit_count()%2==0 for x in M for y in B)
 return B
def quotient(m):
 k=m-1;mask=(1<<m)-1;umask=(1<<k)-1;U=[1<<i for i in range(k)]
 def swap(v):return ((v&mask)<<m)|(v>>m)
 def B(v,w):return (swap(v)&w).bit_count()%2
 def Q(v):return (v&(v>>m)&mask).bit_count()%2
 orbs=[(0,0)]+[(d,s) for d in range(1,k+1) for s in (d-1,d)]
 def classify(V):
  d=len(basis([v&~umask for v in V])); # rank V modulo U
  s=len(basis([(v>>m)&umask for v in V]));return orbs.index((d,s))
 A=[];L=[];checks=0
 for d,s in orbs:
  t=k-d
  V=U[:t]+[1<<(m+i) for i in range(t,t+s)]+([1<<(m-1)] if d>s else [])
  assert len(V)==k and classify(V)==len(A)
  rowA=[0]*len(orbs);rowL=[0]*len(orbs)
  for ell in range(1,1<<k):
   piv=(ell&-ell).bit_length()-1
   W=[v^(V[piv] if ell>>j&1 else 0) for j,v in enumerate(V) if j!=piv]
   perp=nullspace([swap(w) for w in W],2*m);ext=W[:];C=[]
   for v in perp:
    if len(basis(ext+[v]))>len(ext):ext.append(v);C.append(v)
   assert len(C)==4
   count=collections.Counter()
   for u in span(C)[1:]:
    if Q(u):continue
    Z=W+[u];j=classify(Z)
    if B(u,V[piv]):rowA[j]+=1;count['A']+=1
    elif len(basis(Z+V))>k:rowL[j]+=1;count['L']+=1
    else:count['same']+=1
   assert count=={'A':4,'L':4,'same':1};checks+=9
  A.append(rowA);L.append(rowL)
 QA=sp.Matrix(A);QL=sp.Matrix(L);r=2**k-1;S=r*sp.eye(len(orbs))+QA+QL
 assert QA*S==S*QA
 # For each orbital adjacency all spectrum visible via orbit sums; joint commute and 
 # multiplicities from detailed balance and trace powers of A if eigenvalues distinct.
 eig=QA.eigenvals();assert sum(eig.values())==len(orbs)
 eigs=[]
 for a in sorted(eig):
  for v in (QA-a*sp.eye(len(orbs))).nullspace():
   z=S*v;sv=z[next(i for i,x in enumerate(v) if x)]/next(x for x in v if x);assert z==sv*v
   eigs.append((int(a),int(sv)))
 return {'rank':m,'orbits':orbs,'A':A,'L':L,'joint_eigenvalues':eigs,'local_checks':checks}
out=[]
for m in range(2,10):
 r=quotient(m);out.append(r);print(m,r['joint_eigenvalues'],flush=True)
open('/tmp/rocky_w/orbital_spectrum.json','w').write(json.dumps(out,indent=2))
