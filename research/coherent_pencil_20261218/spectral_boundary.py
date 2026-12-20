"""Recover the two light-sector projectors without inserting charge labels into the filter."""
from transition_net import cloud
from charge_channels import *
from graded_248 import tensors
def run():
    y=cloud();w=np.r_[1,1,1,np.full(24,2,dtype=np.int64)]
    t=(y*w)@y.T
    z=y[~(t==7).any(1)]
    assert len(z)==128 and np.array_equal(z.sum(0),128*np.r_[1,1,1,np.zeros(24)])
    x=z-z.sum(0)//128
    gram=(x*w)@x.T
    F=x.T@x*w
    H=F@(F-32*np.eye(27,dtype=int))//2048
    S=F@(64*np.eye(27,dtype=int)-F)//1024
    assert np.array_equal(F,64*H+32*S) and np.array_equal(H@H,H) and np.array_equal(S@S,S)
    assert not (S@H).any() and H.trace()==4 and S.trace()==16
    assert np.array_equal(gram@gram@gram,96*gram@gram-2048*gram)
    G=next(actions());I=np.eye(27,dtype=int)
    assert np.array_equal(2*S,I-G[35]) and np.array_equal(4*H,(I-G[32])@(I+G[35]))
    sm,Q=model()
    assert not comm(H)(sm).any() and not comm(S)(sm).any()
    assert np.array_equal(Q@Q@H,9*H)
    J,N=product()
    A=np.einsum('mi,ijk->mjk',z,J)
    M=(A@(6*I-A)).sum(0)
    assert np.array_equal(M@H,640*H) and np.array_equal(M@S,704*S)
    assert np.array_equal(M,768*I-128*H-64*S-256*np.pad(np.ones((3,3),int),((0,24),(0,24))))
    d,_=tensors()
    # Outputs of brackets of spinors from distinct family copies.
    sources=d[11:,11:,:].reshape(256,27)
    assert np.linalg.matrix_rank(sources)==10
    P=I-H-S;P[2,2]=0
    assert np.linalg.matrix_rank(sources@P)==6
    V=spectral(Q[:11,:11],{0:1,2:3,-2:3,3:2,-3:2})
    channels=json.load(open('charge_channels.json'))['channels']
    keep=[c for c in channels if (V[c[0]]@H[:11,:11]).any()]
    assert len(keep)==4 and all(abs(a)==3 for a,b,c,r in keep)
    # Frustration-free selector, separated field species. Kernel of the graph incidence constraints.
    assert np.linalg.matrix_rank(x)==20
    # Signed cloud ablations
    ablate=[]
    for v in [y,z,y[(t==7).any(1)]]:
        u=v-v.mean(0);C=u.T@u*w/len(u)
        ev=sorted(C.diagonal()[7:11])
        ablate.append(dict(n=len(v),span=int(np.linalg.matrix_rank(u)),H=ev,
                S=C.diagonal()[11],SM_commutator=float(abs(comm(C)(sm)).max())))
    return dict(nonzero_spectrum={64:4,32:16},retained=keep,removed=[c for c in channels if c not in keep],
                regenerated_triplet_rank=6,controls=ablate)
if __name__=='__main__':print(json.dumps(run(),indent=2))
