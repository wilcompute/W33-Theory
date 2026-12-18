"""Choose a maximum residual symmetry completion and compute its CSS quotient."""
from toe_20261218_golay_bridge import *
from sympy.combinatorics import Permutation,PermutationGroup
P=PermutationGroup([Permutation(p) for p in read('orbits')['stabilizer']])
group=[p.array_form for p in P.generate_schreier_sims()]
for m,h in codes:
    if sum(np.array_equal(h,q) for mm,q in codes)!=2:continue
    stabilizer=[p for p in group if np.array_equal(basis(m[:,p]),m)]
    if len(stabilizer)==48:break
assert len(stabilizer)==48
aut=[p for p in group if np.array_equal(basis(h[:,p]),h)]
block=comp(h,kernel(h))
def form(a,b):return int(a@b%2)
def pair(U):
    x=next(v for v in U if v.any() and v.sum()%4==0)
    y=next(v for v in U if form(x,v) and v.sum()%4==0)
    return [x,y],U[(U@x%2==0)&(U@y%2==0)]
first,left=pair(span(block))
second,_=pair(left)
L=np.array(first+second)
J=L@L.T%2
assert np.array_equal(J,np.kron(np.eye(2,dtype=int),[[0,1],[1,0]]))
def rep(p):
    return (L[:,p]@L.T@J)%2
count=lambda G:len({rep(p).tobytes() for p in G})
reps=span(L)
words=span(h)
W=((reps[:,None,:]+words)%2).sum(2)
cost=W.min(1)
assert min(cost[1:])==4
assert all((v.sum()//2)%2==int((i&3)==3)^int((i&12)==12) for i,v in enumerate(reps))
extensions=[]
for n,b0 in codes:
    if np.array_equal(b0,h):extensions.append(basis(n@L.T@J%2).tolist())
print(len(aut),count(aut),count(stabilizer),extensions,cost)
# Construct a Leech basis for this additional completion.
T=hermite_normal_form(sp.Matrix(np.vstack([4*(I[:-1]-I[-1]),8*I[-1],2*m,np.ones(24,int)-4*I[-1]]).T)).T
assert (T*T.T/8).det()==1
out=dict(css=h.tolist(),logical_X=L.tolist(),logical_Z=(J@L).tolist(),coset_minimum=cost.tolist(),golay=m.tolist(),leech_numerator=np.array(T,int).tolist(),logical_planes=extensions,stabilizer=len(stabilizer),code_stabilizer=len(aut),actions=count(aut),actions_selected=count(stabilizer))
# Necessary parity checks for any physical tensor product of powers of T.
# The phase polynomial must be invariant under translations by h for every logical word.
R=kernel(h)
checks=np.array([x*y*z for x in h for y in R for z in R])
print('odd allowed',len(kernel(checks)))
assert len(kernel(checks))==0
out.update(triple_rank=len(basis(checks)))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
for i,q in enumerate(reps):
    powers=(words^q).sum(1)%4
    assert (powers==2*(((i&3)==3)^((i&12)==12))).all()
