"""All binary overlattices of the real 24-section."""
from toe_20261218_golay_bridge import *
from sympy.matrices.normalforms import smith_normal_form
from toe_20261218_arithmetic import short,reduce
sm=smith_normal_form(sp.Matrix(Z.T),domain=sp.ZZ).diagonal()
assert list(map(abs,sm))==[1]*16+[2]*8+[0]*16
sat=basis(np.vstack([Z.T,(kernel(Z)@Z.T)//2]))
assert len(sat)==24 and not (sat@b.T%2).any()
# Saturated integral section, numerator units. Enumerate vectors of norm 4 and 8.
V=np.array(hermite_normal_form(sp.Matrix(np.vstack([Z.T,(kernel(Z)@Z.T)//2])).T).T,int)
V=reduce(V@V.T)@V
print('basis',V.shape,flush=True)
S=short(V@V.T,8)@V
print(Counter((S*S).sum(1)),flush=True)
reps=span(comp(b,sat))
lookup={tuple((x@sat.T)%2):i for i,x in enumerate(reps)}
assert len(lookup)==256
wt=Counter((z@z,lookup[tuple(z@sat.T%2)]) for z in S)
# Distribution of the shortest codeword in each coset of the length-40 code.
mins=[]
from collections import Counter
for x in reps:
    t=int((words^x).sum(1).min())
    mins.append(t)
spaces=list(subspaces(np.array(mins)%4==0,4))
def stats(s):
    return (min(mins[i] for i in s if i),sum(wt[4,i] for i in s),sum(wt[8,i] for i in s))
hist=Counter(stats(s) for s in spaces)
print(len(spaces),hist)
out=dict(smith=list(map(int,sm)),extensions={str(k):v for k,v in hist.items()})
spaces=[frozenset(t) for t in spaces]
from sympy.combinatorics import Permutation,PermutationGroup
gens=[]
for perm in read('lattice_sym')['signed']['generators']:
    E=np.hstack([Z,-Z])[:,perm[:120]]
    p=[int(np.argmax(abs(Z@v))) for v in E]
    act=[lookup[tuple(row)] for row in reps[:,p]@sat.T%2]
    gens.append(Permutation([spaces.index(frozenset(act[i] for i in g)) for g in spaces]))
group=PermutationGroup(gens)
print('action',group.order(),list(map(len,group.orbits())))
out.update(extension_orbits=sorted(map(len,group.orbits())))
shells=sorted([sorted(t) for t in group.orbits()],key=len)
for shell0 in shells:
    print(len(shell0),[Counter(len(spaces[shell0[0]]&spaces[i]) for i in shell1) for shell1 in shells])
for orbit in shells:
    T0=spaces[orbit[0]]
    W0=S[[lookup[tuple(z@sat.T%2)] in T0 for z in S]]
    print(len(orbit),Counter(tuple(map(int,np.bincount(abs(x@W0.T)//2))) for x in W0).most_common(5))
def relation(i,j,n):
    return np.array([[int(len(spaces[x]&spaces[y])==n) for y in shells[j]] for x in shells[i]])
A0=relation(0,0,1)
assert np.array_equal(A0@A0,8*np.eye(27)+2*A0+8)
def sixes(t,U):
    if len(t)==6:yield tuple(t)
    for i in U:yield from sixes(t+[i],[j for j in U if i<j and A0[i,j]])
six=list(sixes([],list(range(27))))
double={tuple(sorted(s+t)) for s,t in combinations(six,2) if not set(s)&set(t) and A0[np.ix_(s,t)].sum()==6}
print('double',len(double))
for k in [1,2]:
    U0=relation(0,k,1).T
    print(k,len(set(map(tuple,U0))),len(set(tuple(np.flatnonzero(t)) for t in U0)&double))
print('72',Counter(tuple(sorted((relation(0,2,1).T@relation(0,2,1))[0]))))
# Test whether the 72-action is identical to that on six-cliques.
def equiv(src,dest):
    sol=[]
    for j in range(len(dest[0])):
        d={0:j}
        todo=[0]
        ok=True
        for a in todo:
            for p,q in zip(src,dest):
                t,r=p[a],q[d[a]]
                if t in d:
                    if d[t]!=r:ok=False;break
                else:d[t]=r;todo.append(t)
            if not ok:break
        if ok and len(d)==len(src[0]):sol.append([d[i] for i in range(len(d))])
    return sol
actions=[[[orb.index(g(i)) for i in orb] for g in gens] for orb in shells]
sixact=[[six.index(tuple(sorted(p[t] for t in c))) for c in six] for p in actions[0]]
print('maps',len(equiv(actions[2],sixact)))
out.update(six_maps=equiv(actions[2],sixact),graph27=A0.tolist(),incidence36=relation(0,1,1).tolist(),gluing_reps=[reps[sorted(spaces[t[0]])].tolist() for t in shells])
mate=[next(i for i,t in enumerate(six) if not set(c)&set(t) and tuple(sorted(c+t)) in double) for c in six]
from sympy.combinatorics import Permutation
V=sp.Matrix(A0-4*np.eye(27,dtype=int)).nullspace()
basis6=sp.Matrix.hstack(*V)
assert len(V)==6
rows=list(basis6.T.rref()[1])
def sign(p):
    return int(basis6[[p[i] for i in rows],:].det()/basis6[rows,:].det())
twisted=[[mate[i] if sign(p)==-1 else i for i in q] for p,q in zip(actions[0],sixact)]
print('twist maps',len(equiv(actions[2],twisted)),[sign(p) for p in actions[0]])
assert all(set(tuple(np.flatnonzero(t)) for t in relation(0,k,1).T)==double for k in (1,2))
out.update(twisted_maps=equiv(actions[2],twisted),actions=actions)
pure=[[j+36*(sheet^(sign(p)==-1)) for sheet in range(2) for j in q] for p,q in zip(actions[0],actions[1])]
assert len(equiv(actions[2],pure))==2
assert not equiv(actions[2],sixact) and not equiv(actions[2],twisted)
out.update(det_cover=equiv(actions[2],pure))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
assert len(spaces)==270 and sorted(map(len,shells))==[27,36,72,135]
assert all(stats(t)==(8,0,480) for t in spaces)
