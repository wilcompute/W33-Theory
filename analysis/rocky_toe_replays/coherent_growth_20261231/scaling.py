"""Local conditional bound, growing-torus degree recurrence and correlation test."""
from global_channel import Mesh,torus,expand,exclusive
from collections import Counter
import numpy as np

def test():
    mesh = Mesh()
    t = min(t for t in mesh.cells if mesh.marked(t))
    seed = mesh.vertices
    for i in range(160):
        x = mesh.vertices
        if i>=4:
            assert t==tuple(range(x-4,x))
        def opposite(t):
            return [next(iter(set(u)-set(t))) for u in mesh.neighbors(t).values()]
        a,b,c,d = opposite(t)
        new = mesh.block(t,min(t),2+i%2)
        assert opposite(new)==[d,a,b,c if i%2 else min(t)]
        t = new
    degree = Counter(i for e in mesh.deg for i in e if i>=seed)
    assert max(degree.values())<=12
    n,E,S = torus(4)
    words,w = expand(n,E,S)
    minima = []
    for j,st in enumerate(S):
        groups = np.delete(words,j,axis=1)
        _,idx = np.unique(groups,axis=0,return_inverse=True)
        idx = idx.ravel()
        yes = np.isin(words[:,j],exclusive(len(st)))
        a = np.bincount(idx,weights=w*yes)/np.bincount(idx,weights=w)
        D = sum(st[0][1] in e for e in E)
        assert a.min()>=len(exclusive(len(st)))/(2*(1+D))-1e-12
        minima.append(float(a.min()))
    return dict(max_born_degree=max(degree.values()),conditional=minima,
                uniform_flag=1/13,unscaled_gap=1/676)

if __name__=='__main__':
    print(test())
