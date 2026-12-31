"""Two individually invisible contacts and their joint virtual logical force."""
from parent import *
def run():
    K,Q,ops=model()
    pairs=list(combinations(range(6),2))
    c=ops[3*pairs.index((0,1))]
    w=ops[3*pairs.index((0,3))+1]
    P=K@K.T;D=np.eye(25)-P
    X=np.array([[0.,1],[1,0]])
    assert np.allclose(K.T@c@w@K,sqrt(3)/4*X)
    h=c+w
    second=-K.T@h@D@h@K
    assert np.allclose(second,-2*np.eye(2)-sqrt(3)/2*X)
    rows=[]
    for g in (.1,.03,.01,.003,.001):
        e,B=np.linalg.eigh(D+g*h)
        split=e[1]-e[0]
        for op in (c,w):
            assert np.diff(np.linalg.eigvalsh(D+g*op)[:2])[0]<1e-12
        rows.append(dict(g=g,gap=float(split),scaled=float(split/g**2),
                         leakage=float(np.sum((D@B[:,0])**2))))
    assert abs(rows[-1]['scaled']-sqrt(3))<1e-4
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))
