"""Resolve the unique free S4 orbit among the reduced smooth rulings."""
from tomo_transport import close
from itertools import permutations
import numpy as np,json

def run():
    with open('ruling_kernel.json') as f:rows=json.load(f)['rows']
    hits=[i for i,r in enumerate(rows) if r[-2:]==[3,3]]
    assert hits==[1] and rows[1][3]==24
    with open('anchor_triplet.json') as f:X=np.array(json.load(f)['contrast'])
    with open('octa_action.json') as f:W=close([tuple(i-1 for i in g) for g in json.load(f)['generators']])
    with open('ray_coordinates.json') as f:R=json.load(f)['coordinates']
    def matrix(p):
        a=[R.index(sorted(sorted(p[i] for i in b) for b in o)) for o in R]
        return X.T@X[a]//8
    M=np.unique([matrix(p) for p in W],axis=0)
    assert len(M)==24
    D=np.rint(np.linalg.det(M)).astype(int)
    F=M.reshape(24,9)
    Y=F*D[:,None]
    assert np.array_equal(F.T@F,8*np.eye(9)) and not (F.T@Y).any()
    # Class sum of all determinant-negative involutions, on functions.
    idx={tuple(m.ravel()):i for i,m in enumerate(M)}
    C=np.zeros((24,24),int)
    for s,d in zip(M,D):
        if d<0 and np.array_equal(s@s,np.eye(3)):
            for i,m in enumerate(M):C[i,idx[tuple((s@m).ravel())]]+=1
    assert np.array_equal(C@F,2*F) and np.array_equal(C@Y,-2*Y)
    w,c=np.unique(np.rint(np.linalg.eigvalsh(C)).astype(int),return_counts=True)
    assert list(w)==[-6,-2,0,2,6] and list(c)==[1,9,4,9,1]
    # On a product with an equivariant free internal label, the ordinary
    # index in the two triplet sectors cancels before imposing any selector.
    return dict(case_index=hits[0],eigenvalues=w.tolist(),dimensions=c.tolist(),F=F.tolist(),orientation=D.tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))