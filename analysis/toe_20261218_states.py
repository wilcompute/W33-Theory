"""Wavefunctions, physical overlaps and virtual pair flips."""
from toe_20261218_golay_bridge import *
from itertools import product
four=read('polar')['selected']
def state(b):
    u=span(kernel(b));return basis(np.vstack([b,u[u.sum(1)==4]]))
D=[state(codes[i][1]) for i in four]
def overlap(a,b):return 2.**(12-len(basis(np.vstack([a,b]))))
def gram(X,Y):return np.array([[overlap(a,b) for b in Y] for a in X])
M=[codes[i][0] for i in four]
for X,Y in [(M,M),(D,D),(M,D)]:
 print(gram(X,Y))
print('D',Counter(x.tobytes() for x in D).values(),Counter(span(D[0]).sum(1)))
print('all',len({state(codes[i][1]).tobytes() for i,(s,_,_) in enumerate(read('polar')['trial']) if s=='inside'}))
from scipy.sparse.csgraph import connected_components
def roots(d):
 w=span(d);q=w[w.sum(1)==4];_,l=connected_components(q.T@q)
 return [np.flatnonzero(l==j).tolist() for j in range(l.max()+1)],sorted([np.flatnonzero(x).tolist() for x in q])
for d in D[::2]:
 o,r=roots(d);print(o,read('tomo')['octads']==o,r[:6])
print('common roots',len([x for x in roots(D[0])[1] if x in roots(D[2])[1]]))
def extensions(b):
    u=span(comp(b,kernel(b)))
    return [basis(np.vstack([b,u[h]])) for h in subspaces(u.sum(1)%4==0,12-len(b))]
common=kernel(np.vstack([D[0],D[2]]))
print('common',len(common),roots(common))
for b in [common,codes[112][1],codes[114][1]]:
 print([(len(roots(d)[1]),list(map(len,roots(d)[0]))[:8]) for d in extensions(b)])
from sympy.combinatorics import PermutationGroup,Permutation
A=PermutationGroup([Permutation(p) for p in read('orbits')['stabilizer']])
ext=extensions(common)
def perm(p,X):
    idx={m.tobytes():i for i,m in enumerate(X)}
    return [idx[basis(m[:,p]).tobytes()] for m in X]
for p in A.generators:print('a',perm(p.array_form,ext),perm(p.array_form,M))
def hexproj(d):
    w=span(d)
    return np.unique(np.stack([2*(w[:,i]^w[:,j])+(w[:,i]^w[:,k]) for i,j,k,l in roots(common)[0]],1),axis=0)
for d in ext:
    q=hexproj(d)
    print(len(roots(d)[1]),len(q),Counter((q!=0).sum(1)))
from itertools import permutations
cycs=np.array([[0,1,2,3],[0,2,3,1],[0,3,1,2]])
def orbit(q):
    ids={tuple(x) for x in q}
    return [a for a in product([1,2],repeat=6) if all(tuple(v) in ids for v in cycs[list(a),q])]
print('aut',[(j,orbit(hexproj(d))) for j,d in enumerate(ext) if len(roots(d)[1])==6])
print('common',orbit(hexproj(common)))
print('inc',gram(ext,ext))
def rotation(pattern):
    pp=list(range(24))
    for h,(i,j,k,l) in zip(pattern,roots(common)[0]):
        pp[i],pp[j],pp[k]=[j,k,i] if h==1 else [k,i,j]
    return pp
rho=rotation(orbit(hexproj(common))[0])
print('triality',perm(rho,ext))
print('rot G',[(i,j) for i,m in enumerate(M) for j,(n,_) in enumerate(codes) if np.array_equal(basis(m[:,rho]),n)])
print('gram',gram(M,ext))
out=dict(tetrads=roots(common)[0],rotation=rho,action=perm(rho,ext),Gram=gram(M,M).tolist(),projected=gram(D,D).tolist(),cross=gram(M,D).tolist(),glue=gram(ext,ext).tolist(),tetrad_counts=[len(roots(x)[1]) for x in ext],common=common.tolist(),extensions=[x.tolist() for x in ext])
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
assert len(common)==10 and len(roots(common)[1])==6
assert all(roots(d)[0]==read('tomo')['octads'] for d in D)
assert all(len(d)==12 and not (d@d.T%2).any() for d in D)
assert sorted(out['tetrad_counts'])==[6,6,18,18,18,42]
assert all(not (x.sum(1)%4).any() for x in ext)
# Normalize the two length-six codes to explicit F4 generators. Labels 2,3 are w,w^2.
cy=orbit(hexproj(common))
assert len(cy)==2
out['hex']=[]
for d in ext:
    if len(roots(d)[1])!=6:continue
    q=hexproj(d)
    assert orbit(q)==cy
    assert Counter(map(int,(q!=0).sum(1)))=={0:1,4:45,6:18}
    for j,h in enumerate(cy[0]):
        if h==2:q[:,j]=np.array([0,1,3,2])[q[:,j]]
    g=np.array([next(x for x in q if np.array_equal(x[:3],y)) for y in np.eye(3,dtype=int)])
    rows=list(g)+list(cycs[1,g])
    w={tuple(np.bitwise_xor.reduce([np.zeros(6,dtype=int)]+[x for x,b in zip(rows,t) if b])) for t in product(range(2),repeat=6)}
    assert w==set(map(tuple,q))
    out['hex'].append(g.tolist())
assert sorted(i for i,j in enumerate(out['action']) if i!=j)==[i for i,n in enumerate(out['tetrad_counts']) if n==18]
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
R=Permutation(rho)
extended=PermutationGroup([*A.generators,R])
rev=[p for p in A.generate_schreier_sims() if p.order()==2 and p*R*p==~R]
print('group',extended.order(),len(rev))
print('image',PermutationGroup([Permutation(perm(p.array_form,ext)) for p in extended.generators]).order())
out.update(enlarged=int(extended.order()),reversing=len(rev))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
