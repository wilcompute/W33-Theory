"""Compute a Hodge basis directly from five-cycle fundamental harmonic planes."""
from six import I,sets,p,it,np,json,C,ok,cycle,key
W=np.linalg.qr((np.eye(5)-.2)[:,:4])[0]
pairs=list(it.combinations(range(4),2))
star=np.array([[round(np.linalg.det(np.eye(4)[list(a+b)])) for b in pairs] for a in pairs])
def area(g):
    A=W.T@(g+g.T)@W
    v,U=np.linalg.eigh(A)
    assert np.allclose(v[2:],(np.sqrt(5)-1)/2)
    return np.array([np.linalg.det(U[list(pair),2:]) for pair in pairs])
planes=[]
for H in sets:
    g=I[list(H[0])]
    planes.append([area(g),area(g@g)])
    assert abs(abs(planes[-1][0]@star@planes[-1][1])-1)<1e-10
sol=[]
for t in it.product([0,1],repeat=6):
    B=np.array([b[i] for b,i in zip(planes,t)])
    if np.allclose(B@B.T,np.eye(6)):sol.append(t)
print(sol)
assert len(sol)==2
selected=set()
for t in sol:
    B=np.array([b[i] for b,i in zip(planes,t)])
    D=B@star@B.T*np.sqrt(5)
    d=np.sign(D[0]);d[0]=1
    D=d[:,None]*D*d
    assert any(np.allclose(D,c) for c in ok)
    # choosing inverse generator preserves plane, a square exchanges it
    signs=[]
    for P in map(lambda t:I[list(t)],it.permutations(range(5))):
        g=P@I[list(sets[0][0])]@P.T
        j=sets.index(cycle(g))
        same=abs(area(g)@B[j])>.99
        signs.append((2*int(same)-1)*round(np.linalg.det(P)))
    assert len(set(signs))==1
    selected.add(signs[0])
assert len(selected)==2
(p/'hodge.json').write_text(json.dumps(dict(selections=sol,basis=B.tolist(),Hodge=star.tolist(),clock=np.rint(D).astype(int).tolist()),indent=1)+'\n')
