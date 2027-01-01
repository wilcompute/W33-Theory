"""Asynchronous single-site refresh using the depth-seven response."""
import numpy as np
from response import contrast


def chain(N,gain):
    b = np.linspace(-1.,1.,N+1)
    F = np.array([np.sign(x)*np.tanh(gain*np.arctanh(contrast(7,abs(x),True)[0])) for x in b])
    up = (1-b)*(1+F)/4
    down = (1+b)*(1-F)/4
    logw = np.r_[0.,np.cumsum(np.log(up[:-1])-np.log(down[1:]))]
    assert np.allclose(logw,logw[::-1],atol=1e-9)
    h = N//2
    m = int(np.argmin(abs(b-.484)))
    # MFPT in exchanges to first zero magnetization from b near 0.484.
    tails = np.logaddexp.accumulate(logw[::-1])[::-1]
    idx = np.arange(h+1,m+1)
    logtime = np.logaddexp.reduce(tails[idx]-logw[idx]-np.log(down[idx]))
    assert m>h
    return [float(b[np.argmax(logw[h:])+h]),float((logw[m]-logw[h])/np.log(10)),float(logtime/np.log(10))]

def coexistence(N):
    b = np.linspace(0.,1.,N+1)
    a = np.arctanh([contrast(7,x,True)[0] for x in b])
    area = np.cumsum((a[1:]+a[:-1])/(2*N))
    x = b[1:-1]
    cost = ((1+x)*np.log1p(x)+(1-x)*np.log1p(-x))/2
    ratio = cost/area[:-1]
    i = np.argmin(ratio)
    return [float(ratio[i]),float(x[i])]


def test():
    rows = {g:{n:chain(n,g) for n in [32,128,512,2048,8192]} for g in [14,15,16]}
    assert rows[14][8192][0]==0 and rows[16][8192][0]>.5
    rows["limit"] = [coexistence(n) for n in (2048,8192)]
    return rows

if __name__=='__main__':
    print(test())
