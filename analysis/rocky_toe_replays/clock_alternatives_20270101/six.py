"""Build signed axes from the exchange of a blank with four different labels."""
import itertools as it,numpy as np,json
from pathlib import Path
from collections import Counter
p=Path(__file__).resolve().parent
I=np.eye(5,dtype=int)
def key(P):return tuple(P.argmax(1).tolist())
def cycle(P):return tuple(sorted(key(np.linalg.matrix_power(P,j)) for j in range(1,5)))
sets=set()
for w in it.permutations(range(1,5)):
    P=I.copy()
    for j in w:P[[0,j]]=P[[j,0]]
    sets.add(cycle(P))
sets=sorted(sets)
def action(P):
    return [sets.index(tuple(sorted(key(P@I[list(g)]@P.T) for g in H))) for H in sets]
perms=[I[list(t)] for t in it.permutations(range(5))]
actions=[(action(P.T),int(round(np.linalg.det(P))),P) for P in perms]
assert len(set(tuple(a) for a,_,_ in actions))==120
# Gauge fix row 0 to +. All real symmetric hollow equal-amplitude signs.
candidates=[]
for s in it.product([-1,1],repeat=10):
    C=np.ones((6,6),int)-np.eye(6,dtype=int)
    for (i,j),v in zip(it.combinations(range(1,6),2),s):C[i,j]=C[j,i]=v
    if np.array_equal(C@C,5*np.eye(6,dtype=int)):candidates.append(C)
def lift(C,a,par):
    P=np.eye(6,dtype=int)[a]
    d=par*(P@C@P.T)[0]*C[0];d[0]=1
    R=d[:,None]*P
    if np.array_equal(R@C@R.T,par*C):return R
def valid(C):
    return all(lift(C,a,par) is not None for a,par,_ in actions)
ok=[c for c in candidates if valid(c)]
print(len(candidates),len(ok))
assert len(ok)==2
C=ok[0]
assert np.array_equal(ok[1][1:,1:],-C[1:,1:])
E=np.eye(6)
T=[(E+k*C/np.sqrt(5))/2 for k in (1,-1)]
assert all(np.allclose(t@t,t) and np.linalg.matrix_rank(t)==3 for t in T)
# Choose signs on A5 so determinant on first 3-space is +1.
u=np.linalg.eigh(C)[1][:,3:]
def rot(R):return R*int(round(np.linalg.det(u.T@R@u)))
group=[(rot(lift(C,a,h)),P) for a,h,P in actions if h==1]
G={tuple(R.flat) for R,P in group}
assert all(tuple((a@b).flat) in G for a,P in group for b,Q in group)
def check(group):
    z=np.array([[np.trace(t@R) for t in T]+[np.trace(P)-2] for R,P in group])
    return (z.T@z/len(z)).round(9).tolist()
U=check(group)
V=check([(R,P) for R,P in group if P[0,0]])
assert np.array_equal(np.array(U)[:2,:2],np.eye(2)) and np.array_equal(V,np.ones((3,3)))
# The common A4 map from four contrasts to either clock space.
K=np.eye(4)-np.ones((4,4))/4
maps=[]
for t in T:
    F=sum(t@R@np.random.default_rng(11).integers(0,20,size=(6,4))@K@P[1:,1:].T for R,P in group if P[0,0])
    F/=np.linalg.norm(F)/np.sqrt(3)
    assert np.allclose(F.T@F,K) and np.allclose(F@F.T,t)
    assert all(np.allclose(R@F,F@P[1:,1:]) for R,P in group if P[0,0])
    maps.append(F.tolist())
# Change of lift under transposition of two nonblank labels
odd=Counter()
for a,h,P in actions:
    if h==-1 and np.trace(P)==3:
        R=lift(C,a,h)
        odd[int(np.trace(R@R))]+=1
print(U,V,odd)
(p/'six.json').write_text(json.dumps(dict(cycles=sets,solutions=len(ok),signs=C.tolist(),full=U,restricted=V,intertwiners=maps,odd=odd),indent=1)+'\n')
