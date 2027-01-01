"""Generate A4-invariant orientable triangular K12 maps; exact harmonic and Jacobian lattice invariants."""
import itertools as it
from collections import Counter,defaultdict
from pathlib import Path
import sympy as s, numpy as np, json
from sympy.matrices.normalforms import smith_normal_form,hermite_normal_form
P=Path(__file__).parent
def even(p):return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0
G=list(filter(even,it.permutations(range(4))));idx={p:i for i,p in enumerate(G)}
mul=np.array([[idx[tuple(p[q[i]] for i in range(4))] for q in G] for p in G]);inv=[int(np.where(mul[i]==0)[0][0]) for i in range(12)]
def canon(t):return min(t,t[1:]+t[:1],t[2:]+t[:2])
def orbit(t):return tuple(sorted(set(canon(tuple(int(mul[g,x]) for x in t)) for g in range(12))))
def types(O):
 c=Counter()
 for t in O:
  for i,j in zip(t,t[1:]+t[:1]):
   if i==0:c[j]+=1
 return c
def solve():
 os=sorted(set(orbit((0,a,b)) for a,b in it.permutations(range(1,12),2)))
 os=[O for O in os if max(types(O).values())==1]
 covers=[set(types(O)) for O in os];by=defaultdict(list)
 for i,z in enumerate(covers):
  for a in z:by[a].append(i)
 def exact(unused,sol):
  if not unused:yield tuple(sorted(sol));return
  a=min(unused,key=lambda q:sum(covers[i]<=unused for i in by[q]))
  for i in by[a]:
   if covers[i]<=unused:yield from exact(unused-covers[i],sol+[i])
 coversets=list(exact(set(range(1,12)),[]));good=[]
 for x in coversets:
  faces=tuple(sorted(t for i in x for t in os[i]))
  assert len(faces)==44
  rot={}
  for t in faces:
   for i,j,k in (t,t[1:]+t[:1],t[2:]+t[:2]):rot[i,j]=k
  assert len(rot)==132
  q=next(j for j in range(1,12));start=q
  for count in range(1,12):
   q=rot[0,q]
   if q==start:break
  if count==11:good.append(faces)
 assert all(len(set(f))==44 for f in good)
 return os,coversets,good
def canonical_map(f):
 # for connected oriented triangulation an isomorphism is determined by one oriented dart.
 # canonical BFS over ordered rotations, also allow orientation reversal.
 ans=[]
 for sign in (1,-1):
  T=f if sign==1 else tuple((a,c,b) for a,b,c in f)
  R={(i,j):k for t in T for i,j,k in (t,t[1:]+t[:1],t[2:]+t[:2])}
  for i,j in it.permutations(range(12),2):
   # label starting face via dart exp and deterministic rotation BFS
   lab={i:0,j:1}; queue=[i,j];base={i:j,j:i};k=0
   while k<len(queue):
    a=queue[k];k+=1;b=base[a];z=b
    for _ in range(11):
     if z not in lab:lab[z]=len(lab);queue.append(z);base[z]=a
     z=R[a,z]
   assert len(lab)==12
   val=tuple(sorted(canon(tuple(lab[x] for x in t)) for t in T))
   ans.append(val)
 return min(ans),ans.count(min(ans))
def smith(A,d):
 n=A.rows; vals=[1]*n
 for p,k in s.factorint(d).items():
  p,k=int(p),int(k);mod=p**(k+1);M=[[int(z)%mod for z in row] for row in A.tolist()]
  ranks=[];level=0
  while M:
   n0=len(M);r=0
   while r<n0:
    ij=next(((i,j) for i in range(r,n0) for j in range(r,n0) if M[i][j]%p),None)
    if ij is None:break
    i,j=ij;M[r],M[i]=M[i],M[r]
    for row in M:row[r],row[j]=row[j],row[r]
    invp=pow(M[r][r],-1,mod)
    for i in range(r+1,n0):
     a=M[i][r]*invp%mod
     for j in range(r+1,n0):M[i][j]=(M[i][j]-a*M[r][j])%mod
     M[i][r]=0
    r+=1
   ranks.extend([level]*r)
   if r==n0:break
   M=[[M[i][j]//p for j in range(r,n0)] for i in range(r,n0)]
   mod//=p;level+=1
   assert mod>=p
  assert len(ranks)==n and sum(ranks)==k
  for i,a in enumerate(ranks):vals[i]*=p**a
 assert s.prod(vals)==d and all(b%a==0 for a,b in zip(vals,vals[1:]))
 return [v for v in vals if v>1]
def matrices(f,n=12):
 E=list(it.combinations(range(n),2));idx={e:i for i,e in enumerate(E)}
 B=s.zeros(n,len(E))
 for k,(i,j) in enumerate(E):B[i,k]=-1;B[j,k]=1
 F=s.zeros(len(E),len(f))
 for k,t in enumerate(f):
  for a,b in zip(t,t[1:]+t[:1]):F[idx[tuple(sorted((a,b)))],k]=1 if a<b else -1
 assert B*F==s.zeros(n,len(f)) and all(sum(abs(x) for x in F[i,:])==2 for i in range(len(E))) and F*s.ones(len(f),1)==s.zeros(len(E),1)
 return B,F
def harmonic_basis(B,F):
 A=B.col_join(F.T)
 H=s.Matrix.hstack(*A.nullspace())
 import math
 den=math.lcm(*[int(z.q) for z in H])
 N=H*den;assert all(z.q==1 for z in N)
 R=hermite_normal_form(s.Matrix([[int(z) for z in row] for row in N.T.tolist()]))
 V=H*den*R.T.inv()
 assert all(z.q==1 for z in V) and A*V==s.zeros(A.rows,V.cols)
 return s.Matrix([[int(z) for z in row] for row in V.T.tolist()]).lll().T

def invariants(f):
 B,F=matrices(f)
 L=B[:-1,:]*B[:-1,:].T;D=F[:,:-1].T*F[:,:-1]
 H=harmonic_basis(B,F);print("harmonic basis",H.shape,flush=True);Q=H.T*H;Z=B.T[:,:-1].row_join(F[:,:-1]).row_join(H)
 assert Z.T*Z==s.diag(L,D,Q)
 dt=[int(g.det(method="domain-ge")) for g in [L,D,Q]]
 import math
 print("dets",dt,flush=True);ind=math.isqrt(dt[0]*dt[1]*dt[2]);assert ind*ind==dt[0]*dt[1]*dt[2]
 return dict(primal_tree=dt[0],dual_tree=dt[1],harmonic_det=dt[2],primal_smith=smith(L,dt[0]),dual_smith=smith(D,dt[1]),harmonic_smith=smith(Q,dt[2]),gluing_index=ind,gluing_smith=smith(Z,ind),harmonic_rank=H.cols,period_determinant=str(s.Rational(dt[0],dt[1])),faces=[list(t) for t in f])
def main():
 os,cover,good=solve();groups=defaultdict(list)
 for f in good:
  c,aut=canonical_map(f);groups[c].append(aut)
 out=[]
 print("maps",len(good),"classes",len(groups),flush=True)
 for f,a in sorted(groups.items()):
  j=invariants(f);print("tree",j["dual_tree"],flush=True);j.update(labeled_left_A4_maps=len(a),automorphism_order_including_reversal=a[0]);out.append(j)
 data=dict(eligible_orbits=len(os),exact_covers=len(cover),connected_vertex_link_maps=len(good),isomorphism_types=len(groups),maps=out)
 (P/'results.json').write_text(json.dumps(data,indent=2)+'\n');print({k:v for k,v in data.items() if k!='maps'});print([(r['dual_tree'],r['harmonic_det'],r['harmonic_smith'],r['automorphism_order_including_reversal']) for r in out])
if __name__=='__main__':main()
