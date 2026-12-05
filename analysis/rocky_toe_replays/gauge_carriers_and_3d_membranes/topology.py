"""Independent incidence, period representatives and short Z witnesses."""
from itertools import combinations,permutations
import numpy as np
N=15
A=[tuple(sorted({(r + s)%N for s in [0,p[0],p[0]+p[1],7]}))
    for r in range(N) for p in permutations((1,2,4))]
def faces(k):
    return sorted({c for a in A for c in combinations(a,k)})
V,E,F,T=[faces(k) for k in range(1,5)]
def boundary(s,t):
    ids={v:i for i,v in enumerate(s)}
    H=np.zeros((len(s),len(t)),dtype=np.int64)
    for j,q in enumerate(t):
        for k in range(len(q)):H[ids[q[:k]+q[k+1:]],j]=(-1)**k
    return H
B=[boundary(s,t) for s,t in zip([V,E,F],[E,F,T])]
def r3(m):
    m=m.copy()%3;k=0
    for j in range(m.shape[1]):
        idx=np.flatnonzero(m[k:,j])
        if not len(idx):continue
        i=k+idx[0];m[[i,k]]=m[[k,i]]
        m[k]=m[k]*m[k,j]%3
        m[k+1:]=(m[k+1:]-m[k+1:,[j]]*m[k])%3
        k+=1
        if k==len(m):break
    return k
def voltage(i,j):
    k=(j-i)%N
    if k>7:return -voltage(j,i)
    return np.array([(k>>1)&1,(k>>2)&1,(i+k)//N])
W=np.array([voltage(i,j) for i,j in E])
assert not (B[0]@B[1]).any() and not (B[1]@B[2]).any()
r=[r3(x) for x in B]
assert r==[14,88,89]
assert not (B[1].T@W%3).any()
assert r3(np.c_[B[0].T,W])==17
zmin=[]
for i,j,k in combinations(range(N),3):
    w=(voltage(i,j)+voltage(j,k)+voltage(k,i))%3
    if w.any():zmin.append(((i,j,k),tuple(map(int,w))))
assert zmin
assert r3(np.array([w for _,w in zmin]))==3
print('counts',list(map(len,[V,E,F,T])),'boundary ranks',r)
print('dZ=3, nontrivial weight-three supports',len(zmin),'first',zmin[0], 'classes span all three Z logicals')

# Independent weight checks on the exported minimizers, in globally sorted edge convention.
def check_witnesses(f):
    import re
    total=0
    for line in open(f):
        m=re.fullmatch(r'([012]{3}) min (\d+) multiplicity (\d+) witness code (\d+) potential ([012]{15})\s*',line)
        if m is None:continue
        a,w,x=np.array(list(map(int,m[1]))),int(m[2]),np.array(list(map(int,m[5])))
        z=(W@a+B[0].T@x)%3
        assert np.count_nonzero(z)==w and not (B[1].T@z%3).any()
        assert r3(np.c_[B[0].T,z])==15
        total+=1
    assert total==13
    print('verified all 13 independent exported weights and cocycles')
check_witnesses('membranes.txt')

# Separate low-dimensional sanity check, including the nontrivial normalized tree gauge terms.
def csaszar_control():
    E2=list(combinations(range(7),2))
    F2=sorted({tuple(sorted((i,(i+a)%7,(i+3)%7))) for i in range(7) for a in (1,2)})
    B12=boundary([(i,) for i in range(7)],E2)
    B22=boundary(E2,F2)
    def v2(i,j):
        k=(j-i)%7
        if k>3:return -v2(j,i)
        return np.array([(k>>1)&1,(i+k)//7])
    W2=np.array([v2(i,j) for i,j in E2])
    assert not (B22.T@W2%3).any()
    assert [r3(B12),r3(B22),r3(np.c_[B12.T,W2])]==[6,13,8]
    from itertools import product
    X=np.array([(0,*x) for x in product(range(3),repeat=6)],dtype=int)
    A2=np.array([[0,1],[1,0],[1,1],[1,2]])
    w=np.count_nonzero(((B12.T@X.T)[:,:,None]+(W2@A2.T)[:,None,:]) % 3,axis=0)
    assert np.min(w)==6
    print('independent Csaszar primal 2D X class minima',w.min(axis=0).tolist())
csaszar_control()
