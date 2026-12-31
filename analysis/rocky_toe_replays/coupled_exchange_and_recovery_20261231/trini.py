"""Native E6 gated renewal channel: exact block leakage and symmetry-preserving correlated schedules."""
from itertools import combinations,product
import numpy as np, json
edges=list(combinations(range(5),2));V=range(5)
def bracket(u,v):
    return sum(u[i]*v[i+3]+u[i+3]*v[i] for i in range(3))%2
def pentagram():
    base=list(combinations(range(4),2))
    labels={}
    for i,e in enumerate(base):
        j=i if i<3 else 8-i
        labels[e]=np.eye(6,dtype=int)[j]
    for i in range(4):
        labels[i,4]=sum(labels[e] for e in base if i in e)%2
    def check(labels):
        for e,f in combinations(edges,2):
            assert bracket(labels[e],labels[f])==int(not set(e)&set(f))
        signs=[]
        for i in V:
            u=np.zeros(6,int)
            exponent=0
            for e in edges:
                if i in e:
                    v=labels[e]
                    exponent+=v[:3]@v[3:]+2*(u[3:]@v[:3])
                    u^=v
            assert not u.any() and exponent%2==0
            signs.append(int((-1)**(exponent//2)))
        assert np.prod(signs)==-1
        return signs
    signs=check(labels)
    # E7 roots in sum-zero R8. A binary even subset modulo complements.
    reps=[sum(1<<i for i in I) for I in combinations(range(7),4)]
    def dot(a,b):return (a&b).bit_count()%2
    def choose(S):
        if len(S)==6:return S
        for r in reps:
            if all(dot(r,t)==(j==len(S)-3) for j,t in enumerate(S)):
                ans=choose(S+[r])
                if ans:return ans
    basis=choose([])
    def root(v):
        m=0
        for j in range(6):
            if v[j]:m^=basis[j]
        if m.bit_count()>4:m^=255
        I=[i for i in range(8) if m>>i&1]
        if len(I)==2:return np.eye(8)[I[0]]-np.eye(8)[I[1]]
        assert len(I)==4
        return np.array([.5 if i in I else -.5 for i in range(8)])
    R=np.stack([root(labels[e]) for e in edges])
    assert np.all(R.sum(axis=1)==0)
    assert np.array_equal(abs(R@R.T),[[2 if e==f else int(not set(e)&set(f)) for f in edges] for e in edges])
    return dict(signs=signs,edges=[''.join(map(str,e)) for e in edges],
                Pauli=[''.join('IXZY'[i+2*j] for i,j in zip(v[:3],v[3:])) for v in (labels[e] for e in edges)],
                doubled_E7_roots=(2*R).astype(int).tolist())

def labels():
    R=np.array(pentagram()['doubled_E7_roots'],dtype=np.int64)
    N=np.eye(8)-np.linalg.pinv(R)@R
    system=[]
    for i,j in combinations(range(8),2):
        u=np.eye(8,dtype=int)[i]-np.eye(8,dtype=int)[j]
        system.extend([2*u,-2*u])
    for S in combinations(range(8),4):
        system.append(np.array([1 if i in S else -1 for i in range(8)]))
    # Choose one orientation of the roots outside E6, then work in Dynkin pairings.
    v=next(u for u in system if np.linalg.norm(N@u)>1e-7)
    W=np.stack([u for u in system if np.linalg.norm(N@(u-v))<1e-7])
    assert len(W)==27 and not np.any((W@R.T)%4)
    assert len(set(map(tuple,W@R.T)))==27
    perms=[]
    for r in R:
        transformed=W-((W@r)//4)[:,None]*r
        perms.append([W.tolist().index(w.tolist()) for w in transformed])
    return np.array(perms),W@R.T//4


def orbits(gs):
    unseen=set(range(27));out=[]
    while unseen:
        b={min(unseen)};todo=list(b)
        while todo:
            i=todo.pop()
            for g in gs:
                j=int(g[i])
                if j not in b:b.add(j);todo.append(j)
        out.append(sorted(b));unseen-=b
    return out

def main():
    import sympy as sp
    P,C=labels();cost=np.array([8 if 4 in e else 6 for e in edges])
    short=P[cost==6];long=P[cost==8]
    B=orbits(short);which=np.zeros(27,dtype=int)
    for i,b in enumerate(B):which[b]=i
    T=np.eye(3,dtype=int)[which];U=np.eye(27,dtype=int)[P];S=U[cost==6].sum(0);L=U[cost==8].sum(0)
    assert T.T@L@T is not None
    G=sp.Matrix(T.T@L@T);variance=9*sp.Matrix(T.T@L@L@T)-G**2
    assert variance==sp.Matrix([[120,-60,-60],[-60,120,-60],[-60,-60,120]])
    gs=[]
    for m in product(range(2),repeat=4):
        g=np.arange(27)
        for i,on in enumerate(m):
            if on:g=long[i,g]
        gs.append((m,g))
    assert len({tuple(g) for m,g in gs})==16
    norms=[list(m) for m,g in gs if all(len(set(which[g[b]]))==1 for b in B)]
    assert norms==[[0,0,0,0]]
    x,z=sp.symbols('x z');Q=sp.Matrix(2*S)+x*sp.Matrix(L);v=sp.Matrix(T[:,0]-T[:,1]);Vs=[v]
    for j in range(3):Vs.append(Q@Vs[-1])
    kpoly=z**3-(18+6*x)*z**2+(72+84*x+8*x*x)*z-240*x-72*x*x
    rr=Vs[3]-(18+6*x)*Vs[2]+(72+84*x+8*x*x)*Vs[1]-(240*x+72*x*x)*Vs[0]
    assert all(sp.expand(t)==0 for t in rr)
    gram=sp.factor((sp.Matrix.hstack(*Vs[:3]).T@sp.Matrix.hstack(*Vs[:3])).det())
    assert sp.expand(gram-41472*x**4*(x-2)**2)==0
    moments=[str(sp.factor((v.T@t)[0]/18)) for t in Vs]
    char=str(sp.factor(Q.charpoly(z).as_expr()))
    # ordered partition orbit under all ten actual reflections.
    def move(b,g):return tuple(tuple(sorted(int(g[i]) for i in a)) for a in b)
    b0=tuple(tuple(b) for b in B); states=[b0];idx={b0:0}; trans=[]
    for b in states:
        row=[]
        for g in P:
            c=move(b,g)
            if c not in idx:idx[c]=len(states);states.append(c)
            row.append(idx[c])
        trans.append(row)
    trans=np.array(trans);N=len(states)
    # Every individual reflection is an involution of the partition orbit.
    assert np.all(trans[trans,np.arange(10)]==np.arange(N)[:,None])
    # exact weighted bridge partition; 2/16 and 1/16 mark probabilities.
    w=[2 if c==6 else 1 for c in cost];v=[0]*N;v[0]=1;H=[0]*N
    return_weights=[1];ticks=[0]; rows=[]
    for n in range(1,201):
        nv=[0]*N; nh=[0]*N
        for i in range(N):
            for a,j in enumerate(trans[i]):
                nv[j]+=w[a]*v[i];nh[j]+=w[a]*(H[i]+int(cost[a])*v[i])
        v,H=nv,nh
        assert sum(v)==16**n
        return_weights.append(v[0]);ticks.append(H[0])
        if n in (1,2,4,8,16,32,64,128,200):
            pr=v[0]/16**n;et=H[0]/v[0];entropy=et/2+np.log2(pr)
            mid=n//2;pmid=return_weights[mid]*return_weights[n-mid]/return_weights[n]
            rows.append(dict(steps=n,return_probability=pr,conditional_ticks=et,conditional_bits=entropy,conditional_bits_per_tick=entropy/et,midpoint_not_original_partition=1-pmid))
    assert N==240
    # A few real conditional transition bridges verified by the DP recursion.
    for n in (2,5,12):
        h=np.zeros((n+1,N),dtype=object);h[0,0]=1
        for r in range(1,n+1):
            for i in range(N):h[r,i]=sum(w[a]*h[r-1,j] for a,j in enumerate(trans[i]))
        assert h[n,0]==return_weights[n]
        for r in range(1,n+1):
            for i in range(N):
                if h[r,i]:assert sum(w[a]*h[r-1,j] for a,j in enumerate(trans[i]))==h[r,i]
    return dict(blocks=B,long_group=len(gs),long_normalizer=norms,block_first_numerator=G.tolist(),memory_variance_integer=variance.tolist(),cubic=str(kpoly),krylov_gram=str(gram),moments=moments,characteristic=char,partition_orbit=N,return_bridges=rows)
if __name__=='__main__':print(json.dumps(main(),indent=2,default=int))
