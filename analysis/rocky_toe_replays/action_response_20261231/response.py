"""Coherent probe only. Keep the masses untouched."""
import numpy as np

def profile(p,b):
    t,u = p*(1+b)/2,p*(1-b)/2
    return np.sqrt([1,(t+u*u)/(1-t*u),(u+t*t)/(1-t*u)])

def spread(y):
    return np.prod(abs(y-np.roll(y,1)))/sum((y-y.mean())**2)

def contrast(k,b,coherent):
    parts = []
    orders = []
    for f in (.6,.525):
        p = (f/9)**k
        y = profile(p,b)
        n = 4*round(1/(4*np.sqrt(p)))+1 if coherent else 1
        z = np.sin(n*np.arcsin(y))
        z[0] = 1.
        parts.append(spread(z))
        orders.append(n)
    return float(np.prod(parts)/np.sqrt(3)),orders

def test():
    out = {}
    for k in range(1,8):
        raw,_ = contrast(k,.9,False)
        amp,orders = contrast(k,.9,True)
        def threshold(b):
            return np.arctanh(b)/np.arctanh(contrast(k,b,True)[0])
        grid = np.linspace(.01,.99999,2000)
        vals = np.array([threshold(x) for x in grid])
        i = int(vals.argmin())
        n = int(np.ceil(vals[i]))+1
        lo,hi = grid[i],1.-1.e-12
        assert threshold(lo)<n<threshold(hi)
        for _ in range(60):
            mid = (lo+hi)/2
            if threshold(mid)<n:
                lo = mid
            else:
                hi = mid
        def update(b):
            return np.tanh(n*np.arctanh(contrast(k,b,True)[0]))
        assert abs(update(mid)-mid)<1.e-10
        slope = (update(mid+1.e-7)-update(mid-1.e-7))/2.e-7
        out[k] = [orders,raw,amp,n,float(mid),float(slope)]
    return out

if __name__=='__main__':
    print(test())
