"""Resolve nonzero characters with one Wilson difference in each charged slot."""
import json,numpy as np
from pathlib import Path
here=Path(__file__).resolve().parent
data=json.loads((here/'phase.json').read_text())
def w(x):
    return 2-2*np.cos(2*np.pi*x/5)
def test(x,c):
    a,b=c*w(x),c*w(2*x)
    e,f,g=np.eye(3)
    first=np.outer(e,e)
    second=np.outer(f,f)
    MT=np.c_[first+a*np.eye(3),second]
    MH=np.c_[first,second+a*np.outer(np.ones(3),f)]
    l=np.array([0,-a,1+a])
    Y=np.diag(l)+b*l.sum()*np.eye(3)
    assert np.allclose(l@MH,0)
    assert np.allclose(np.linalg.det(Y),b*(b-a)*(1+a+b))
    assert [np.linalg.matrix_rank(z) for z in (MT,MH,Y)]==[3,2,3]
    assert np.isclose(a+b,5*c)
    # Antifives A,B. Q A_T B_H terms have only the diagonal cubic.
    # Q B_T A_H sees b. A_T = -ff^t B_T/a from the triplet kernel.
    K=np.vstack((-np.outer(f,f)/a,np.eye(3)))
    assert np.allclose(MT@K,0)
    Z=K@np.diag([1.,1/np.sqrt(1+a**-2),1.])
    assert np.allclose(Z.T@Z,np.eye(3))
    # Select one light down direction. Other choices expose lepton mixing.
    H1=g
    H2=np.zeros(3)
    assert np.allclose(MH@np.r_[H1,H2],0)
    Yd=(np.diag(H1)+b*H1.sum()*np.eye(3))@Z[3:]-np.diag(H2)@Z[:3]
    assert np.linalg.matrix_rank(Yd)==3
    A=Y@Y.T
    B=Yd@Yd.T
    assert np.allclose(A@B,B@A)
    # rank of the map from four light doublets to flattened down matrices
    maps=[]
    for u,v in [(f,0*g),(g,0*g),(0*g,e),(0*g,g)]:
        assert np.allclose(MH@np.r_[u,v],0)
        maps.append(((np.diag(u)+b*u.sum()*np.eye(3))@Z[3:]-np.diag(v)@Z[:3]).ravel())
    assert np.linalg.matrix_rank(maps)==2
    return dict(down=np.linalg.svd(Yd,compute_uv=False).tolist(),x=x,c=c,raw_singular_values=np.linalg.svd(Y/np.linalg.norm(l),compute_uv=False).tolist(),
                minimum_triplet=float(np.linalg.svd(MT,compute_uv=False)[-1]))
out=[test(x,c) for x in range(1,5) for c in (.01,.5,1,2)]
assert len([r for r in data['rows'] if r[0]==16 and r[1]!=r[2]])==80
# In a real orthonormal orbit control the up sector stays diagonal. A single
# charged singlet insertion with both charged legs in its own family gives
# TM where the Q=0 leg can be in any family. Compare generator averaging.
assert np.isclose(sum(w(x) for x in range(1,5))/4,2.5)
print([z for z in out if z['c']==1])
(here/'winding.json').write_text(json.dumps(out,indent=2)+'\n')
