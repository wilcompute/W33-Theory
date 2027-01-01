from itertools import product
import numpy as np
from global_channel import LABEL,matrix,torus,expand


def code(l):
    x = np.array(list(product(range(3),repeat=l-1)))
    return x[(x@np.array(LABEL[1:l])%3==0).all(axis=1)]


def leak():
    n,edges,stars = torus(2)
    first,second = stars
    old = [e for e in edges if e not in second]
    B = matrix(n-1,old)
    points = np.array(list(product(range(3),repeat=len(first)-1)))
    blocks = []
    nodes = [e[0] for e in second]
    for x in points:
        C = B.astype(complex)
        for e,a in zip(first[1:],x):
            C[n-1+old.index(e),e[1]] *= np.exp(2j*np.pi*a/3)
        A = C.conj().T@C
        A[nodes,nodes] += 1
        K = np.eye(7)*8/7-np.linalg.inv(A)[np.ix_(nodes,nodes)]
        blocks.append(K/K.trace())
    # Complement on old-code off-diagonal matrix units |word><0|.
    phases = np.exp(2j*np.pi*(code(6)@points.T)/3)
    cross = np.einsum('cx,xij->cij',phases,np.array(blocks))/len(points)
    norms = np.linalg.norm(cross[1:],axis=(1,2))
    assert norms.max()>1e-7
    return dict(maximum=float(norms.max()),word=code(6)[norms.argmax()+1].tolist())


def decoder():
    # Verify reversible syndrome separation on all 2187 messages x 42 histories.
    c1,c2 = code(6),code(7)
    words,_ = expand(*torus(2))
    labels = np.array(LABEL)
    stats = {}
    for sign in (1,-1):
        size = 1
        for C,l in [(c1,6),(c2,7)]:
            shift = np.vstack([np.zeros(l-1,int),np.eye(l-1,dtype=int)])
            y = (C[:,None,:]+sign*shift[None,:,:])%3
            s = sign*y@labels[1:l]%3
            assert np.all(s==labels[:l])
            restored = (y-sign*shift[None,:,:])%3
            assert np.all(restored==C[:,None,:])
            size *= len(y)*l
        assert size==len(words)*len(c1)*len(c2)
        stats[sign] = size
    return stats

if __name__=='__main__':
    print(leak(),decoder())
