"""Two actual torus blocks. Retain a reference entangled with four logical histories."""
import numpy as np
from itertools import product
from global_channel import LABEL,torus,matrix,expand,exclusive
from old_memory import code

def test():
    n,E,stars = torus(2)
    B = matrix(n,E)
    words,w = expand(n,E,stars)
    cols = []
    for row in words:
        A = B.copy()
        for st,i in zip(stars,row):
            v = st[0][1]
            if i:
                A[:,v]=0.
                A[n+E.index(st[i]),v]=-1
            else:
                for e in st[1:]:
                    A[n+E.index(e),v]=0
        cols.append(A)
    # Cauchy-Binet computes the exact environmental overlaps without listing minors.
    gram = np.array([[np.linalg.det(X.T@Y) for X in cols] for Y in cols])/w.sum()
    assert np.allclose(np.diag(gram),w/w.sum())
    env = np.linalg.cholesky((gram+gram.T)/2)
    controls = list(product([1,-1],repeat=2))
    samples = [code(6)[[0,3,12,26]],code(7)[[0,57,7,80]]]
    def encode(C,i,s):
        return (C+s*np.eye(len(C)+1,dtype=int)[i,1:])%3
    def flag(y):
        l = len(y)+1
        a = tuple(y@np.array(LABEL[1:l])%3)
        plus = a in LABEL[:l]
        minus = tuple(-x%3 for x in a) in LABEL[:l]
        return int(plus)-int(minus)
    # A sparse coherent map in Fourier coordinates. The environment is a vector at each key.
    out = {}
    for signs in controls:
        for ref in range(4):
            for idx,word in enumerate(words):
                y = [encode(samples[j][ref],word[j],signs[j]) for j in range(2)]
                f = [flag(Y) for Y in y]
                jump = int(f[0]*f[1]<0)
                s = list(signs)
                if jump:
                    # Update target orientation and transport shift, not the logical frequency.
                    a = tuple(s[1]*y[1]@np.array(LABEL[1:7])%3)
                    i = LABEL.index(a)
                    y[1] = encode(y[1],i,-2*s[1])
                    s[1] *= -1
                for j in range(2):
                    i = LABEL.index(tuple(s[j]*y[j]@np.array(LABEL[1:len(y[j])+1])%3))
                    assert i==word[j] and np.array_equal(encode(y[j],i,-s[j]),samples[j][ref])
                key = (tuple(s),idx,jump,ref)
                assert key not in out
                out[key] = env[idx]/4
    # Trace out syndrome, sign, feedback bit and the entire minor environment.
    other = set(k[:3] for k in out)
    mat = np.stack([np.concatenate([out[(*k,r)] for k in sorted(other)]) for r in range(4)])
    rho = mat@mat.T
    fidelity = float(rho.sum()/4)
    assert abs(fidelity-1)<1e-12
    both = np.isin(words[:,0],exclusive(6)) & np.isin(words[:,1],exclusive(7))
    return dict(reference_fidelity=fidelity,flag_probability=float(w[both].sum()/w.sum()),
                gram_rank=int(np.linalg.matrix_rank(gram)),coherent_terms=len(out))
if __name__=='__main__':
    print(test())
