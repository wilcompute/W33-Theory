"""Intrinsic code distance geometry against inherited automorphisms."""
from toe_20261218_golay_bridge import *
from sympy.combinatorics import PermutationGroup,Permutation
from scipy.sparse.csgraph import connected_components
from collections import defaultdict
def packed(m):
    return span(m)@(1<<np.arange(24))
idx=defaultdict(list)
for i,(m,b) in enumerate(codes):
    for v in packed(m):idx[v].append(i)
D=np.zeros((128,128),int)
for t in idx.values():D[np.ix_(t,t)]+=1
assert np.all(D==2**np.rint(np.log2(D)).astype(int))
D=np.rint(np.log2(D)).astype(int)
components={}
for j in range(6,12):
    n,c=connected_components(D==j)
    components[j]=dict(Counter(Counter(c).values()))
def orbits(name,k):
    P=PermutationGroup([Permutation(p) for p in read(name)[k]])
    order3=Counter();stabs=np.zeros(128,int)
    lookup={m.tobytes():i for i,(m,b) in enumerate(codes)}
    acts=[]
    for p in P.generators:acts.append(Permutation([lookup[basis(m[:,p.array_form]).tobytes()] for m,b in codes]))
    F=PermutationGroup(acts)
    # test every order-three element including those outside the cut symmetry
    for p in P.generate_schreier_sims():
        if p.order()!=3:continue
        profile=str(sorted(p.cycle_structure.items()))
        order3[profile]+=1
        q=np.array([m for m,b in codes])
        stabs+=np.all((q[:,:,p.array_form]@q.transpose(0,2,1)%2)==0,axis=(1,2))
    print(P.order(),order3,Counter(stabs))
    return sorted([sorted(t) for t in F.orbits()]),dict(order3)
small,cc=orbits('orbits','stabilizer')
large,cc2=orbits('envelope','generators')
split=next(t for t in small if 1 in t)
assert len(split)==24
print('split',[(len(t),len(set(t)&set(split))) for t in large])
print('split graph',Counter(D[np.ix_(split,split)].ravel()))
print('full',components)
# Adjacency polynomials on the full 128 and energy as sum of pairwise overlaps
Q=D[np.ix_(split,split)]
for j in range(6,12):
 print(j,Counter((Q==j).sum(1)))
out=dict(small=small,large=large,split=split,classes=components,third=cc,enlarged_third=cc2,intersection=[''.join(format(v,'x') for v in r) for r in D])
def identify():
    gen=read('orbits')['stabilizer']
    u={codes[i][0].tobytes():j for j,i in enumerate(split)}
    act=[[u[basis(codes[i][0][:,p]).tobytes()] for i in split] for p in gen]
    def trial(j):
        d={0:j};q=[0]
        for i in q:
            for p,t in zip(gen,act):
                a=p.index(i);b=t[d[i]]
                if a in d and d[a]!=b:return
                if a not in d:d[a]=b;q.append(a)
        return [d[i] for i in range(24)]
    maps=[trial(j) for j in range(24) if trial(j)]
    return maps,int(PermutationGroup([Permutation(p) for p in act]).order())
out['coordinate_maps'],out['split_image']=identify()
print(out['coordinate_maps'],out['split_image'])
assert all(any(len(s)!=24 and s[0] in t for s in small) for t in large)
for i,(m,b) in enumerate(codes):
    d=int(((span(comp(b,kernel(b)))[1:,None]^span(b)).sum(2)).min())
    assert ((D[i]==11).any())==(d==2)
assert out['split_image']==96
Path(__file__).with_suffix('.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
