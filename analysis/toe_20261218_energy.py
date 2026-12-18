"""Search square-loop energy, counting one unit per negative trace magnitude."""
from toe_20261218_spin_cover import M,edges,np,json,Path
from itertools import combinations
L={}
for i,j,p in edges:
    if i<j:
        L[i,j]=M[tuple(p)]
        L[j,i]=L[i,j].conj().T
idx={e:k for k,e in enumerate(sorted(e for e in L if e[0]<e[1]))}
B=[];weights=[]
for a,b,c,d in combinations(range(27),4):
    for i,j,k,l in [(a,b,c,d),(a,b,d,c),(a,c,b,d)]:
        loop=[(i,j),(j,k),(k,l),(l,i)]
        if all(e in L for e in loop):
            t=round(np.trace(L[l,i]@L[k,l]@L[j,k]@L[i,j]).real)
            if t:
                B.append([idx[tuple(sorted(e))] for e in loop])
                weights.append(t)
B=np.array(B);weights=np.array(weights)
assert len(B)==3510
# Restrict to configurations satisfying the large terms, via binary nullspace.
heavy=B[abs(weights)==4]
signs=np.sign(weights[abs(weights)==4])
masks=[sum(1<<int(i) for i in row) for row in heavy]
by={m:i for i,m in enumerate(masks)}
from collections import Counter
T={};cert=[]
for i,m in enumerate(masks):
    r={i}
    while m:
        k=m.bit_length()
        if k not in T:
            T[k]=m,r
            break
        a,b=T[k]
        m^=a
        r=r^b
    if not m and np.prod(signs[sorted(r)])<0:cert.append(sorted(r))
print(len(T),Counter(map(len,cert)))
def sixers(t,S):
    if len(t)==6:
        yield t
        return
    for i in S:
        yield from sixers(t+[i],[j for j in S if j>i and (i,j) in L])
bases=list(sixers([],list(range(27))))
def labels(t):
    return [tuple(k for k,i in enumerate(t) if (v,i) in L) if v not in t else (-1,t.index(v)) for v in range(27)]
ref=labels(bases[0])
print(len(bases),len(set(ref)))
perm=[]
for t in bases+[bases[0][1:]+bases[0][:1],bases[0][1::-1]+bases[0][2:]]:
    code=labels(t)
    p=[code.index(a) for a in ref]
    e=[idx[tuple(sorted([p[i],p[j]]))] for i,j in idx]
    perm.append([by[sum(1<<e[j] for j in row)] for row in heavy])
def orbit(r):
    queue=[tuple(sorted(r))]
    seen=set(queue)
    for z in queue:
        for p in perm:
            y=tuple(sorted(p[i] for i in z))
            if y not in seen:
                queue.append(y)
                seen.add(y)
    return np.array(queue)
O=orbit(min(cert,key=len))
print(O.shape,np.unique(np.prod(signs[O],axis=1)),np.unique(np.bincount(O.flatten())))
assert O.shape==(216,15) and np.all(np.prod(signs[O],axis=1)==-1)
assert np.all(np.bincount(O.flatten())==12)
assert all(np.all(np.bincount(heavy[o].ravel(),minlength=216)%2==0) for o in O)
out=dict(unit_lower=1080,rank=len(T),orbit=216,seed=heavy[O[0]].tolist())
# An 18-error solution would have to partition every row exactly once.
D=np.zeros((216,270),int)
D[np.arange(216)[:,None],O]=1
cols=[sum(1<<int(k) for k in np.flatnonzero(v)) for v in D.T]
def cover(rest):
    if rest==0:return True
    rows=[i for i in range(216) if (rest>>i)&1]
    options=min(([cols[j] for j in O[i] if cols[j]&rest==cols[j]] for i in rows),key=len)
    return any(cover(rest^m) for m in options)
assert not cover((1<<216)-1)
out.update(heavy_lower=19,weighted_lower=1156)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
