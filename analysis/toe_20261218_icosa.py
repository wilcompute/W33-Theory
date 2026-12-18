"""Enumerate clique minima using triangle consistency and GF(2) extension."""
from toe_20261218_sixbound import *
from collections import defaultdict
owners=defaultdict(list)
patterns=[]
for k,V in enumerate(bases):
    a=[idx[e] for e in combinations(V,2)]
    sel=np.isin(B,a).all(1)
    x=np.ones((1024,216),dtype=np.int8)
    x[:,a[5:]]=1-2*((np.arange(1024)[:,None]>>np.arange(10))&1)
    E=(weights[sel]*np.prod(x[:,B[sel]],axis=2)<0).sum(1)
    patterns.append(x[E==15])
    for t in combinations(V,3):owners[t].append(k)
assert all(len(a)==2 for a in owners.values())
def edges(t):return [idx[e] for e in combinations(t,2)]
nbr=[[] for V in bases]
for t,(i,j) in owners.items():
    for a,b in [(i,j),(j,i)]:
        vals=[np.prod(patterns[k][:,edges(t)],axis=1) for k in (a,b)]
        nbr[a].append((b,[sum(1<<int(r) for r in np.flatnonzero(vals[1]==v)) for v in vals[0]]))
# Express the extension in terms of the 720 triangle bits.
piv={};relations=[]
for k,t in enumerate(owners):
    mask=sum(1<<j for j in edges(t))
    y=1<<k
    while mask:
        i=mask.bit_length()-1
        if i not in piv:
            piv[i]=(mask,y)
            break
        u,v=piv[i];mask^=u;y^=v
    if not mask:relations.append(y)
assert len(piv)==190
hits=Counter()
words=[]; edge_states=[]
def finish(d):
    z=sum(1<<k for k,(t,(a,b)) in enumerate(owners.items()) if np.prod(patterns[a][d[a].bit_length()-1,edges(t)])<0)
    if any((z&r).bit_count()%2 for r in relations):return
    x=0
    for i,(m,v) in sorted(piv.items()):
        x|=(((z&v).bit_count()+(x&m).bit_count())%2)<<i
    w=weights*np.prod(np.array([1-2*((x>>i)&1) for i in range(216)])[B],axis=1)
    assert (w==-1).sum()==1080
    hits[int((w==-4).sum())]+=1
    words.append(z); edge_states.append(x)
def search(d,remaining):
    if not remaining:
        finish(d)
        return
    i=min(remaining,key=lambda j:d[j].bit_count())
    mask=d[i]
    while mask:
        bit=mask&-mask;mask-=bit
        D=d.copy();D[i]=bit
        for j,compat in nbr[i]:
            D[j]&=compat[bit.bit_length()-1]
            if not D[j]:break
        else:search(D,remaining-{i})
search([4095]*72,set(range(72)))
print(hits)
assert hits=={162:240}
Q=np.array([[720-2*(x^y).bit_count() for x in words] for y in words])
print(Counter(Q[0]),np.unique(np.linalg.eigvalsh(Q).round(6),return_counts=True))
assert all(Counter(r)==Counter(Q[0]) for r in Q)
for q in sorted(set(Q[0]),reverse=True)[1:-1]:
    G=(Q==q).astype(int)
    print(q,np.unique(np.linalg.eigvalsh(G).round(6),return_counts=True))
ix=[i for i in range(240) if i<np.argmin(Q[i])]
A=(Q[np.ix_(ix,ix)]==0).astype(int)
print('SRG',np.unique(A@A-4*A,return_counts=True))
def rank2(A):
    D=A.copy()%2
    piv=[]
    for i in range(D.shape[1]):
        j=len(piv)
        nz=np.flatnonzero(D[j:,i])
        if not len(nz):continue
        D[[j,j+nz[0]]]=D[[j+nz[0],j]]
        t=D[:,i].copy();t[j]=0
        D^=np.outer(t,D[j])
        piv.append(i)
    return piv
# Explicit graph isomorphism to E8 root lines. Doubled coordinates.
from itertools import product
roots=[]
for i,j in combinations(range(8),2):
    for t in (-2,2):
        v=[0]*8;v[i]=2;v[j]=t;roots.append(v)
roots+= [[1]+list(v) for v in product([-1,1],repeat=7) if np.prod(v)==1]
R=np.array(roots)
T=(abs(R@R.T)==4).astype(int)
def simple(G):
    # E8 Dynkin tree with leaves at distances 1,2,4 from the branch
    parents=[-1,0,1,2,3,0,5,0]
    def dfs(path):
        n=len(path)
        if n==8:return path
        target=np.array([int(i==parents[n]) for i in range(n)])
        for j in np.flatnonzero((G[:,path]==target).all(1)):
            if j in path:continue
            p=dfs(path+[int(j)])
            if p:return p
    return dfs([])
aa,bb=simple(A),simple(T)
assert len(rank2(A))==len(rank2(A[np.ix_(aa,aa)]))==8
lookup={tuple(r):i for i,r in enumerate(T[:,bb])}
perm=[lookup[tuple(r)] for r in A[:,aa]]
assert len(set(perm))==120 and np.array_equal(A,T[np.ix_(perm,perm)])
assert np.array_equal(Q@Q,7200*Q) and np.trace(Q)==24*7200
# Save each lift by its 720 triangle signs in lexicographic order.
keys=sorted(owners)
cols=[list(owners).index(t) for t in keys]
def normalize(z):
    return hex(sum(((z>>i)&1)<<j for j,i in enumerate(cols)))
links=[dict(negative_bits=normalize(words[i]),root2=R[j].tolist()) for i,j in zip(ix,perm)]
print('verified',len(links))
out=dict(global_heavy=hits,rank=24,neighbors={int(k):v for k,v in Counter(Q[0]).items()},e8_lines=links)
L=abs(Q[np.ix_(ix,ix)])
for v in [240,120,0]:
    j=np.flatnonzero(L[0]==v)
    print(v,Counter(L[j[0],j]), np.unique(np.linalg.eigvalsh(A[np.ix_(j,j)]).round(4),return_counts=True))
ref=np.array([[int(tuple(sorted((i,j))) in idx) for j in range(27)] for i in range(27)])
def labeling(G):
    def clique(C,U):
        if len(C)==6:return C
        for i in U:
            y=clique(C+[i],[j for j in U if i<j and G[i,j]])
            if y:return y
    six=clique([],list(range(27)))
    return [tuple(G[i,six]) for i in range(27)]
labels=labeling(ref)
assert len(set(labels))==27
rank6=Counter()
for k in range(120):
    j=np.flatnonzero(L[k]==240)
    G=A[np.ix_(j,j)]
    codes=labeling(G); order=[codes.index(t) for t in labels]
    assert np.array_equal(G[np.ix_(order,order)],ref)
    links[k]['schlafli']=j[order].tolist()
    j=np.flatnonzero(L[k]==120)
    Y=R[np.array(perm)[j]]
    rank6[np.linalg.matrix_rank(Y)]+=1
    if k==0:print('pairs',Counter((Y@Y.T).ravel()),np.linalg.eigvalsh(Y.T@Y))
print(rank6)
Z=R[perm]
planes=Counter()
for k in range(120):
    Y=Z[L[k]==120]
    tri=tuple(np.flatnonzero((Z@Y.T==0).all(1)).tolist())
    planes[tri]+=1
    assert len(tri)==3 and k in tri
    assert np.all(abs(Z[list(tri)]@Z[list(tri)].T)==4+4*np.eye(3))
    roots6=set(map(tuple,np.vstack([Y,-Y])))
    for y in Y:
        assert all(tuple(z) in roots6 for z in Y-(Y@y//4)[:,None]*y)
print(len(planes),Counter(planes.values()))
P=list(planes)
assert len(P)==40 and set(planes.values())=={3}
assert sorted(sum(map(list,P),[]))==list(range(120))
ortho=np.array([[int(not (Z[list(p)]@Z[list(q)].T).any()) for q in P] for p in P])
assert np.all(ortho.sum(1)==12) and np.array_equal(ortho@ortho,8*np.eye(40)-2*ortho+4)
def rotation(p):
    x,y=Z[list(p[:2])]
    if x@y==4:y=-y
    return np.array([x,y,-x-y])
frames=[rotation(p) for p in P]
D={0:1}
while len(D)<40:
    i,j=next((i,j) for i in D for j in range(40) if j not in D and not ortho[i,j])
    m=frames[i]@frames[j].T
    ds=[d for d in [1,-1] if np.array_equal(m,np.roll(m,(D[i],d),(0,1)))]
    assert len(ds)==1
    D[j]=ds[0]
X=np.vstack(frames)
Y=np.vstack([np.roll(f,-D[i],axis=0) for i,f in enumerate(frames)])
assert np.array_equal(X@X.T,Y@Y.T)
C=X.T@Y
assert np.array_equal(X.T@X,120*np.eye(8))
assert np.array_equal(C@C+120*C+14400*np.eye(8),np.zeros((8,8)))
out.update(planes=P,rotation_times_120=C.tolist())
print('rotation verified',Counter(C.flatten()))
points=np.array([v for v in product(range(3),repeat=4) if any(v) and next(z for z in v if z)==1])
J=np.kron(np.eye(2,dtype=int),[[0,1],[-1,0]])
target=((points@J@points.T)%3==0).astype(int)-np.eye(40,dtype=int)
def iso(d):
    if len(d)==40:return d
    options=[]
    for i in range(40):
        if i in d:continue
        candidates=[j for j in range(40) if j not in d.values() and all(ortho[i,k]==target[j,l] for k,l in d.items())]
        if not candidates:return
        options.append((len(candidates),i,candidates))
    _,i,candidates=min(options)
    for j in candidates:
        r=iso(dict(list(d.items())+[(i,j)]))
        if r:return r
mapping=iso({})
order=[mapping[k] for k in range(40)]
assert np.array_equal(target[np.ix_(order,order)],ortho)
out.update(symplectic=points[order].tolist())
Path(__file__).with_suffix('.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
assert all((720-(z^w).bit_count())>=0 for z in words for w in words)
assert len(set(words))==240 and all((z^((1<<720)-1)) in words for z in words)
assert rank6=={6:120}
