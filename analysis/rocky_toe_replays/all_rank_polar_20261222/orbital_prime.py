"""Exact 2m-1 orbital quotient for split quadratic geometry over any prime q."""
import itertools,json,collections,math
import sympy as sp
def basis(V,q,n):
 p={}
 for a in V:
  a=list(a)
  for k,r in sorted(p.items()):
   if a[k]:a=[(x-a[k]*y)%q for x,y in zip(a,r)]
  if any(a):
   k=next(i for i,z in enumerate(a) if z);u=pow(a[k],-1,q);a=[u*z%q for z in a]
   for i,r in list(p.items()):
    if r[k]:p[i]=[(x-r[k]*y)%q for x,y in zip(r,a)]
   p[k]=a
 return p
def nullspace(V,q,n):
 p=basis(V,q,n);S=[]
 for i in range(n):
  if i not in p:
   a=[0]*n;a[i]=1
   for j,v in p.items():a[j]=-v[i]%q
   S.append(a)
 return S
def pts(k,q):
 for i in range(k):
  for x in itertools.product(range(q),repeat=k-i-1):
   yield (0,)*i+(1,)+x
def quotient(m,q):
 k=m-1;n=2*m
 def unit(i):return [int(j==i) for j in range(n)]
 U=[unit(i) for i in range(k)]
 def B(v,w):return sum(v[i]*w[m+i]+w[i]*v[m+i] for i in range(m))%q
 def Q(v):return sum(v[i]*v[m+i] for i in range(m))%q
 def swap(v):return v[m:]+v[:m]
 def combine(c,V):return [sum(a*v[j] for a,v in zip(c,V))%q for j in range(n)]
 orbs=[(0,0)]+[(d,s) for d in range(1,k+1) for s in (d-1,d)]
 def classify(V):
  d=len(basis([v[k:] for v in V],q,n-k));s=len(basis([v[m:m+k] for v in V],q,k));return orbs.index((d,s))
 A=[];L=[];ck=0
 for d,s in orbs:
  t=k-d;V=U[:t]+[unit(m+i) for i in range(t,t+s)]+([unit(m-1)] if d>s else [])
  assert classify(V)==len(A)
  X=[0]*len(orbs);Y=[0]*len(orbs)
  for ell in pts(k,q):
   piv=next(i for i,x in enumerate(ell) if x);W=[[ (x-ell[j]*y)%q for x,y in zip(v,V[piv])] for j,v in enumerate(V) if j!=piv]
   P=nullspace([swap(w) for w in W],q,n);ext=W[:];C=[]
   for v in P:
    if len(basis(ext+[v],q,n))>len(ext):ext.append(v);C.append(v)
   assert len(C)==4
   ct=collections.Counter()
   for c in pts(4,q):
    u=combine(c,C)
    if Q(u):continue
    Z=W+[u];j=classify(Z)
    if B(u,V[piv]):X[j]+=1;ct['A']+=1
    elif len(basis(Z+V,q,n))>k:Y[j]+=1;ct['L']+=1
    else:ct['same']+=1
   assert ct=={'A':q*q,'L':2*q,'same':1};ck+=(q+1)**2
  A.append(X);L.append(Y)
 QA=sp.Matrix(A);QL=sp.Matrix(L);r=(q**k-1)//(q-1);S=r*sp.eye(len(orbs))+QA+QL
 assert QA*S==S*QA
 # joint via generic combination to avoid A accidental degeneracy
 C=QA+10000000*S;ev=C.eigenvals();assert sum(ev.values())==len(orbs)
 pairs=[]
 for e in sorted(ev):
  for v in (C-e*sp.eye(len(orbs))).nullspace():
   j=next(i for i,x in enumerate(v) if x);a=(QA*v)[j]/v[j];s=(S*v)[j]/v[j];assert QA*v==a*v and S*v==s*v;pairs.append((int(a),int(s)))
 return {'q':q,'rank':m,'orbits':orbs,'A':A,'L':L,'joint_eigenvalues':pairs,'checks':ck}
out=[]
for q,m in [(3,2),(3,3),(3,4),(3,5),(5,3),(5,4)]:
 z=quotient(m,q);out.append(z);print(q,m,z['joint_eigenvalues'],flush=True)
open('/tmp/rocky_w/orbital_prime.json','w').write(json.dumps(out,indent=2))
