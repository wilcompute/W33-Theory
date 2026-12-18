"""Reconstruct inherited forms and all abstract polarizations of the vacuum four-space."""
from toe_20261218_golay_bridge import *
from itertools import permutations,product
t=read('tomo')
C=hull
check=kernel(C)
V=np.array(t['quotient_basis'])
rep=np.zeros((4,24),int);rep[:,np.setdiff1d(np.arange(24),np.argmax(basis(C),1))]=V
assert not (rep@C.T%2).any()
vectors=span(rep)
v=span(np.eye(4,dtype=int))
def label(u):return ''.join(map(str,u))
labels=list(map(label,span(V)))
six=[labels.index(x) for x in t['vertices']]
L=[labels.index(x) for x in t['absent']]
print('L',L,'six',six,'form',rep@rep.T%2,'q',vectors.sum(1)//2%2)
print('weights',[Counter(map(int,(span(C)^x).sum(1))) for x in vectors][:5])
def action(p):return tuple(labels.index(label(x)) for x in vectors[:,p]@check.T%2)
def group(gens):
    l=[tuple(range(16))]
    for a in l:
        for b in gens:
            c=tuple(a[j] for j in b)
            if c not in l:l.append(c)
    return l
A=group([action(p) for p in read('orbits')['stabilizer']])
X=group([action(p) for p in t['left_factor']])
K=group([action(p) for p in t['right_factor']])
print('images',len(A),len(X),len(K))
H=set(map(int,span(basis(v[[labels.index(x) for x in t["hyperplane"]]]))@(1<<np.arange(4))))
forms=[]
for bits in product(range(2),repeat=6):
    F=np.zeros((4,4),int);F[np.triu_indices(4,1)]=bits;F+=F.T
    if len(basis(F))!=4:continue
    P=v@F@v.T%2
    perp=next(i for i in range(1,16) if not P[i,sorted(H)].any())
    rows=dict(form=F.tolist(),fixed=all(np.array_equal(P,P[np.ix_(a,a)]) for a in A),L_isotropic=not P[np.ix_(L,L)].any(),pole=perp,pole_in_L=perp in L,commuting=sum(P[x,y]==0 for x,y in combinations(six,2)))
    rows['commuting']=int(rows['commuting']);forms.append(rows)
print(Counter((r['fixed'],r['L_isotropic'],r['pole_in_L'],r['commuting']) for r in forms))
print([r for r in forms if r['fixed']])
F,=[np.array(r['form']) for r in forms if r['fixed']]
P=v@F@v.T%2
print('P',P[np.ix_(six,six)])
print('L',L,'fixed', [i for i in range(16) if all(a[i]==i for a in A)])
print('weights',[(i,int((vectors[i]^span(C)).sum(1).min())) for i in range(16)])
print('lines',Counter((r['count'],int(P[tuple(labels.index(x) for x in r['points'][:2])])) for r in t['intersection_lines'] if r['points']))
def sector(b):
    s=[i for i,x in enumerate(vectors) if len(basis(np.vstack([b,x])))==10]
    return 'zero' if len(s)==1 else 'inside' if set(s)<=H else 'bad'
def inspect(b):
    k=kernel(b);u=span(k)
    dual=[i for i,x in enumerate(vectors) if not (x@b.T%2).any()]
    return (len(dual),int((u.sum(1)==4).sum()),int((span(b).sum(1)==8).sum()),int((rep@b.T%2).sum()))
print(Counter((sector(b),inspect(b)[:3]) for _,b in codes))
from toe_20261218_switch import Y,log,edges,solve
from sympy.combinatorics import PermutationGroup,Permutation
G=PermutationGroup([Permutation(p) for p in read('orbits')['stabilizer']])
def logical(p):
    b=basis(Y[0][:,p]);j=next(i for i,y in enumerate(Y) if np.array_equal(y,b))
    M=(log[0][:,p]@solve(np.vstack([log[j],b]))[0])[:,:4]%2
    return M@edges.get((j,0),np.eye(4,dtype=int))%2
def octs(p):return tuple(t['octads'].index(sorted(p[i] for i in o)) for o in t['octads'])
def lin(p):return v[list(action(p))][[1,2,4,8]]
def key(a):return a.tobytes()
ps=[p.array_form for p in G.generate_schreier_sims()]
acts=[(key(lin(p)),key(logical(p)),octs(p)) for p in ps]
print('joint',len(set(acts)),[len(set(a[i] for a in acts)) for i in range(3)])
print('reps',[(i,sector(codes[i][1])) for i in [4,14,112]])
def mats(k):return np.frombuffer(k,dtype=int).reshape(4,4)
pairs=list(set((a,b) for a,b,c in acts))
print('pair',len(pairs),len(set((x,z) for x,y,z in acts)))
print('joint kernel',[(mats(x),mats(y)) for x,y in pairs if np.array_equal(mats(x),np.eye(4))])
eq=[]
for x,y in pairs:
    eq.extend([np.kron(mats(x),np.eye(4,dtype=int))^np.kron(np.eye(4,dtype=int),mats(y).T)])
Z=span(kernel(np.vstack(eq)))
print('hom',Counter(len(basis(u.reshape(4,4))) for u in Z))
print('B',log[0]@log[0].T%2)
print('sects',Counter(sector(b) for b in Y))
T=Z[1].reshape(4,4)
J=log[0]@log[0].T%2
print('map',T,'pairing',T@J@T.T%2,'kernel',np.where(~(v@T%2).any(1)))
def local(j):
    return set((span(basis(T@edges.get((0,j),np.eye(4,dtype=int))%2))@(1<<np.arange(4))).tolist())-{0}
def freq(j):
    return np.array([int(((x^span(Y[j])).sum(1)==4).sum()) for x in span(log[j])])
print('type',Counter((sector(b),tuple(sorted(freq(j)[list(local(j))]))) for j,b in enumerate(Y)))
print('octads map',[(octs(p),[action(p)[i] for i in [1,2,3]]) for p in ps[:5]])
print('dists',Counter((sector(b),tuple(sorted(int((x@log[j]%2^span(b)).sum(1).min()) for x in v[list(local(j))]))) for j,b in enumerate(Y)))
W0=[i for i in range(1,16) if not P[i,L].any()]
align=[p for p in permutations(W0) if all(tuple(p[octs(a).index(i)] for i in range(3))==tuple(action(a)[p[i]] for i in range(3)) for a in ps)]
print('align',align)
print('total',Counter((sector(b),tuple(sorted(int(((x@log[j]%2^span(b)).sum(1)==8).sum()) for x in v[list(local(j))]))) for j,b in enumerate(Y)))
assert len(forms)==28 and len(A)==6 and align==[(1,2,3)]
assert not (rep@rep.T%2).any() and not (vectors.sum(1)%4).any()
assert len(set(acts))==len(pairs)==12 and len(Z)==2
assert all(np.array_equal(mats(x)@T%2,T@mats(y)%2) for x,y in pairs)
assert set(np.flatnonzero(~(v@T%2).any(1)))==set(L)
assert not (T@J@T.T%2).any()
assert all(np.array_equal(mats(y)@J@mats(y).T%2,J) for x,y in pairs)
# On both logical types X and Z, transport is the same, with the dot pairing J.
# Uniform sum of all four-body pure X and Z strings, projected to the CSS space.
import sympy as sp
results=[]
for j,b in enumerate(Y):
    d=freq(j)
    JJ=log[j]@log[j].T%2
    assert len(basis(JJ))==4
    I=sorted(local(j))
    assert not (v[I]@JJ@v[I].T%2).any()
    U=span(b)
    ds=[(x@log[j]%2^U).sum(1) for x in v[I]]
    mins=sorted(int(x.min()) for x in ds)
    kind=sector(b)
    assert mins==dict(zero=[8]*3,inside=[4]*3,bad=[4,8,8])[kind]
    assert len(basis(rep@b.T%2))==dict(zero=4,inside=2,bad=2)[kind]
    h=None
    if kind!='bad':
        s=1-2*(v@JJ@v.T%2)
        E=np.diag(s@d)+d[np.bitwise_xor.outer(np.arange(16),np.arange(16))]
        h=str(sp.factor(sp.Matrix(E).charpoly().as_expr()))
    results.append(dict(index=j,sector=kind,labels=I,minima=mins,octad_counts=[int((x==8).sum()) for x in ds],weight4=d.tolist(),characteristic=h))
print(Counter((x['sector'],x['characteristic']) for x in results))
# Family permutation symmetry, canonical kinetic terms and a scalar Higgs.
# All invariant matrices are linear combinations of diagonal and off-diagonal sums.
perms=[np.eye(3,dtype=int)[list(p)] for p in permutations(range(3))]
assert sp.Matrix(np.vstack([np.kron(p,p)-np.eye(9,dtype=int) for p in perms])).rank()==7
# Exhaust all octad permutations on the 192 inherited elements.
assert len(set(octs(p) for p in ps))==6
trial=[]
for i,(m,b) in enumerate(codes):
    stab=[p for p in ps if not (m[:,p]@m.T%2).any()]
    trial.append((sector(b),len(stab),len(set(octs(p) for p in stab))))
print(Counter(trial))
data=dict(trial=trial,forms=forms,pairing=F.tolist(),fixed_plane=L,octad_axes=align[0],coordinates=six,commutator=P[np.ix_(six,six)].tolist(),
    logical_pairing=J.tolist(),map=T.tolist(),sectors=results,joint=[(mats(a).tolist(),mats(b).tolist()) for a,b in sorted(pairs)])
four=[i for i,(s,n,k) in enumerate(trial) if s=='inside' and k==6]
assert len(four)==4
def quad(p):
    return tuple(next(j for j in four if not (codes[i][0][:,p]@codes[j][0].T%2).any()) for i in four)
quad_image=set(map(quad,ps))
print('four',four,len(quad_image),len(set(codes[i][1].tobytes() for i in four)),len({(quad(p),octs(p)) for p in ps}))
data.update(selected=four,image=sorted(quad_image))
assert len(quad_image)==4 and len({(quad(p),octs(p)) for p in ps})==24
assert all(tuple(img[four.index(j)] for j in img)==tuple(four) for img in quad_image)
assert len(set(codes[i][1].tobytes() for i in four))==2
loss={r['index']:r['loss'] for r in read('logical_six')}
assert loss[14]==loss[112]
coef=[a-b for a,b in zip(loss[4],loss[14])]
p=sp.Symbol('p')
diff=sp.factor(sum(x*p**i*(1-p)**(24-i) for i,x in enumerate(coef)))
poly=sp.Poly(sp.cancel(diff/(2*p**6*(1-p)**12)),p)
assert poly.count_roots(0,1)==1
root=next(float(sp.re(x)) for x in poly.nroots() if x.is_real and 0<x<1)
s3=read('octad_s3')
assert list(map(len,s3))==[2,8]
for entry in sum(s3,[]):
    assert entry['trace_profile']=={'(1, 196883)':1,'(2, 275)':3,'(3, -1)':2}
    assert entry['h1']==0
data.update(loss_difference=str(diff),crossing=root)
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=1)+'\n')
