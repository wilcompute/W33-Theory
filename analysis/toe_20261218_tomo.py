"""Compare the printed tomotope action to the vacuum cut and its Golay orbit."""
from toe_20261218_golay_bridge import codes,basis,read,np,Counter,Path,json
from itertools import combinations,product
def mul(a,b):return tuple(a[i] for i in b)
def close(gs):
    Q=[tuple(range(len(gs[0])))];S=set(Q)
    for x in Q:
        for g in gs:
            y=mul(x,g)
            if y not in S:Q.append(y);S.add(y)
    return S
def swap(s):
    x=list(range(12))
    for i,j in s:x[i-1],x[j-1]=j-1,i-1
    return tuple(x)
R=list(map(swap,[[(5,10),(6,9),(7,12),(8,11)],[(1,6),(2,5),(3,8),(4,7)],[(5,9),(6,10),(7,11),(8,12)],[(5,8),(6,7),(9,12),(10,11)]]))
T=close(R)
P=list(map(tuple,read('orbits')['stabilizer']))
A=close(P);P=sorted(A)
I=read('landscape')['split']
index={basis(codes[i][0]).tobytes():j for j,i in enumerate(I)}
B=[tuple(index[basis(codes[i][0][:,np.argsort(p)]).tobytes()] for i in I) for p in P]
def order(x):
    a=x;k=1
    while a!=tuple(range(len(x))):a=mul(a,x);k+=1
    return k
def center(G):return [x for x in G if all(mul(x,y)==mul(y,x) for y in G)]
def profile(G):return [len(G),len(center(G)),dict(sorted(Counter(map(order,G)).items()))]
def halves(G):
    H=close(list({mul(x,x) for x in G}))
    print('square',profile(H))
    layer={frozenset(H)}
    while layer and len(next(iter(layer)))<len(G)//2:
        layer={frozenset(h|{mul(x,y) for y in h}) for h in layer for x in G-h}
    return sorted(layer,key=lambda h:sorted(h))
L=halves(A)
print(profile(T),profile(A),profile(set(B)),len(L))
for h in L:print(profile(h),len({x[0] for x in h}))
def inverse(p):return tuple(map(int,np.argsort(p)))
def cnj(g,x):return mul(mul(g,x),inverse(g))
def syl(G):
    C=sorted({frozenset([x,inverse(x)]) for x in G if order(x)==3},key=sorted)
    return {g:tuple(C.index(frozenset(cnj(g,x) for x in b)) for b in C) for g in G}
def ker(f):return {x for x,v in f.items() if order(v)==1}
def orbit(G):return sorted({frozenset(x[i] for x in G) for i in range(len(next(iter(G))))},key=sorted)
f=syl(A);K=ker(f)
C={x for x in A if all(mul(x,y)==mul(y,x) for y in K)}
print('C',orbit(C))
for x in C:
 if order(x)==2 and len(set(f[x]))==4 and sum(i==j for i,j in enumerate(f[x]))==2:
    U=close([x]+[g for g in C if order(g)==3])
    print(profile(U),list(map(len,orbit(U))),list(map(len,orbit({u for u in U if f[u][0]==0}))))
    if len(U)==24:break
print('A0',profile({x for x in A if x[0]==0}),profile({f[x] for x in A if x[0]==0}))
for i in range(4):
 H=close([r for j,r in enumerate(R) if i!=j])
 print(i,profile(H),list(map(len,orbit(H))))
D=close(R[2:])
def normals(G):
    return sorted({frozenset(close([cnj(g,x) for g in G])) for x in G if order(x)==2},key=lambda h:(len(h),sorted(h)))
e=tuple(range(12))
# On each flag sheet right multiplication by rho_i gives the colored move.
# s3 switches sheets. Encode permutations by their two right factors and switch.
def times(x,y):
    a,b,i=x;c,d,j=y
    if i:c,d=d,c
    return (mul(a,c),mul(b,d),i^j)
s=[(R[i],R[i],0) for i in (0,1)]+[(R[2],R[3],0),(e,e,1)]
def walk(gs):
    q=[(e,e,0)];words={q[0]:''}
    for x in q:
        for j,y in enumerate(gs):
            z=times(x,y)
            if z not in words:words[z]=words[x]+str(j);q.append(z)
    return words
words=walk(s)
assert len(words)==18432
H=close(R[:3])
# All regular mixed products with left H and a right dihedral containing s3.
# The even-sheet half is necessarily the graph of an involution on a 4-group.
def four():
    for x in sorted(T):
        if order(x)==4:yield close([x])
    for x,y in combinations(sorted(T),2):
        if order(x)==order(y)==2 and mul(x,y)==mul(y,x):yield close([x,y])
groups=sorted({frozenset(g) for g in four() if len(g&H)==1},key=sorted)
from itertools import permutations
def score(k):
    return sum(times(g,r)==times(t,g) for g in k for r in s for t in s)
choices=[]
for g in groups:
    for a in permutations(sorted(g-{e})):
        m=dict(zip(sorted(g-{e}),a));m[e]=e
        if all(x==m[x] for x in g) or any(m[m[x]]!=x or m[mul(x,y)]!=mul(m[x],m[y]) for x in g for y in g):continue
        k={(x,m[x],b) for x in g for b in range(2)}
        assert len({(mul(h,x),b) for h in H for x,y,b in k})==192
        choices.append((score(k),sorted((words[x] for x in k),key=lambda w:(len(w),w))))
print(len(groups),Counter(x for x,w in choices),max(choices))
octads=orbit(K)
parts=[np.array([int(i in b) for i in range(24)]) for b in octads]
def contains(M,b):return len(basis(np.vstack([M,b])))==len(M)
n8=[sum(contains(M,b) for b in parts) for M,_ in codes]
print(Counter(n8),Counter(n8[i] for i in I))
print('B',len({b[0] for b in B}),len({b[0] for x,b in zip(P,B) if x in U}),len({b[0] for x,b in zip(P,B) if x in K}))
print('U all',[(len(g),len({x[0] for x in g})) for g in {frozenset(close([x]+[y for y in C if order(y)==3])) for x in C if order(x)==2 and order(f[x])==2 and sum(i==j for i,j in enumerate(f[x]))==2}])
print('short',min((sum(map(len,w)),w) for x,w in choices if x==12))
from toe_20261218_golay_bridge import kernel,span
common=kernel(basis(np.vstack([m for m,b in codes])))
print(Counter(Counter(map(tuple,common.T)).values()))
print('pair',profile(set(B)))
_,reps=np.unique(common.T,axis=0,return_index=True)
W=span(common);Q=W[W.sum(1)==8][:,reps]
print(Counter(map(int,(Q.T@Q)[np.triu_indices(12,1)])))
print([len({tuple(sorted(x[i] for i in np.flatnonzero(w))) for x in A}) for w in W if w.sum()==8])
z=tuple(next(j for j in range(24) if j!=i and np.array_equal(common[:,i],common[:,j])) for i in range(24))
print('z',z,z in A,z in center(A))
print('fixed',Counter(len(basis(m^m[:,z])) for m,b in codes))
print('CSS',Counter((len(basis(b^b[:,z])),len(basis(np.vstack([b,b[:,z]])))) for m,b in codes))
print('K',Counter(len({basis(m[:,x]).tobytes() for x in K}) for m,b in codes))
# Test which pair flips transport one completion to another.
look={basis(m).tobytes():i for i,(m,b) in enumerate(codes)}
pairs=[(i,j) for i,j in enumerate(z) if i<j]
def flip(v):
    x=list(range(24))
    for k,(i,j) in enumerate(pairs):
        if v>>k&1:x[i],x[j]=j,i
    return x
hit={v:look.get(basis(codes[0][0][:,flip(v)]).tobytes()) for v in range(4096)}
hit={k:v for k,v in hit.items() if v is not None}
print('hit',len(hit),len(set(hit.values())),Counter(k.bit_count() for k in hit))
print('linear?',all(a^b in hit for a in hit for b in hit))
print('common S',Counter(len(basis(np.vstack([common,b]))) for m,b in codes))
print('orbit n',Counter(len({tuple(sorted(x[i] for i in np.flatnonzero(w))) for x in K}) for w in W if w.sum()==8))
assert len(A)==192 and len(T)==96 and len(L)==7 and len(set(B))==96
assert len(H)==len(U)==len(set(f.values()))==24 and len(U&K)==1
assert profile(K)==[8,2,{1:1,2:5,4:2}] and len({x[0] for x in U})==24
assert len(choices)==60 and len(groups)==28
assert len(common)==6 and z in center(A) and set(n8)=={3}
assert all(len(basis(m^m[:,z]))==6 and len(basis(np.vstack([common,b])))==10 for m,b in codes)
# One-dimensional character content of permutation modules by Frobenius reciprocity.
def sign_count(stab):return sum(stab<=h for h in L)
counts=[sign_count({x for x in A if x[0]==0}),sign_count({x for x,y in zip(P,B) if y[0]==0}),sign_count({P[0]})]
print('signs',counts)
assert P[0]==tuple(range(24))
out=dict(vacuum=profile(A),tomotope=profile(T),split=profile(set(B)),index_two=[profile(h) for h in L],
    octads=[sorted(b) for b in octads],central=z,signs=counts,
    pair_incidence=Counter(map(int,(Q.T@Q)[np.triu_indices(12,1)])),
    transversals=len(groups),score_hist=Counter(x for x,w in choices),
    witness=min((sum(map(len,w)),w) for x,w in choices if x==12)[1],
    left_factor=sorted(U),right_factor=sorted(K),flip_hits=hit)
# Erase the tomotope marking. Classify all one-dimensional lifts of the common code.
from collections import defaultdict
check=kernel(common)
lifts=defaultdict(list)
for i,(m,b) in enumerate(codes):
    for w in span(basis((m@check.T)%2))[1:]:
        lifts[tuple(map(int,w))].append(i)
print('all lifts',Counter(map(len,lifts.values())))
nine=[x for x,v in lifts.items() if len(v)==32]
six=[x for x in nine if any(set(lifts[x]).isdisjoint(lifts[y]) for y in nine)]
t=read('tomo_fibers')
assert sorted(map(tuple,t['incidence']))==sorted(tuple(lifts[x]) for x in six for _ in range(4))
assert t['octads']==out['octads']
def xor(x,y):return tuple(i^j for i,j in zip(x,y))
edgesums=Counter(xor(x,y) for x,y in combinations(six,2) if set(lifts[x])&set(lifts[y]))
print('sums',len(edgesums),Counter(edgesums.values()),len(basis(np.array(six))))
print('antipodal',Counter(xor(x,y) for x,y in combinations(six,2) if not set(lifts[x])&set(lifts[y])))
print('extra',[len(set(lifts[x])&{i for i,e in enumerate(t['edges']) if not e}) for x in nine if x not in six])
b4=basis(np.array(six))
space=set(map(tuple,span(b4).tolist()))
print('space',Counter(len(lifts.get(v,[])) for v in space),[x in space for x in nine])
print('other',[(x,len(lifts.get(x,[]))) for x in space-set(six)-set(edgesums)])
lines=Counter(tuple(sorted(x for x in space if i in lifts.get(x,[]))) for i in range(128))
print('lines',Counter((len(x),len(set(x)&set(six)),n) for x,n in lines.items()))
print('rank',len(basis(np.array(list(edgesums)))),len(basis(np.array(list(space-set(six)-set(edgesums))))))
bycheck=Counter()
for i,(m,b) in enumerate(codes):
    cb=set(map(tuple,span(basis(b@check.T%2)).tolist()))&space
    bycheck[len(t['edges'][i]),len(cb),len(set(six)&cb),sum(i in lifts[x] for x in space)]+=1
print(bycheck)
assert bycheck=={(2,4,2,3):96,(0,1,0,0):16,(0,4,0,3):16}
missing=space-set(six)-set(edgesums)
assert len(space)==16 and len(missing)==4 and len(basis(np.array(list(missing))))==2
assert len(basis(np.array(list(edgesums))))==3
assert Counter((len(x),len(set(x)&set(six)),n) for x,n in lines.items())=={(3,2,8):12,(3,0,4):4,(0,0,16):1}
assert len(edgesums)==6 and set(edgesums.values())=={2}
assert set(edgesums)=={x for x,v in lifts.items() if len(v)==24}
assert all(set(xor(a,b) for a,b in combinations(g,2))==set(g) for g in lines)
def label(v):return ''.join(map(str,v))
out.update(lift_histogram=Counter(map(len,lifts.values())),vertices=list(map(label,six)),absent=sorted(map(label,missing)),
           quotient_basis=b4.tolist(),intersection_lines=[dict(points=list(map(label,g)),count=n) for g,n in lines.items()],
           hyperplane=sorted(map(label,edgesums)),check_table={str(k):v for k,v in bycheck.items()})
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
