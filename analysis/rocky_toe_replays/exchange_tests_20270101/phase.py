"""Exact order-five conjugacy class and intersection with the Pass 13193 heights."""
from pathlib import Path
from itertools import product
from collections import Counter
import os,sys,json
import numpy as np
here=Path(__file__).resolve().parent
os.chdir(here.parents[1])
sys.path.insert(0,os.getcwd())
import toe_pass13193_curved as C
def integral(x):
    assert np.max(abs(x-x.round()))<1e-8
    return x.round().astype(int)
s=2/(C.F.ROOT[0]@C.F.ROOT[0])
A=integral(s*C.SIM@C.SIM.T)
R=integral(s*C.SIM@C.F.ROOT.T)
W=integral(s*C.SIM@C.F.W27.T)
assert round(np.linalg.det(A))==3
# Embed the 0,1,2,5 A4 chain into this basis with node 4 commuting.
from itertools import permutations
p=next(p for p in permutations(range(6)) if
      {(i,j) for i in range(6) for j in range(i+1,6) if A[p[i],p[j]]}=={(0,1),(1,2),(2,3),(3,4),(2,5)})
h=np.zeros(6,dtype=int)
h[list(p)]=[0,1,3,0,0,1]
def orbit(h):
    seen={tuple(h)}
    todo=[h]
    while todo:
        x=todo.pop()
        for y in (x-np.diag(x@A))%5:
            if tuple(y) not in seen:
                seen.add(tuple(y))
                todo.append(y)
    return seen
O=orbit(h)
V=np.array(list(product(range(5),repeat=6)))[1:]
un=V@R%5==0
both=un&C.B.HH
cache={}
def good(row):
    if row.sum()!=8: return False
    k=row.tobytes()
    if k not in cache: cache[k]=C.B.index(row) is not None
    return cache[k]
ok=np.array([good(row) for row in both])
inside=np.array([tuple(v) in O for v in V])
d=6+un.sum(1)
def hist(x):
    return dict(sorted(Counter(map(int,x)).items()))
F=C.F
weights=F.W27
ij=[F.I,F.Jx]
dots=integral(3*weights@weights[ij].T)
five=(dots==-2).all(1)
assert five.sum()==5
rows=[]
for v,z,r,u in zip(V[ok],d[ok],both[ok],un[ok]):
    col,weak,_=C.B.groups(r)
    q=v@W%5
    def part(roots,n):
        S=np.flatnonzero(five & (abs(weights@roots.T).max(1)>1e-7))
        assert len(S)==n and len(set(q[S]))==1
        return int(q[S[0]])
    a,b=part(col,3),part(weak,2)
    i,j=map(int,q[ij])
    assert a!=b
    rows.append((int(z),i,j,a,b))
for z in sorted(set(r[0] for r in rows)):
    group=[r for r in rows if r[0]==z]
    print(z,len(group),Counter((int(i==0)+int(j==0),a==0,b==0,i==j) for _,i,j,a,b in group))
print(Counter(r[1:] for r in rows if r[0]==16))

from collections import Counter
assert len(rows)==1000
assert all((3*a+2*b-3*(i+j))%5==0 for z,i,j,a,b in rows)
# A new interaction. Contract one neutral height into a symmetric family form
# on the two other fields. Choose the identity pairing in orbit coordinates.
def rank(i,j,q,link=True,mix=True):
    N=np.diag([1.,0,0])
    S=np.diag([0.,1,0])
    f=float(q!=0) if link else 1.
    if mix:
        N+=f*(i==0)*np.eye(3)
        S+=f*(j==0)*np.eye(3)
    return int(np.linalg.matrix_rank(np.c_[N,S]))
def census(link,mix):
    return Counter(z for z,i,j,a,b in rows if rank(i,j,a,link,mix)==3 and rank(i,j,b,link,mix)==2)
assert not census(False,True) and not census(True,False)
split=census(True,True)
assert split=={16:80}
assert all(a==(i+j)%5 and b==0 for z,i,j,a,b in rows if z==16 and i!=j)
# full regular cover has one invariant in each charge, so ordinary projection alone fails
assert all(sum((q+k)%5==0 for k in range(5))==1 for q in range(5))
from toe_pass13193_third import miss
ratios=np.geomspace(1e-6,1,301)
def spread(x): return float(np.ptp(miss(2e16,1e3,2e16*x,1e17)))
good=[float(x) for x in ratios if spread(x)<2]
print('split',split,'threshold',min(good),max(good))
(here/'phase.json').write_text(json.dumps(dict(rows=rows,split=split,threshold_range=[min(good),max(good)],at_unity=spread(1)),indent=1)+'\n')

# two equal penalties: fixed adjoint, and unmatched fixed modes plus moving heights
Q=V@W[:,ij]%5
reward=both.sum(1)+(Q==0).sum(1)
cost=2*d+2-reward
win=cost==cost.min()
assert win.sum()==80 and np.array_equal(win,(d==16)&ok&((Q==0).sum(1)==1))
assert not (win&inside).any()
assert (3*(d-16)>=2*(reward-9)).all()
assert ((d>16)&(3*(d-16)==2*(reward-9))).any()
print('minimum',int(cost.min()),int(win.sum()),'gap',sorted(set(cost.tolist()))[1]-int(cost.min()))
record=json.loads((here/'phase.json').read_text())
record.update(winners=V[win].tolist(),basis=C.SIM.tolist(),frontier=[[k,int(reward[d==k].max())] for k in sorted(set(d.tolist()))])
(here/'phase.json').write_text(json.dumps(record,indent=1)+'\n')

# Polarize the entire cubic sum_{l,k} cubic(P0 X_l,Q X_k,Q X_k)/2
# including a nonzero height entering either Q slot.
def polarized(i,j,q,c,normalized=False):
    blocks=[]
    for t,hval in enumerate([i,j]):
        e=np.eye(3)[t]
        anti=(-hval-q)%5
        m=np.outer(e,e)
        if sum(x==0 for x in (hval,q,anti))==1:
            if hval==0: m+=c*np.eye(3)
            elif q==0: m+=c*np.outer(np.ones(3),e)
            else: m+=c*np.outer(e,np.ones(3))
        blocks.append(m)
    mat=np.hstack(blocks)
    if normalized:
        gen=np.random.default_rng(113)
        for n,left in [(3,True),(6,False)]:
            R=gen.normal(size=(n,n))+1j*gen.normal(size=(n,n))
            mat=R@mat if left else mat@R
    return int(np.linalg.matrix_rank(mat))
cases=[]
for c in (.01,.5,1.,2.,-1.,-0.3):
    yes=[(z,i,j,a,b) for z,i,j,a,b in rows if polarized(i,j,a,c)==3 and polarized(i,j,b,c)==2]
    selected=[r for r in yes if r[0]==16 and r[1]!=r[2]]
    cases.append([c,len(selected),hist([r[0] for r in yes])])
    if c>0:
        assert len(selected)==80
        for _,i,j,a,b in set(selected):
            assert [polarized(i,j,q,c,True) for q in (a,b)]==[3,2]
print('polarized',cases)
record['polarized']=cases
(here/'phase.json').write_text(json.dumps(record,indent=1)+'\n')

# Full height-frame orbit under the SU5 Weyl reflections, exchange of heights
# and choice of generator. Coroot action x -> x - <x,r>r.
from collections import deque
def closure(step):
    seen={tuple(V[win][0])}
    todo=deque(seen)
    while todo:
        v=np.array(todo.popleft())
        for y in step(v):
            t=tuple(y%5)
            if t not in seen:
                seen.add(t)
                todo.append(t)
    return seen
D=integral(np.linalg.solve(A,R))
swap=integral(np.linalg.solve(A,W[:,ij[0]]-W[:,ij[1]]))
assert swap@A@swap==2
def images(v):
    yield 2*v
    yield v-(v@A@swap)*swap
    for t in D[:,C.B.HH].T:
        yield v-(v@A@t)*t
assert closure(images)==set(map(tuple,V[win]))
for v,r in zip(V[win],both[win]):
    col,we,_=C.B.groups(r)
    q=v@W%5
    x=int(sum(q[ij]))
    ten=(dots==1).all(1)
    color=abs(weights@col.T).max(1)>1e-7
    weak=abs(weights@we.T).max(1)>1e-7
    assert set(q[ten&color&weak])=={2*x%5}
    assert set(q[ten&color&~weak])=={-2*x%5}
    assert set(q[ten&~color&~weak])=={x}
# Normalize the local cubic to one in each idempotent direction.
# For the general family kernel T[l,k,m]=T[l,m,k], fixed height in orbit 0,
# charged height in orbit 1, M0=e0 e0^t, M1=e1 e1^t + c T[:,1,:].
# The light left null vector l kills row 1 of Yu = diag(l)+c l.T T.
rng=np.random.default_rng(110)
checks=[]
for c in (.01,.5,1.,2.):
    for k in range(20):
        T=np.zeros((3,3,3))
        T[:,np.arange(3),np.arange(3)]=np.ones((3,3)) if not k else rng.normal(size=(3,3))
        H=np.eye(3)
        U=np.outer(H[0],H[0])
        Bm=np.outer(H[1],H[1])+c*T[:,1,:]
        l=np.linalg.svd(np.c_[U,Bm])[0][:,-1]
        Y=np.diag(l)+c*np.einsum('i,ijk->jk',l,T)
        assert np.linalg.norm(Y[1])<1e-10 and np.linalg.matrix_rank(Y,tol=1e-9)==2
        if k==0: checks.append([c,np.linalg.svd(Y,compute_uv=False).tolist()])
record.update(up=checks,combined_orbit=80)
print('up',checks)
(here/'phase.json').write_text(json.dumps(record,indent=1)+'\n')
