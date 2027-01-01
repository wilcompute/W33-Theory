"""Unit round four-sphere. Count real one-form components once."""
import numpy as np


def sphere(t,cut):
    n = np.arange(1,int(np.sqrt(cut/t))+1,dtype=float)
    B = np.r_[n*(n+3),(n+1)*(n+2)]
    d = np.r_[(n+1)*(n+2)*(2*n+3)/6,n*(n+3)*(2*n+3)/2]
    def F(shift):
        return np.sum(d*np.log(-np.expm1(-t*(B+shift))))
    # Stable differences at the tail.
    def logdet(shift):
        return np.sum(d*np.log1p(-np.exp(-t*(B+shift))))
    a,b,e = map(logdet,(-3,0,3))
    assert np.isclose(a,F(-3))
    u = np.exp(-t*(B-3))*np.expm1(-3*t)/(-np.expm1(-t*B))
    kl = np.sum(d*(u-np.log1p(u)))/2
    return [float(v) for v in [t*(a-b)/2, -(a+b)/4,
                               -(a-2*b+e)/4,kl]]


def test():
    times = [.02,.005,.001,.0002,.00004]
    rows = [sphere(t,60) for t in times]
    assert np.allclose(rows,[sphere(t,90) for t in times],rtol=1e-7)
    assert abs(rows[-1][0]+np.pi**2/6)<.001
    assert all(0<r[2]<r[1] and r[3]>0 for r in rows)
    slopes = (np.array(rows[-1])-rows[-2])/np.log(5)
    assert np.allclose(slopes[2:],1.5,atol=.005)
    return dict(zip(map(str,times),rows))

if __name__=='__main__':
    print(test())
