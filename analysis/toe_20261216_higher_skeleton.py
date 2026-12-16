"""Exact modular tests on graph skeletons. Replay with assertions enabled."""
from itertools import combinations,permutations,product
from pathlib import Path
import numpy as np, json, random
import toe_20261216_cycle_holonomy as c
from scipy.sparse import csr_matrix
p=c.p

def six():
    # Doubled coordinates. Identify the shortest distance with a wide margin.
    g=(1+5**.5)/2
    pts=set(product([-1,1],repeat=4))
    for a in permutations(range(4)):
        if sum(i>j for i,j in combinations(a,2))%2:continue
        for signs in product([-1,1],repeat=3):
            v=[0]+[u*z for u,z in zip(signs,[1,g,1/g])]
            pts.add(tuple(v[i] for i in a))
    for row in np.eye(4):
        for s in [-2,2]:pts.add(tuple(s*row))
    X=np.array(sorted(pts))
    D=((X[:,None]-X)**2).sum(2)
    assert len(X)==120 and np.min(abs(D-2))>.4
    return [(i,j) for i,j in combinations(range(120),2) if D[i,j]<2]

def graphs():
    yield '600_cell',six()
    yield 'tomotope',list(combinations(range(4),2))*2
    yield 'Csaszar',list(combinations(range(7),2))
    yield 'Szilassi',[(i,7+(i+j)%7) for i in range(7) for j in [0,1,3]]
    for d in range(3,8):
        yield 'Q'+str(d),[(i,i^k) for i in range(2**d) for k in [2**j for j in range(d)] if i<i^k]
    for d in (4,5,6):
        yield 'simplex'+str(d)+'_2cycles',list(combinations(range(d+1),3))

def boundary(E):
    faces=sorted({f for e in E for f in combinations(e,len(e)-1)})
    B=np.zeros((len(faces),len(E)),np.int64)
    for i,e in enumerate(E):
        for j in range(len(e)):B[faces.index(e[:j]+e[j+1:]),i]=(-1)**j
    if len(E[0])==2:return B[:-1]
    return B[[i for i,f in enumerate(faces) if 0 not in f]]

def color(E,levels,seed):
    rng=random.Random(seed)
    if len(E[0])==3 and len(E)==20 and levels==2:
        return np.isin(np.arange(20),[1,2,3,4,5,8,10,13,15,18]).astype(np.int64)
    if len(E[0])!=2:return np.array(rng.choices(range(levels),k=len(E)),np.int64)
    ids=list(range(len(E)))
    rng.shuffle(ids)
    w=np.zeros(len(E),np.int64)
    n=1+max(max(e) for e in E)
    comps=np.tile(np.arange(n),(levels,1))
    counts=np.zeros(levels)
    for i in ids:
        u,v=E[i]
        valid=np.flatnonzero(comps[:,u]!=comps[:,v]).tolist()
        if not valid:return None
        k=min(valid,key=lambda j:counts[j]+rng.random()*4)
        w[i]=k
        counts[k]+=1
        a=comps[k]
        a[a==a[u]]=a[v]
    return w

def run():
    results={}
    for name,E in graphs():
        C=boundary(E)
        m=len(E)
        r=m-len(C)
        if name=='600_cell':assert m==720 and r==601
        d,X=c.reduce_mod(np.hstack((C@C.T,C)),len(C))
        assert d
        V=csr_matrix((np.eye(m,dtype=np.int64)-C.T@X)%p)
        # Scalar moments. Full Hankel determinant equals Krylov Gram determinant.
        v=V[:,[0]].toarray().ravel()%p
        b=max(2,(m-2)//len(C)+1)
        for levels in range(b,b+12):
            for seed in range(80):
                w=color(E,levels,seed)
                if w is None:continue
                if len(set(w))<levels:continue
                if any(sum(w==z)>len(C)+int(z==w[0]) for z in range(levels)):continue
                U=v.copy()
                h=[]
                for _ in range(2*r-1):
                    h.append(U[0])
                    U=(V@(w*U))%p
                H=np.lib.stride_tricks.sliding_window_view(np.array(h),r)
                # Forward elimination only.
                det=1
                A=H.copy()
                for j in range(r):
                    candidates=np.flatnonzero(A[j:,j])
                    if not len(candidates):
                        det=0
                        break
                    k=j+candidates[0]
                    if j!=k:
                        A[[j,k]]=A[[k,j]]
                        det=-det
                    a=int(A[j,j])
                    det=det*a%p
                    t=A[j+1:,j]*pow(a,-1,p)%p
                    A[j+1:,j+1:]=(A[j+1:,j+1:]-t[:,None]*A[j,j+1:])%p
                if det:break
            else:continue
            break
        else:raise ValueError(name)
        assert det
        results[name]=[m,r,b,levels,seed,det]
        print(name,results[name],flush=True)
    return results

if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
