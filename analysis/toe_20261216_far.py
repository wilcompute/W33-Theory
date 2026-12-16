"""Native distant cross coefficients. All Fourier harmonics, exact interval arithmetic."""
from toe_20261216_eighth import graph,P
import numpy as np, json, tempfile,subprocess,ctypes,gzip
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
E,M,A,L=graph()
V=[v for v in range(80) if len(A[v])==4]
N=[set(i for i,j in a) for a in A]
assert all(N[i]<=set(V) for i in range(80) if i not in V)
bits=np.arange(16)[:,None]>>np.arange(4)&1
arms={v:bits@L[:,[j for i,j in A[v]]].T*(1 if v<40 else -1) for v in V}
def jobs():
    for i,j in combinations(V,2):
        if i in N[j] or N[i]&N[j]:continue
        X,Y=arms[i],arms[j]
        a=(X*X).sum(1);b=(Y*Y).sum(1);c=X@Y.T
        g=min((a[:,None]-abs(c))[1:15].min(),(b[None,:]-abs(c))[:,1:15].min())
        yield i,j,int(g),np.ascontiguousarray([np.repeat(a,16),np.tile(b,16),2*c.ravel()],np.int64)
def main(fn,K=10):
    import math
    D=math.lcm(*range(1,K+1))**14
    weights=[D//(h*k)**7 for h in range(1,K+1) for k in range(1,K+1)]
    den=D*4**7*10**17
    unit=10**38
    prior=json.loads(gzip.decompress((P/'toe_20261216_eighth_results.json.gz').read_bytes()))['rows']
    r=next(r for r in prior if r['marks']==sorted(M))
    old={(V[a],V[b]):x for a,b,x in r['sparse_upper']['8']}
    assert V==r['vertices']
    rows=[];err=0
    for i,j,g,t in jobs():
        assert g>=38
        U=t[2].reshape(16,16)[[1,2,4,8]][:,[1,2,4,8]]
        assert not U.sum(0).any() and not U.sum(1).any()
        if np.count_nonzero(U) in (0,4):
            rows.append([i,j,0,0])
            err=max(err,abs(old.get((i,j),0)))
            continue
        z=np.empty((K*K,4),np.int64)
        fn(t,K,z)
        sums=[2*sum(w*(p[a]-p[b]) for w,p in zip(weights,z.tolist())) for a,b in [(0,3),(1,2)]]
        tail=F(8*40320*13,12*12*K**12*g**7)
        lo=F(sums[0],den)-tail;hi=F(sums[1],den)+tail
        q=2*int(z[0,0]-z[0,2])/(4**7*10**17)
        err=max(err,abs(q-old.get((i,j),0)))
        rows.append([i,j,math.floor(lo*unit),math.ceil(hi*unit)])
    assert err<1e-20
    hist=Counter('positive' if a>0 else 'negative' if b<0 else 'zero' if a==b==0 else 'open' for i,j,a,b in rows)
    assert hist==dict(positive=2119,zero=34)
    print(hist,err,sorted(rows,key=lambda r:r[2])[:2],max(r[3] for r in rows))
    return dict(K=K,denominator=unit,counts=hist,max_cutoff_one_difference=err,intervals=rows)
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        lib=d+'/far.so'
        subprocess.run(['g++','-O3','-shared','-fPIC',str(P/'toe_20261216_far.cpp'),'-o',lib],check=True)
        fn=ctypes.CDLL(lib).far_sum
        p=np.ctypeslib.ndpointer(dtype=np.int64,flags='C_CONTIGUOUS')
        fn.argtypes=[p,ctypes.c_int,p];fn.restype=None
        (P/'toe_20261216_far_results.json').write_text(json.dumps(main(fn),separators=(',',':'))+'\n')
