"""Exhaust every tetrad-local permutation lifting diagonal discriminant triality."""
from toe_20261218_golay_bridge import *
from itertools import permutations,product
d=read('states')
T=d['tetrads'];r=d['rotation']
choices=[]
for t in T:
    i,j,k,l=t
    choices.append([(r[i],r[j],r[k],r[l]),(r[j],r[i],r[l],r[k]),(r[k],r[l],r[i],r[j]),(r[l],r[k],r[j],r[i])])
P=np.empty((4096,24),int);P[:,np.ravel(T)]=np.array(list(product(*choices))).reshape(4096,24)
assert np.all(P[np.arange(4096)[:,None],P[np.arange(4096)[:,None],P]]==np.arange(24))
def preserves(m,check):
    return ((m[:,P].transpose(1,0,2)@check.T%2)==0).all((1,2))
hits={}
for i in read('polar')['selected']:
    m=codes[i][0];good=preserves(m,hull)
    print(i,good.sum())
    matched=[]
    if good.any():
        for j,(n,b) in enumerate(codes):
            sel=np.flatnonzero(good&preserves(m,n))
            if len(sel):matched.append([j,len(sel),P[sel[0]].tolist()])
    hits[i]=dict(compatible=int(good.sum()),targets=matched)
    print([(j,n) for j,n,_ in matched])
Path(__file__).with_suffix('.json').write_text(json.dumps(hits,indent=1)+'\n')
from sympy.combinatorics import PermutationGroup,Permutation
A=PermutationGroup([Permutation(p) for p in read('orbits')['stabilizer']])
test=[]
for p in A.generate_schreier_sims():
    if p.order()!=2:continue
    x=np.array(p.array_form)
    sel=np.flatnonzero((x[P[:,x]]==np.argsort(P,axis=1)).all(1))
    if len(sel):test.append(dict(reflection=x.tolist(),count=len(sel),lift=P[sel[0]].tolist()))
print('S3',len(test),Counter(x['count'] for x in test))
hits['reflection']=test
Path(__file__).with_suffix('.json').write_text(json.dumps(hits,indent=1)+'\n')
