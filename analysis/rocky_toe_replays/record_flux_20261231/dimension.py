"""One capacity threshold across arbitrary integer alphabets."""
from itertools import product


def width(q,l):
    r = 0
    while q**r<l:
        r += 1
    return r


def test():
    hits = []
    for d in range(3,65):
        for q in range(2,65):
            counts = [d+k-width(q,d+k+1) for k in range(d+1)]
            if counts==list(range(1,d+2)):
                hits.append([d,q])
    assert hits==[[3,3]]
    # Explicit kernel labels with a unit minor, including composite q.
    scans = 0
    for q in range(2,12):
        for l in range(4,22):
            r = width(q,l)
            zero = (0,)*r
            axes = [tuple(int(i==j) for i in range(r)) for j in range(r)]
            first = [zero]+axes
            labels = first+[p for p in product(range(q),repeat=r) if p not in first][:l-r-1]
            assert len(set(labels))==l
            # Each normalized error has a distinct syndrome.
            for j in range(r+1,l):
                v = [0]*l
                v[j] = 1
                v[1:r+1] = [-a for a in labels[j]]
                v[0] = -sum(v)
                assert sum(v)%q==0
                assert all(sum(a*p[k] for a,p in zip(v,labels))%q==0 for k in range(r))
            assert all(l*q**(j-1)<=j*q**(l-1) for j in range(1,l+1))
            assert l*q**(l-1-r)<=q**(l-1)<l*q**(l-r)
            scans += 1
    # Sensitivity to allowing only the two block sizes used by residual scheduling
    relaxed = [[d,q] for d in range(3,30) for q in range(2,30)
               if all(width(q,d+k+1)==d-1 for k in (d-1,d))]
    return dict(all_blocks=hits,comparisons=scans,only_long_blocks=relaxed)
if __name__=='__main__':
    print(test())
