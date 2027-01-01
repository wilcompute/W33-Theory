import numpy as np
X=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
def C(v):
 a,b,c=v
 return 1j*np.array([[0,a,b,c],[-a,0,c,-b],[-b,-c,0,a],[-c,b,-a,0]])
import sys,itertools as it,json
from pathlib import Path
p=Path(__file__).resolve().parent
# Signed six-axis representation from the preceding six.py, without file writes.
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

conf=C
def C(v):
 a,b,c=v
 return 1j*np.array([[0,a,b,c],[-a,0,c,-b],[-b,-c,0,a],[-c,b,-a,0]])
def std(n):return np.linalg.qr((np.eye(n)-1/n)[:,1:])[0]
u=np.linalg.eigh(conf)[1]
reps={}
for R,P in group:
    reps[key(P)]=[np.ones((1,1)),u[:,:3].T@R@u[:,:3],u[:,3:].T@R@u[:,3:],std(5).T@P@std(5),std(6).T@abs(R)@std(6)]
t=[]
for j in range(1,5):
    T=np.eye(5,dtype=int);T[[0,j]]=T[[j,0]];t.append(T)
dims=[1,3,3,4,5]
def step(s,a,b,k):
    d=dims[s]
    e=np.exp(-1j*X@k)
    M=np.block([[e[i]*e[j]*C(a)[j,i]*reps[key(t[j]@t[i])][s] for i in range(4)]for j in range(4)])
    return M@np.kron(C(b),np.eye(d))
n=np.ones(3)/np.sqrt(3)
a=np.array([1,2,4])/np.sqrt(21);b=a[::-1]
