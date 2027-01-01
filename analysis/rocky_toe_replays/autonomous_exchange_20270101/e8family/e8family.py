"""Exact native E8 multi-plane vacuum, E6 cubic and merging bounds."""
import numpy as np, sympy as sp, itertools as it, json
from collections import defaultdict,Counter
from pathlib import Path
from fractions import Fraction as F

def roots8():
 out=[]
 for i,j in it.combinations(range(8),2):
  for a,b in it.product((-2,2),repeat=2):
   r=[0]*8;r[i]=a;r[j]=b;out.append(tuple(r))
 out.extend(tuple(s) for s in it.product((-1,1),repeat=8) if s.count(-1)%2==0)
 assert len(set(out))==240
 return sorted(out)
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def dot(a,b):
 q=sum(x*y for x,y in zip(a,b));assert q%4==0
 return q//4
def simple(roots):
 v=[2**i for i in range(8)];pos=[r for r in roots if sum(x*y for x,y in zip(r,v))>0];ps=set(pos)
 return [r for r in pos if not any(minus(r,s) in ps for s in pos)]
def coord(roots,S):
 # S: rows doubled coordinates; solve using exact rational.
 M=sp.Matrix(S).T
 out={}
 for r in roots:
  v=M.gauss_jordan_solve(sp.Matrix(r))[0]
  out[r]=tuple(F(int(x.p),int(x.q)) for x in v)
 return out
def e8_data():
 R=roots8();S=simple(R);assert len(S)==8
 G=np.array([[dot(r,s) for s in S] for r in S],dtype=int)
 assert round(np.linalg.det(G))==1
 C=coord(R,S);C={r:np.array([int(x) for x in v],int) for r,v in C.items()}
 assert all(tuple(C[r]@np.array(S))==r for r in R)
 L=np.tril(G,-1)+np.eye(8,dtype=int)
 idx={r:i+8 for i,r in enumerate(R)};zero=(0,)*8;weights=[zero]*8+R
 actions={}
 for r in R:
  a=C[r];ts=[[] for i in range(248)]
  for i,s in enumerate(S):
   d=-dot(r,s)
   if d:ts[i].append((idx[r],d))
  for s in R:
   i=idx[s]
   eps=(-1)**int(a@L@C[s]%2)
   if s==neg(r): ts[i]=[(k,int(eps*x)) for k,x in enumerate(a) if x]
   elif plus(r,s) in idx:ts[i]=[(idx[plus(r,s)],eps)]
  actions[r]=ts
 return R,S,G,C,idx,weights,actions
def ee(r):
 s=sum(r[:3]);return (s,s,s)+tuple(3*x for x in r[3:])
def ff(r):
 s=sum(r[:3]);return tuple(3*x-s for x in r[:3])
def mat(X,A,idx):
 M=np.zeros((248,248),np.int64)
 for r in X:
  for i,z in enumerate(A[r]):
   for j,v in z:M[j,i]+=v
 return M
def clique_counts(adj):
 C=[(i,) for i in range(len(adj))];counts=[]
 while C:
  counts.append(len(C)); C=[t+(j,) for t in C for j in set.intersection(*(adj[i] for i in t)) if j>t[-1]]
 return counts+[0]
def main():
 R,S,G,C,idx,W,A=e8_data()
 a=(2,-2,0,0,0,0,0,0);b=(0,2,-2,0,0,0,0,0)
 fam=lambda r:(dot(r,a)+2*dot(r,b))%3
 R1=[r for r in R if fam(r)==1]; R1s=set(R1)
 EE=sorted(set(ee(r) for r in R1));FF=sorted(set(ff(r) for r in R1));mp={(ee(r),ff(r)):r for r in R1}
 assert len(EE)==27 and len(FF)==3
 gauge={}
 for e in EE:
  r=mp[e,FF[0]];gauge[r]=1
  for f in FF[1:]:
   s=mp[e,f];aa=minus(s,r);gauge[s]=dict(A[aa][idx[r]])[idx[s]]
 D=np.zeros((27,729),np.int64)
 for i,e in enumerate(EE):
  r=mp[e,FF[0]]
  for j,f in enumerate(EE):
   s=mp[f,FF[1]];t=plus(r,s)
   if t in idx:
    aa=neg(t);D[EE.index(ee(aa)),i*27+j]=dict(A[r][idx[s]])[idx[t]]*gauge[r]*gauge[s]*gauge[aa]
 D3=D.reshape(27,27,27)
 assert np.array_equal(D3,D3.transpose(0,2,1)) and np.array_equal(D3,D3.transpose(1,0,2))
 assert np.array_equal(D@D.T,10*np.eye(27,dtype=np.int64))
 I=np.eye(729,dtype=np.int64);P=I.reshape(27,27,729).transpose(1,0,2).reshape(729,729)
 M=np.zeros((729,729),np.int64);R6=[r for r in R if ff(r)==(0,0,0)]
 loc={mp[e,FF[0]]:i for i,e in enumerate(EE)}
 for i,e in enumerate(EE):
  r=mp[e,FF[0]]
  for j,f in enumerate(EE):
   s=mp[f,FF[0]];k=i*27+j;M[k,k]=3*dot(r,s)-2
   for aa in R6:
    for u,c in A[aa][idx[r]]:
     for v,d in A[neg(aa)][idx[s]]:
      M[27*loc[W[u]]+loc[W[v]],k]-=3*c*d
 assert np.array_equal(M,I+3*P-3*D.T@D)
 T=sorted({tuple(sorted((r,s,neg(plus(r,s))))) for r,s in it.combinations(R1,2) if neg(plus(r,s)) in R1s})
 A0=[{j for j,B in enumerate(T) if all(dot(r,s)==0 for r in X for s in B)} for X in T]
 C0=sorted((i,j,k) for i in range(len(T)) for j in A0[i] if j>i for k in A0[i]&A0[j] if k>j)
 assert len(T)==270 and {len(a) for a in A0}=={32}
 assert len(C0)==1440 and not any(A0[i]&A0[j]&A0[k] for i,j,k in C0)
 assert all(len({ff(r) for r in t})==3 for t in T)
 assert all(len({ee(r) for x in tri for r in T[x]})==9 for tri in C0)
 X=[T[i] for i in C0[0]]
 # Exact all-grade common centralizer rank over Q (not SVD).
 K=np.vstack([mat(t,A,idx) for t in X])
 ind=[[i for i,w in enumerate(W) if fam(w)==k] for k in range(3)]
 from sympy.polys.matrices import DomainMatrix
 gdims=[len(z)-DomainMatrix.from_Matrix(sp.Matrix(K[:,z])).rank() for z in ind]
 assert gdims==[8,3,3]
 rem=[r for r in R if all(dot(r,s)==0 for t in X for s in t)]
 assert len(rem)==6 and all(fam(r)==0 and ff(r)==(0,0,0) for r in rem)
 # Check actual parent brackets and each normal condition in original root-vector basis.
 for t in X:
  kt=mat(t,A,idx)
  v=np.zeros(248,dtype=np.int64)
  for r in t:v[idx[neg(r)]]=-1
  assert not np.any(kt@v)
 for t,s in it.combinations(X,2):
  kt=mat(t,A,idx)
  for u in (s,[neg(r) for r in s]):
   v=np.zeros(248,dtype=np.int64)
   for r in u:v[idx[r]]=1
   assert not np.any(kt@v)
 eps=np.zeros((3,3,3))
 for p in it.permutations(range(3)):eps[p]=round(np.linalg.det(np.eye(3)[list(p)]))
 bracket_checks=0
 for i,e in enumerate(EE):
  for j,f in enumerate(EE):
   for a,b in it.product(range(3),repeat=2):
    r=mp[e,FF[a]];s=mp[f,FF[b]];t=plus(r,s)
    c=np.zeros((27,3),dtype=np.int64)
    if t in idx:
     u=neg(t)
     c[EE.index(ee(u)),FF.index(ff(u))]=dict(A[r][idx[s]])[idx[t]]*gauge[r]*gauge[s]*gauge[u]
    assert np.array_equal(c,D3[:,i,j,None]*eps[a,b,None,:])
    bracket_checks+=1
 def cost(p):
  rho=np.einsum("nia,nja->ij",p,p.conj())
  t=np.einsum("nia,nib->ab",p,p.conj())
  c2=np.trace(rho@rho).real; tf=(np.trace(t@t).real-1/3)/2
  Q=np.einsum("ijk,nja,mkb->nmiab",D3,p,p,optimize=True)
  J=(abs(Q)**2).sum()/2
  Fcost=(abs(np.einsum("nmiab,abc->nmic",Q,eps,optimize=True))**2).sum()/2
  d2=1/6+c2/2-J
  de2=np.trace(np.kron(rho,rho)@M).real/6
  assert abs(d2-de2)<2e-12
  return dict(purity=float(c2),family_D_squared=float(tf),E6_D_squared=float(d2),J=float(J),F_cost=float(Fcost))
 witnesses=[]
 for n in (1,2,3):
  p=np.zeros((n,27,3))
  for k,t in enumerate(X[:n]):
   for r in t:p[k,EE.index(ee(r)),FF.index(ff(r))]=gauge[r]/np.sqrt(3*n)
  c=cost(p)
  assert abs(c["J"]-(1/6+1/(6*n)))<1e-12 and abs(c["E6_D_squared"])+abs(c["family_D_squared"])+c["F_cost"]<1e-12
  witnesses.append(dict(n=n,**c))
 nonmerg=[{j for j in range(27) if i!=j and not np.any(D3[:,i,j])} for i in range(27)]
 nc=clique_counts(nonmerg);assert nc==[27,216,720,1080,648,72,0]
 c6=(0,1,2,3,5,9); assert all(j in nonmerg[i] for i,j in it.combinations(c6,2))
 out_by_neighbors=defaultdict(list)
 for i in range(27):
  if i not in c6:out_by_neighbors[tuple(j for j in c6 if np.any(D3[:,i,j]))].append(i)
 new=[out_by_neighbors[tuple(c6[2*k:2*k+2])][0] for k in range(3)]
 assert len({*new,*c6})==9 and all(j not in nonmerg[i] for i,j in it.combinations(new,2))
 for n in (1,2):
  p=np.zeros((n,27,3))
  for k in range(n):
   for a in range(3):p[k,c6[3*k+a],a]=1/np.sqrt(3*n)
  c=cost(p);assert abs(c["J"])+abs(c["family_D_squared"])+c["F_cost"]<1e-12
  witnesses.append(dict(n=n,merging_free=True,**c))
 # Exact formula along a norm-balanced rank6-to-rank9 path; signs irrelevant here
 # because each n,m,family-pair has at most one nonzero cubic component.
 path=[]
 for r in (0,0.001,0.05,0.1,0.25,1/3,0.5,0.75,1):
  p=np.zeros((3,27,3))
  for n in range(3):
   fs=[a for a in range(3) if a!=n]
   for i,a in enumerate(fs):p[n,c6[2*n+i],a]=np.sqrt((1-r)/6)
   p[n,new[n],n]=np.sqrt(r/3)
  c=cost(p)
  assert abs(c["J"]-r/3)<1e-12 and abs(c["purity"]-((1-r)**2/6+r*r/3))<1e-12 and abs(c["family_D_squared"])<1e-12 and abs(c["F_cost"]-r*r/3)<1e-12
  path.append(dict(r=float(r),**c))
 # Independent numerical arbitrary complex configurations check positivity identity.
 rng=np.random.default_rng(42)
 for n in (1,2,3,5):
  for _ in range(8):
   p=rng.normal(size=(n,27,3))+1j*rng.normal(size=(n,27,3));p/=np.linalg.norm(p)
   q=cost(p);assert q["E6_D_squared"]>=-1e-12
 o=dict(native_cubic_nonzero=int(np.count_nonzero(D)),casimir_integer_entries=M.size,signed_bracket_checks=bracket_checks,cyclic_triples=len(T),orthogonality_degree=32,orthogonality_edges=len(T)*32//2,maximal_cliques=len(C0),K4=0,grade_centralizers=gdims,canonical_triples=X,remaining_A2_roots=rem,nonmerge_cliques=nc,six_clique=list(c6),three_new_weights=new,zero_energy_witnesses=witnesses,interpolation_path=path,random_complex_controls=32)
 Path(__file__).with_suffix(".json").write_text(json.dumps(o,indent=2)+"\n");print(json.dumps(o))
if __name__=="__main__":main()
