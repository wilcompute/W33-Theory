"""Reuse one temporal W33 sky with a local qutrit Clifford pre/post rotation."""
from itertools import product,combinations
from collections import Counter
from pathlib import Path
import json
import numpy as np
def canon(v):
 v=np.asarray(v,dtype=int)%3
 return tuple((v*next(int(x) for x in v if x))%3)
P=sorted({canon(t) for t in product(range(3),repeat=4) if any(t)});ix={p:i for i,p in enumerate(P)}
def sym(a,b):return (a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2])%3
L=sorted({tuple(sorted(ix[x] for x in {a,b,canon(np.array(a)+b),canon(np.array(a)-b)})) for a,b in combinations(P,2) if sym(a,b)==0})
mask=[sum(1<<i for i in l) for l in L]
mixed={i for i,p in enumerate(P) if any(p[:2]) and any(p[2:])};M=sum(1<<i for i in mixed)
E={i for i,l in enumerate(L) if set(l)<=mixed}
S=[]
def visit(sel,used):
 if used==(1<<40)-1:S.append(tuple(sorted(sel)));return
 p=next(i for i in range(40) if not (used>>i&1))
 for i,l in enumerate(L):
  if p in l and not used&mask[i]:visit(sel+[i],used|mask[i])
visit([],0);assert len(S)==36
G=[]
for a,b,c,d in product(range(3),repeat=4):
 if (a*d-b*c)%3==1:G.append(np.array([[a,b],[c,d]]))
assert len(G)==24
# one fixed side, either input or output. Projective action on W33
# labels retains the relative sign (there are 24 actions, not 12).
A=[]
for g in G:
 pi=[ix[canon(tuple(g@p[:2])+p[2:])] for p in P]
 A.append(pi)
assert len({tuple(x) for x in A})==24
def apply(m,pi):
 return sum(1<<pi[i] for i in range(40) if (m>>i)&1)
def rank_counts(missing, images):
 masks=[(i,apply(missing,pi)) for i,pi in enumerate(A)]
 # two settings (original and one intervention) must have disjoint
 # missing rays; 4 settings give a tight 3-fold observation frame iff
 # their missing sets partition all 32 mixed rays.
 good=[i for i,m in masks if not m&missing]
 choices=[(i,m) for i,m in masks if m!=missing]
 tight=[]
 for a,b,c in combinations(choices,3):
    ma,mb,mc=a[1],b[1],c[1]
    if (ma|mb|mc|missing)==M:
      assert not(ma&mb or ma&mc or mb&mc or (ma|mb|mc)&missing)
      tight.append([a[0],b[0],c[0]])
 return good,tight,len(set(m for i,m in masks))
rows=[];groups=Counter()
line_multiplicity_hist=Counter()
for s in S:
 obs=0
 for i in s:
  if i in E:obs|=mask[i]
 miss=M^obs;assert miss.bit_count()==8
 good,tight,orbit=rank_counts(miss,A)
 # distinguish two Kramers types via the previous exact supplement.
 # four mixed points missed by an extra context iff two-setting
 # additional-context repair exists.
 easy=sum((mask[i]&miss).bit_count()==4 for i in E)==2
 groups[(easy,len(good),len(tight),orbit)]+=1
 for q in tight:
    # Include each original mixed context and its three rotated copies.
    used=[mask[i] for i in s if i in E]
    visit=[apply(z,A[k]) for k in q for z in used]+used
    h=tuple(sorted(Counter(visit).values()))
    line_multiplicity_hist[(easy,h)]+=1
    assert (len(h)==8)==easy
    assert len(visit)==24
 rows.append(dict(spread=list(s),easy=easy,one_side_full_repair=len(good),tight_four_count=len(tight),orbit_size=orbit,example_two=[G[good[0]].tolist()] if good else None,example_four=[G[x].tolist() for x in tight[0]] if tight else None))
assert all(r['one_side_full_repair']>0 and r['tight_four_count']>0 for r in rows)
# Actual single-qutrit gates: Fourier and quadratic chirp generate SL2(3).
w=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag(w**np.arange(3));F=np.array([[w**(a*b)/np.sqrt(3) for b in range(3)] for a in range(3)]);Q=np.diag(w**(np.arange(3)*(np.arange(3)-1)//2))
def W(p):return np.linalg.matrix_power(X,int(p[0]))@np.linalg.matrix_power(Z,int(p[1]))
def act(U):
 cols=[]
 for p in [(1,0),(0,1)]:
  a=U@W(p)@U.conj().T
  c=max(product(range(3),repeat=2),key=lambda q:abs(np.trace(W(q).conj().T@a)))
  assert abs(abs(np.trace(W(c).conj().T@a))-3)<1e-12
  cols.append(c)
 return tuple(np.array(cols).T.flat)
Us={act(np.eye(3)):np.eye(3)};stack=list(Us.values())
while stack:
 U=stack.pop()
 for a in [F,Q]:
  V=a@U;k=act(V)
  if k not in Us:Us[k]=V;stack.append(V)
assert len(Us)==24
# Verify actual two-qutrit Pauli conjugations and exact frame rank.
res=0;checks=0
for g,pi in zip(G,A):
 U=np.kron(Us[tuple(g.flat)],np.eye(3))
 for k,p in enumerate(P):
  Wp=np.kron(W(p[:2]),W(p[2:]));q=P[pi[k]]
  B=np.kron(W(q[:2]),W(q[2:]));T=U@Wp@U.conj().T
  # canonical ray representative may differ by scalar -1.
  score=max(abs(np.trace(B.conj().T@T)),abs(np.trace(B@T)))/9
  res=max(res,abs(score-1));checks+=1
assert res<1e-12
data=dict(spreads=len(S),local_clifford_actions=len(G),classification={str(k):v for k,v in sorted(groups.items())},line_multiplicity_hist={str(k):v for k,v in sorted(line_multiplicity_hist.items())},actual_conjugation_checks=checks,max_residual=res,results=rows)
print(json.dumps(data,indent=2));Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
