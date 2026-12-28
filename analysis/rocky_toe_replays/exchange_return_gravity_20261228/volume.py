"""The six-dimensional trace lock fails to enforce fixed volume."""
import numpy as np
import json

a=np.sqrt(3)*np.array([[1.,0.],[-.5,np.sqrt(.75)],[-.5,-np.sqrt(.75)]])
K=np.array([np.roll(np.r_[x,-y,0.,0.],j) for j in (0,2,4) for x in a for y in a])
def test(H):
    assert np.isclose(H.trace(),0)
    p=(1+2/3*(K@H*K).sum(1))/27
    assert min(p)>0 and np.isclose(sum(p),1) and np.allclose(p@K,0)
    G=(K.T*p)@K
    assert np.allclose(G,np.eye(6)+H)
    return dict(trace=float(np.trace(G)),det=float(np.linalg.det(G)),
                projected_det=float(np.linalg.det(G[:4,:4])),min_p=float(min(p)))

print(json.dumps([test(np.diag(v)) for v in [[.2,-.2,0,0,0,0],[.1]*4+[-.2]*2]],indent=2))
