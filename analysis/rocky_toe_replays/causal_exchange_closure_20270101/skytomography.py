"""One W33 spread as a temporal measurement sky: unital blind subspace and repair."""
from itertools import product,combinations,permutations
from collections import Counter
from pathlib import Path
import json
import numpy as np
def canon(v):
    v=np.asarray(v,dtype=int)%3
    return tuple((v*next(int(x) for x in v if x))%3)
P=sorted({canon(t) for t in product(range(3),repeat=4) if any(t)})
iP={p:i for i,p in enumerate(P)}
def sym(a,b):return (a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2])%3
L=sorted({tuple(sorted(iP[x] for x in {a,b,canon(np.array(a)+b),canon(np.array(a)-b)})) for a,b in combinations(P,2) if sym(a,b)==0})
assert len(L)==40
mask=[sum(1<<i for i in l) for l in L]
local={i for i,p in enumerate(P) if not any(p[:2]) or not any(p[2:])}
mixed=set(range(40))-local
mixedlines=[i for i,l in enumerate(L) if set(l)<=mixed]
assert len(mixedlines)==24
m_mask=sum(1<<i for i in mixed)
bypt=[[i for i,l in enumerate(L) if p in l] for p in range(40)]
S=[]
def visit(sel,used):
    if used==(1<<40)-1:
        S.append(tuple(sorted(sel)));return
    p=next(i for i in range(40) if not (used>>i&1))
    for i in bypt[p]:
        if not used&mask[i]:visit(sel+[i],used|mask[i])
visit([],0)
assert len(S)==36
# Reconstruct Kramers class directly: symplectic-self-adjoint J^2=-I.
Om=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
JbyS={}
for z in product(range(3),repeat=6):
    B=np.zeros((4,4),dtype=int)
    for (i,j),v in zip(combinations(range(4),2),z):B[i,j]=v;B[j,i]=-v
    J=(-Om@B)%3
    if not np.array_equal(J@J%3,2*np.eye(4,dtype=int)):continue
    ss=tuple(i for i,l in enumerate(L) if {iP[canon(J@P[j])] for j in l}==set(l))
    assert len(ss)==10 and ss in S
    if ss in JbyS:assert np.array_equal(JbyS[ss],(-J)%3)
    else:JbyS[ss]=J
assert len(JbyS)==36
# Starting from the six entangled contexts of one sky, find minimal
# number of other entangled contexts that cover all eight missing rays.
census=Counter();details=[]
for s in S:
    e=[i for i in s if i in mixedlines];p=[i for i in s if i not in mixedlines]
    assert len(e)==6 and len(p)==4
    covered=0
    for i in e:covered|=mask[i]
    missing=m_mask&~covered
    assert missing.bit_count()==8
    candidates=[(i,mask[i]&missing) for i in mixedlines if i not in e]
    for n in range(1,7):
        covers=[]
        for c in combinations(candidates,n):
            u=0
            for i,m in c:u|=m
            if u==missing:covers.append([i for i,m in c])
        if covers:break
    J=JbyS[s]
    local_swap=not J[:2,:2].any() and not J[2:,2:].any()
    assert local_swap==(n==2)
    census[(n,len(covers))]+=1
    details.append(dict(spread=list(s),kramers_local_swap=local_swap,missing_count=missing.bit_count(),candidate_intersections=dict(sorted(Counter(m.bit_count() for i,m in candidates).items())),extra_contexts=n,minimal_cover_count=len(covers),example=covers[0]))
# Actual normalized Choi states: basis projectors constructed by common
# Weyl eigenvalue projectors. This program uses + symplectic form on both
# factors, conjugating the input basis at the operational interpretation.
w=np.exp(2j*np.pi/3)
X=np.roll(np.eye(3),1,axis=0);Z=np.diag(w**np.arange(3))
def W(a,b):return np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)
def unit(p):return np.kron(W(*p[:2]),W(*p[2:]))
def eigprojectors(U):
    # Normalize each Weyl cube phase; for qutrit Weyls the cube is I.
    assert np.max(np.abs(np.linalg.matrix_power(U,3)-np.eye(len(U))))<1e-12
    return [sum(w**(-j*k)*np.linalg.matrix_power(U,k) for k in range(3))/3 for j in range(3)]
def basis(l):
    A,B=unit(P[l[0]]),unit(P[l[1]])
    return [a@b for a in eigprojectors(A) for b in eigprojectors(B)]
maxres=0.;num_channels=0;pair_checks=0;rankchecks=[]
for s in S:
    mixed6=[i for i in s if i in mixedlines];prod4=[i for i in s if i not in mixedlines]
    E=[q for i in mixed6 for q in basis(L[i])]
    rows=[]
    for i in prod4:
        a=next(P[j][:2] for j in L[i] if not any(P[j][2:]))
        b=next(P[j][2:] for j in L[i] if not any(P[j][:2]))
        A=eigprojectors(W(*a));B=eigprojectors(W(*b))
        Js=[]
        for p in permutations(range(3)):
            J=sum(np.kron(A[j],B[p[j]]) for j in range(3))/3
            # unital and TP normalized Choi
            T=J.reshape(3,3,3,3)
            maxres=max(maxres,float(np.max(np.abs(np.trace(T,axis1=0,axis2=2)-np.eye(3)/3))),float(np.max(np.abs(np.trace(T,axis1=1,axis2=3)-np.eye(3)/3))))
            maxres=max(maxres,float(max(abs(np.trace(q@J)-1/9) for q in E)))
            Js.append((p,J));rows.append((J-np.eye(9)/9).ravel());num_channels+=1
        # Cyclic permutations are pairwise perfectly distinguishable on any
        # eigenstate input; their Choi supports are also disjoint.
        cyc=[J for p,J in Js if len({(p[j]-j)%3 for j in range(3)})==1]
        for a,b in combinations(cyc,2):
            tr=float(np.sum(np.abs(np.linalg.eigvalsh(a-b)))/2);assert abs(tr-1)<1e-12;pair_checks+=1
    rank=int(np.linalg.matrix_rank(np.stack(rows),tol=1e-10));assert rank==16;rankchecks.append(rank)
assert maxres<1e-12
d=dict(points=len(P),lines=len(L),spreads=len(S),kramers_classes=len(JbyS),mixed_contexts=len(mixedlines),supplement_census={str(k):v for k,v in sorted(census.items())},details=details,blind_unital_channels_tested=num_channels,perfect_distinction_pairs=pair_checks,blind_subspace_rank_histogram=dict(Counter(rankchecks)),max_residual=maxres)
print(json.dumps(d,indent=2));Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=2)+'\n')
