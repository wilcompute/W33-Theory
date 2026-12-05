"""Binary Gaussian-Pascal incidence complex over F3 and equivariant torus split.
Requires NumPy; all ranks and syndrome tests use exact modular integers.
Run: python analysis/toe_20261204_pascal_incidence_qutrit.py
"""
from itertools import combinations, product
from collections import Counter
import json
import numpy as np

def rank(a,p=3):
    a=np.array(a,dtype=np.int64).copy()%p
    r=0
    for j in range(a.shape[1]):
        t=next((i for i in range(r,a.shape[0]) if a[i,j]),None)
        if t is None: continue
        a[[r,t]]=a[[t,r]]
        a[r]=a[r]*pow(int(a[r,j]),-1,p)%p
        a=(a-a[:,j,None]*a[r]+(np.arange(a.shape[0])==r)[:,None]*a[r])%p
        r+=1
        if r==a.shape[0]: break
    return r

def subspaces(n):
    levels=[{frozenset([0])}]
    for k in range(n):
        levels.append({u|frozenset(x^v for x in u)
                       for u in levels[-1] for v in range(1,2**n) if v not in u})
    return [sorted(z,key=lambda x:tuple(sorted(x))) for z in levels]

def boundary(levels):
    return [np.array([[int(a<=b) for b in hi] for a in lo],dtype=np.int64)
            for lo,hi in zip(levels,levels[1:])]

def radius3(A,G,coords):
    # Any vector of weight <=6 splits into two vectors of weight <=3
    # whose difference is that vector. Equal syndromes detect all cycles.
    seen={}; cycles=set(); hist=Counter(); rb=rank(G)
    for w in range(4):
        for supp in combinations(coords,w):
            for val in product([1,2],repeat=w):
                z=np.zeros(A.shape[1],dtype=np.int64);z[list(supp)]=val
                s=tuple(A@z%3)
                for old in seen.get(s,[]):
                    v=(z-old)%3;wt=int(np.count_nonzero(v))
                    if not wt:continue
                    hist[wt]+=1
                    if rank(np.vstack([G,v]))>rb:
                        cycles.add(tuple(v));cycles.add(tuple(-v%3))
                seen.setdefault(s,[]).append(z)
    assert set(hist)=={6} and cycles
    return {"vectors_tested":sum(map(len,seen.values())),
            "collision_weights":dict(hist),"distance":6,
            "signed_weight6_logicals":len(cycles),
            "witness":list(map(int,min(cycles)))}

def main():
    results={"field_geometry":2,"field_code":3,"rows":{}}
    for n in range(2,7):
        L=subspaces(n);D=boundary(L);r=[rank(x) for x in D]
        assert all(not np.any(a@b%3) for a,b in zip(D,D[1:]))
        h=[len(l)-a-b for l,a,b in zip(L,[0]+r,r+[0])]
        results["rows"][n]={"counts":[len(l) for l in L],"ranks":r,"homology":h}
    L=subspaces(4); A,B=boundary(L)[1:3]; G=B.T
    assert rank(A)==rank(G)==14 and not np.any(A@B%3)
    def perp(u):
        return frozenset(x for x in range(16) if all((x&y).bit_count()%2==0 for y in u))
    P=[L[2].index(perp(u)) for u in L[2]]
    R=[L[3].index(perp(u)) for u in L[1]]
    assert np.array_equal(A,G[np.ix_(R,P)])
    results["full_distance"]=radius3(A,G,list(range(35)))
    # Polarity exchanges the two check spaces and proves dX=dZ.
    a=[1]
    for _ in range(6):
        x=a[-1]<<1;a.append(x^11 if x&8 else x)
    assert len(set(a))==7
    I=[i for i,U in enumerate(L[2]) if all(x<8 for x in U)]
    R0=[i for i,U in enumerate(L[2]) if 8 in U]
    F=I+R0; S=sorted(set(range(35))-set(F))
    assert (len(I),len(R0),len(S))==(7,7,21)
    D={a.index(x) for x in [1,2,3]}; assert D=={0,1,3}
    plus={tuple(sorted((i+j)%7 for j in D)):i for i in range(7)}
    minus={tuple(sorted((i-j)%7 for j in D)):i for i in range(7)}
    AP={tuple(sorted(((m-d)%7,m,(m+d)%7))):((m-d)%7,(m+d)%7)
        for m in range(7) for d in [1,2,3]}
    assert len(set(plus)|set(minus)|set(AP))==35
    maps={t:L[2].index(frozenset([0]+[a[j] for j in t])) for t in plus}
    c=next(c for c in range(7) if {2*x%7 for x in D}=={(x+c)%7 for x in D})
    for t,i in minus.items():
        x=a[(i-c)%7];maps[t]=L[2].index(frozenset([0,8,8^x,x]))
    for t,(i,j) in AP.items():
        maps[t]=L[2].index(frozenset([0,8^a[i],8^a[j],a[i]^a[j]]))
    assert len(set(maps.values()))==35
    assert {maps[t] for t in plus}==set(I)
    assert {maps[t] for t in minus}==set(R0)
    assert {maps[t] for t in AP}==set(S)
    for mul,shift in [(1,1),(2,0)]:
        def action(x):
            lo=x&7
            return (x&8)|(0 if not lo else a[(mul*a.index(lo)+shift)%7])
        assert all(L[2][maps[tuple(sorted((mul*x+shift)%7 for x in t))]]
                   ==frozenset(action(x) for x in L[2][i]) for t,i in maps.items())
    results["map"]=[{"triangle":list(t),"subspace":sorted(L[2][i])}
                    for t,i in sorted(maps.items())]
    results["support"]={}
    for name,T in [("infinity",I),("radial",R0),("faces",F),("secants",S)]:
        R1=sorted(set(range(35))-set(T));out=[]
        for H,J in [(A,G),(G,A)]:
            cycles=len(T)-rank(H[:,T])
            stab=rank(J)-rank(J[:,R1])
            out.append({"cycles":cycles,"stabilizers":stab,"logicals":cycles-stab})
        results["support"][name]=out
    assert [v["logicals"] for v in results["support"]["faces"]]==[0,0]
    assert [v["logicals"] for v in results["support"]["secants"]]==[7,7]
    results["restricted_distance"]=[radius3(H,J,S) for H,J in [(A,G),(G,A)]]
    assert all(z["signed_weight6_logicals"]==56 for z in results["restricted_distance"])
    allS=np.isin(np.arange(35),S).astype(int)
    assert rank(np.vstack([A,allS]))==rank(A)
    assert rank(np.vstack([G,allS]))==rank(G)
    results["code"]=[35,7,6]
    results["face_erasure"]={"erased":14,"remaining":21,"logical_qutrits":7,
                            "local_stabilizer_rank":2,"mixed_gauge_qutrits":12}
    print(json.dumps(results,indent=2))

if __name__=="__main__":main()
