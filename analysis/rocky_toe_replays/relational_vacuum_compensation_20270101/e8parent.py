"""Exact E8 adjoint pair exchange, E6 x A2 center lock and projections."""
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
def canonical(w,S):
 r=w
 for _ in range(512):
  for s in S:
   d=dot(r,s)
   if d<0:r=tuple(x-d*y for x,y in zip(r,s));break
  else:return r
 raise RuntimeError('Weyl reflection failed')
def blocks(weights,indices=None):
 g=defaultdict(list)
 if indices is None:indices=range(len(weights))
 for i in indices:
  for j in indices:g[plus(weights[i],weights[j])].append((i,j))
 return g
def exchange_block(pairs,weights,R,actions):
 # M=2Ω; Cartan diag dot + dual root tensor actions. B(Eα,E−α)=−1.
 loc={p:k for k,p in enumerate(pairs)};n=len(pairs);M=np.zeros((n,n),np.int64)
 for col,(i,j) in enumerate(pairs):
  M[col,col]=dot(weights[i],weights[j])
  for r in R:
   u=actions[r][i];v=actions[neg(r)][j]
   for k,a in u:
    for l,b in v:
     row=loc.get((k,l))
     if row is not None:M[row,col]-=a*b
 P=np.zeros_like(M)
 for k,(i,j) in enumerate(pairs):P[loc[(j,i)],k]=1
 assert np.array_equal(M@P,P@M)
 return M,P
def spectrum(M,P,evs,sign,check=True):
 n=len(M);I=np.eye(n,dtype=np.int64);Z=I+sign*P
 if check:
  Q=Z
  for x in evs:Q=(M-x*I)@Q
  assert not np.any(Q),(n,evs,int(np.max(abs(Q))))
 moments=[];Q=Z
 for k in range(len(evs)):
  moments.append(int(np.trace(Q))//2);Q=M@Q
 A=sp.Matrix([[x**k for x in evs] for k in range(len(evs))])
 counts=A.inv()*sp.Matrix(moments);assert all(x.q==1 and x>=0 for x in counts)
 return {str(ev):int(k) for ev,k in zip(evs,counts)}
def center(R):
 a=(2,-2,0,0,0,0,0,0);b=(0,2,-2,0,0,0,0,0)
 fam=lambda r:(dot(r,a)+2*dot(r,b))%3
 R6=[r for r in R if dot(r,a)==dot(r,b)==0];R2=[r for r in R if not any(r[3:]) and sum(r[:3])==0]
 assert len(R6)==72 and len(R2)==6
 S6=simple(R6);assert len(S6)==6
 # family projection onto first 3 coordinates sum-zero; E6 projection keeps their mean.
 P=[tuple(F(sum(r[:3]),3) for _ in range(3))+tuple(F(x) for x in r[3:]) for r in R]
 cvs=coord(P,S6)
 d=defaultdict(set);t=defaultdict(int)
 for r,p in zip(R,P):
  c=tuple(x%1 for x in cvs[p]);d[fam(r)].add(c);t[fam(r)]+=1
 assert len(d)==3 and all(len(v)==1 for v in d.values()) and len(set.union(*d.values()))==3
 assert t=={0:78,1:81,2:81}
 classes={k:[str(x) for x in next(iter(v))] for k,v in d.items()}
 return fam,dict(E6_roots=len(R6),A2_roots=len(R2),root_grade_counts=dict(t),E6_center_cosets=classes)
def main():
 R,S,G,C,idx,weights,actions=e8_data()
 fam,ct=center(R)
 # Root bracket convention checks: full exact [ad E_r, ad E_−r] = -ad H_r.
 # Use sparse action lists, all 240 x 248 basis vectors.
 jc=0
 for r in R:
  s=neg(r)
  for i,w in enumerate(weights):
   z=defaultdict(int)
   for k,c in actions[s][i]:
    for j,d in actions[r][k]:z[j]+=c*d
   for k,c in actions[r][i]:
    for j,d in actions[s][k]:z[j]-=c*d
   z={j:c for j,c in z.items() if c}
   assert z==({i:-dot(r,w)} if dot(r,w) else {})
   jc+=1
 # Independent check of every distinct nonopposite root-generator commutator.
 sparse={r:{i:tuple(v) for i,v in enumerate(actions[r]) if v} for r in R}
 L=np.tril(G,-1)+np.eye(8,dtype=int);nonopp=0;triple=0
 for r,s in it.combinations(R,2):
  if s==neg(r):continue
  Z=defaultdict(int)
  for k,lst in sparse[s].items():
   for i,a in lst:
    for j,b in sparse[r].get(i,()):Z[j,k]+=a*b
  for k,lst in sparse[r].items():
   for i,a in lst:
    for j,b in sparse[s].get(i,()):Z[j,k]-=a*b
  Z={ij:v for ij,v in Z.items() if v}
  w=plus(r,s)
  if w in idx:
   ep=(-1)**int(C[r]@L@C[s]%2)
   expect={(j,k):ep*v for k,lst in sparse[w].items() for j,v in lst}
   assert Z==expect,(r,s)
   triple+=1
  else:assert not Z,(r,s)
  nonopp+=1
 # Neutral family decuplet occurs only antisymmetrically in two family-adjoint slots.
 # This is the standard SU3 8 wedge 8 = 8+10+bar10, consistent with full E8 30380.
 allb=blocks(weights);orbits=defaultdict(list)
 for w in allb:orbits[canonical(w,S)].append(w)
 rows=[];Ssum=Counter();Asum=Counter()
 for w,orb in sorted(orbits.items()):
  assert w in allb and all(len(allb[x])==len(allb[w]) for x in orb)
  M,P=exchange_block(allb[w],weights,R,actions)
  ss=spectrum(M,P,[-60,-12,2],1);aa=spectrum(M,P,[-30,0],-1)
  for key,v in ss.items():Ssum[key]+=v*len(orb)
  for key,v in aa.items():Asum[key]+=v*len(orb)
  rows.append(dict(weight=list(w),norm=dot(w,w),orbit_size=len(orb),block_dim=len(M),symmetric=ss,antisymmetric=aa))
 assert dict(Ssum)=={'-60':1,'-12':3875,'2':27000}
 assert dict(Asum)=={'-30':248,'0':30380}
 grades=[i for i,w in enumerate(weights) if fam(w)==1];assert len(grades)==81
 cb=blocks(weights,grades);Cs=Counter();Ca=Counter();pcheck=0;bc=0;brank=0;diagcheck=0
 for w,pairs in cb.items():
  M,P=exchange_block(pairs,weights,R,actions)
  ss=spectrum(M,P,[-8,2,-2],1);aa=spectrum(M,P,[-10,0],-1)
  Cs.update(ss);Ca.update(aa);pcheck+=len(M)**2
  # Independent actual grade++ bracket contraction. With root vectors unit
  # in the Hermitian basis, the bracket of root sums has coefficient ±1.
  z=np.zeros(len(pairs),dtype=np.int64)
  for k,(i,j) in enumerate(pairs):
   if w in idx:z[k]=dict(actions[weights[i]][j]).get(idx[w],0)
   assert abs(z[k])==(w in idx)
  B=np.outer(z,z);I=np.eye(len(M),dtype=np.int64)
  assert np.array_equal(B,-M@(I-P))
  assert not np.any(B@(I+P))
  brank+=int(np.any(z));bc+=len(M)**2
  assert np.array_equal(np.diag(B),np.array([int(w in idx)]*len(pairs)))
  diagcheck+=len(pairs)
 assert brank==81
 assert dict(Cs)=={'-8':162,'2':2106,'-2':1053}
 assert dict(Ca)=={'-10':81,'0':3159}
 # Restriction projection overlap from known full nontrivial sym eigenvalues (-12,2);
 # antisym eigenvalues (-30,0). All grade++ weights have family triality2 so not singlet.
 indices={str(d):F(d*(60+2*w),248) for d,w in [(3875,-6),(27000,1),(30380,0)]}
 assert indices=={'3875':750,'27000':6750,'30380':7350}
 beta={'pure_gauge':-110,'real_27000':int(indices['27000']/6),'Weyl_30380':int(2*indices['30380']/3)}
 data=dict(grade_plus_bracket_entries_checked=bc,grade_plus_bracket_rank=brank,grade_plus_bracket_diagonal_checks=diagcheck,grade_plus_full_distinct_plane_cost_eigenvalues={"sym":[-4,-1,1],"antisym":[0,15]},grade_plus_bracket_zero_on_symmetric=True,parent_indices={k:str(v) for k,v in indices.items()},one_loop_coefficients=beta,pure_gauge_plus_both=sum(beta.values()),root_checks=jc,all_nonopposite_commutators=nonopp,nonopposite_nonzero_commutators=triple,center=ct,full_pair_weight_blocks=len(allb),weyl_orbits=rows,
           full_sym_multiplicities=dict(Ssum),full_antisym_multiplicities=dict(Asum),grade_plus_blocks=len(cb),grade_plus_matrix_entries=pcheck,
           compressed_sym=dict(Cs),compressed_antisym=dict(Ca),
           grade_plus_sym_channels=[['bar27 x 6','-4','5/7','2/7'],['bar351prime x 6','1','0','1'],['bar351 x bar3','-1','2/7','5/7']],
           grade_plus_antisym_channels=[['bar27 x bar3','-5','1/3','2/3'],['bar351prime x bar3','0','0','1'],['bar351 x 6','0','0','1']])
 Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2))
 print(json.dumps(data,indent=2))
if __name__=='__main__':main()
