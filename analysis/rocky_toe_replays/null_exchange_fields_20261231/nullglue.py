"""Exact null intervals and holonomy compatibility of signed K5 minima."""
import itertools as it,json,collections as co
import sympy as s
import numpy as np
E=list(it.combinations(range(5),2));D=s.zeros(5,10)
for k,(i,j) in enumerate(E):D[i,k]=1;D[j,k]=-1
records=[]
for ws in it.product((-1,1),repeat=10):
    neg=[E[i] for i,w in enumerate(ws) if w==-1];pos=[E[i] for i,w in enumerate(ws) if w==1];minor=neg if len(neg)<len(pos) else pos
    if len(minor) not in (3,4) or not set.intersection(*(set(e) for e in minor)):continue
    L=D*s.diag(*ws)*D.T;G=(L+s.ones(5)/5).inv()-s.ones(5)/5
    lengths=tuple((D[:,i].T*G*D[:,i])[0] for i in range(10))
    assert sum(x==0 for x in lengths)==(4 if len(minor)==4 else 1)
    records.append(dict(w=ws,degree=len(minor),lengths=lengths))
assert len(records)==50
# Six squared intervals of any face distinguish all selected cells exactly.
for f in range(5):
    e=[i for i,p in enumerate(E) if f not in p]
    assert len(set(tuple(r['lengths'][i] for i in e) for r in records))==50
def perm_sign(w,p):return tuple(w[E.index(tuple(sorted((p[i],p[j]))))] for i,j in E)
def compose(a,b):return tuple(a[j] for j in b)
idp=tuple(range(5))
def group(gens):
    S={idp};q=[idp]
    while q:
        a=q.pop()
        for b in gens:
            c=compose(a,b)
            if c not in S:S.add(c);q.append(c)
    return S
def analyze(name,complex):
    # Simplices have five ordered global vertices. For each shared facet transport
    # shared labels and transfer the missing label to the new opposite vertex.
    cells=[tuple(sorted(t)) for t in complex]; faces=co.defaultdict(list)
    for ci,c in enumerate(cells):
        for f in range(5):faces[c[:f]+c[f+1:]].append(ci)
    assert max(map(len,faces.values()))<=2
    adj=[[] for _ in cells]
    for fac,cs in faces.items():
        if len(cs)!=2:continue
        i,j=cs
        for a,b in [(i,j),(j,i)]:
            A,B=cells[a],cells[b];missing=next(v for v in A if v not in fac)
            transport=tuple(A.index(v if v in fac else missing) for v in B)
            adj[a].append((b,transport))
    frames={0:idp};stack=[0];gens=set()
    while stack:
        a=stack.pop()
        for b,p in adj[a]:
            B=compose(frames[a],p)
            if b not in frames:frames[b]=B;stack.append(b)
            else:
                old=frames[b];g=compose(B,tuple(old.index(i) for i in idp));gens.add(g)
    assert len(frames)==len(cells)
    H=group(gens)
    compatible=[r for r in records if all(perm_sign(r['w'],p)==r['w'] for p in H)]
    return dict(name=name,simplices=len(cells),paired_faces=sum(len(f)==2 for f in faces.values()),holonomy_order=len(H),fixed_labels=[i for i in idp if all(p[i]==i for p in H)],compatible_minima=len(compatible),compatible_four_null=sum(r['degree']==4 for r in compatible))
cone=[tuple(t)+(5,) for t in it.combinations(range(5),4)]
boundary=list(it.combinations(range(6),5))
def freud(L):
    for x in it.product(range(L),repeat=4):
        for p in it.permutations(range(4)):
            v=list(x);c=[tuple(v)]
            for i in p:v[i]=(v[i]+1)%L;c.append(tuple(v))
            yield tuple(c)
ans=[analyze('two cells',[(0,1,2,3,4),(0,1,2,3,5)]),analyze('cone over boundary of 4-simplex',cone),analyze('boundary of 5-simplex',boundary),analyze('Freudenthal 4-torus L3',freud(3)),analyze('Freudenthal 4-torus L5',freud(5))]
assert [a['compatible_minima'] for a in ans]==[50,2,0,0,50]
# Winding mismatch lower bound on periodic Freudenthal tori. Use one family of edge-disjoint
# dual paths: cross the upper axis-0 face and move coordinate 0 back by adjacent swaps.
def torus_seams(L):
    perms=list(it.permutations(range(4)))
    def simplex(x,p):
        v=list(x);c=[tuple(v)]
        for i in p:v[i]=(v[i]+1)%L;c.append(tuple(v))
        return tuple(c)
    def flat(x,p):return tuple(sorted(simplex(x,p)))
    def link(A,B):
        shared=set(A)&set(B);assert len(shared)==4
        old=next(v for v in A if v not in shared)
        return tuple(A.index(v if v in shared else old) for v in B)
    edgesseen=set();order=[];i=0
    for transverse in it.product(range(L),repeat=3):
        start=(0,)+transverse;A=flat(start,(0,1,2,3));origin=A;piv=idp
        for m in range(L):
            x=((m+1)%L,)+transverse
            for p in [(1,2,3,0),(1,2,0,3),(1,0,2,3),(0,1,2,3)]:
                B=flat(x,p);ell=tuple(sorted((A,B)));assert ell not in edgesseen
                edgesseen.add(ell);piv=compose(piv,link(A,B));A=B
        assert A==origin
        order.append(len(group({piv})));i+=1
    assert set(order)==({1} if L%5==0 else {5})
    # One explicit upper-bound assignment: use color of lifted vertices (unwrapped within each base cube)
    # in a fundamental domain, fixing a single reference minimum on the color labels.
    faces={};mismatch=0;pairs=0;w=records[0]['w']
    for x in it.product(range(L),repeat=4):
        for p in perms:
            v=simplex(x,p)
            colors={vv:(sum(x)+j)%5 for j,vv in enumerate(v)}
            for fac in it.combinations(sorted(v),4):
                # canonical face vector in vertex order
                frame=tuple(colors[a] for a in fac)
                sig=tuple(w[E.index(tuple(sorted((frame[a],frame[b]))))] for a,b in it.combinations(range(4),2))
                # metric intervals rather than sign products distinguish the full star;
                # compare actual interval restrictions.
                rr=records[0]['lengths']
                sig=tuple(rr[E.index(tuple(sorted((frame[a],frame[b]))))] for a,b in it.combinations(range(4),2))
                if fac in faces:
                    mismatch+=int(faces.pop(fac)!=sig);pairs+=1
                else:faces[fac]=sig
    assert not faces
    expected=0 if L%5==0 else 24*L**3
    assert mismatch==expected
    return dict(L=L,edge_disjoint_windings=i,total_dual_edges_on_windings=len(edgesseen),holonomy_order=order[0],constructed_mismatches=mismatch,rigorous_minimum_lower_bound=0 if L%5==0 else L**3)
seams=[torus_seams(L) for L in [3,5]]
# exact all-n inverse-Laplacian null spokes identity for full star.
nrows=[]
for n in range(3,16):
    es=list(it.combinations(range(n),2));d=s.zeros(n,len(es))
    for j,(a,b) in enumerate(es):d[a,j]=1;d[b,j]=-1
    w=[-1 if 0 in p else 1 for p in es]
    L=d*s.diag(*w)*d.T;G=(L+s.ones(n)/n).inv()-s.ones(n)/n
    null=[(d[:,i].T*G*d[:,i])[0] for i in range(n-1)]
    space=[(d[:,i].T*G*d[:,i])[0] for i in range(n-1,len(es))]
    assert set(null)=={0} and set(space)=={s.Rational(2,n-2)}
    nrows.append(dict(n=n,null_spokes=len(null),spacelike_edges=len(space),interval=str(space[0])))
# Exact lower bounds for face mismatch in normalized equal-rate geometry
f=[i for i,e in enumerate(E) if 4 not in e];sep=min(sum((a['lengths'][i]-b['lengths'][i])**2 for i in f) for a,b in it.combinations(records,2))
print(json.dumps(dict(minima=len(records),full_star_minima=sum(r['degree']==4 for r in records),null_counts={str(k):v for k,v in co.Counter(sum(x==0 for x in r['lengths']) for r in records).items()},distinct_face_patterns=50,min_squared_face_separation=str(sep),complexes=ans,dimension_tests=nrows,winding_seams=seams),indent=2))
