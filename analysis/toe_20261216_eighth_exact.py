"""All harmonics on isolated length-eight cuts. Cross-check eight-label C++ DP."""
import tempfile,subprocess,ctypes,json,math
from fractions import Fraction as F
from itertools import combinations
import numpy as np
from toe_20261216_eighth import potentials,P,graph,original
def main(fn):
    E,M,adj,L=graph()
    pots,V=potentials(E,sorted(M))
    G=np.ascontiguousarray(L.T@L,dtype=np.int32)
    rows=[]
    for a in pots:
        if len(a)!=3 or any(i not in V or k!=1 for i,k in a):continue
        t=set(dict(a))
        S=[i for i,(u,v) in enumerate(E) if i not in M and ((u in t)!=(v in t))]
        if len(S)!=8:continue
        x=np.array([(i+1)*(1 if E[i][0] in t else -1) for i in S],np.int32)
        B=L[:,S]*np.sign(x)
        assert not np.any(B.sum(1))
        # Enumerate orderings using a prefix cache with exact rational weights.
        cache={():F(1)}
        for k in range(1,9):
            for J in combinations(range(8),k):
                z=B[:,J].sum(1)
                gap=int(z@z)
                assert (gap==0)==(k==8)
                cache[J]=sum(cache[J[:i]+J[i+1:]] for i in range(k))/(gap or 1)
        value=2*cache[tuple(range(8))]
        got=fn(8,x,G)
        assert abs(got-float(value))<1e-12*float(value)
        rows.append(dict(vertices=sorted(t),boundary=S,coefficient_times_zeta28=str(value)))
    assert len(rows)>0
    return dict(count=len(rows),rows=rows,scope='Multiply each stored rational by zeta(28) for the exact dimensionless coefficient of the isolated eight-link cut sector. Other sectors are excluded.')
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as t:
        lib=t+'/test.so'
        subprocess.run(['g++','-O3','-fPIC','-shared',str(P/'toe_20261216_eighth.cpp'),'-o',lib],check=True)
        fn=ctypes.CDLL(lib).evaluate
        arg=np.ctypeslib.ndpointer(dtype=np.int32,flags='C_CONTIGUOUS')
        fn.argtypes=[ctypes.c_int,arg,arg];fn.restype=ctypes.c_double
        d=main(fn);print(d['count'])
        (P/'toe_20261216_eighth_exact_results.json').write_text(json.dumps(d,indent=2)+'\n')
