from census import *
def test():
    I=np.eye(3)
    ratios=[];deg=0
    for d,h in product(axes()[12:],vac):
        y=d.T@Y(h)
        S=y@y.T
        for n in axes()[12:]:
            M=y@n@np.linalg.solve(n.T@n,n.T@y.T)
            assert np.allclose(S,M,atol=1e-9)
        s=np.linalg.svd(S,compute_uv=False)[::-1]**2
        ratios.append((s[1]-s[0])/(s[2]-s[0]))
        deg+=int(min(np.diff(s))<1e-9)
    return dict(normal_splittings=np.unique(np.round(ratios,10)).tolist(),degenerate=deg,cases=len(ratios))
