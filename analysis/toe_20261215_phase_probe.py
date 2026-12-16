"""Exact transfer polynomial for an arbitrary complex link and a two-path readout.
Agreement of signs and singular spectra does not imply equality of the frame data.
"""
from pathlib import Path
from collections import Counter
import json
import sympy as sp
import numpy as np
from toe_20261215_spectral_w33 import read,graph
P=Path(__file__).parent
s=sp.symbols('s')
def main():
    E,_,_,_=graph()
    rows=read('signed_diagnostic')['rows']
    pol=[]
    tests=[]
    for r in rows:
        p=[]
        for k in ['positive','removed','signed']:
            d=r[k]
            p.append(sp.Poly.from_list(d['polynomial_nonzero_squared'],s).as_expr()*s**(d['zero_modes']//2))
        plus,zero,minus=p
        A=zero;B=sp.expand((plus-minus)/2);C=sp.expand((plus+minus)/2-zero)
        pol.append([A,B,C])
        m=r['deleted'];u,v=E[r['edge']]
        removed={x for i in m for x in E[i]}
        points=[i for i in range(40) if i not in removed]
        lines=[i for i in range(40,80) if i not in removed]
        H=np.array([[int((a,b) in E) for b in lines] for a in points],int)
        M=np.zeros((74,74),int)
        M[:37,37:]=H;M[37:,:37]=H.T
        i,j=points.index(u),37+lines.index(v)
        a,b=[(points+lines).index(w) for w in r['fourth_power']['pair']]
        # Verify the phase polynomial at a genuinely non-real sample.
        # Realification has the squared characteristic polynomial.
        D=H.copy();D[i,j-37]=2
        F=np.zeros_like(D);F[i,j-37]=3
        T=np.block([[D,-F],[F,D]])
        exact=sp.Matrix(T@T.T).charpoly(s).as_expr()
        assert sp.expand(exact-(A+2*B+13*C)**2)==0
        values=[]
        for z in [1,-1,0,1j,2+3j]:
            N=M.astype(complex);N[i,j]=z;N[j,i]=z.conjugate()
            values.append(np.linalg.matrix_power(N,4)[a,b])
        assert [q.real for q in values]==[4,2,3,3,5]
        orient=int(values[3].imag)
        assert abs(orient)==1 and values[4].imag==3*orient
        # Walk counts distinguish some unlabelled graphs even when the
        # entire one-link spectrum agrees. Reduce mod a small prime.
        W=np.eye(74,dtype=int)
        signatures=[]
        for k in range(1,21):
            W=W@M%10009
            if k%2==0:signatures.append(W.diagonal().copy())
        hist=Counter(tuple(map(int,x)) for x in np.array(signatures).T)
        tests.append(dict(deleted=m,link=r['edge'],ports=r['fourth_power']['pair'],
            amplitude='3+z' if orient==1 else '3+conjugate(z)',
            walk_histogram=[[list(k),n] for k,n in sorted(hist.items())]))
    assert all(v==pol[0] for v in pol)
    common=s**11*(s-6)**16*(s**2-6*s+6)
    small=[sp.cancel(x/common) for x in pol[0]]
    assert all(x.is_polynomial(s) for x in small)
    assert [int(x.subs(s,0)) for x in small]==[648,-1296,648]
    labels=[t['walk_histogram'] for t in tests]
    short=[]
    for t in tests:
        counts=Counter()
        for w,n in t['walk_histogram']:counts[tuple(w[:2])]+=n
        short.append(tuple(sorted(counts.items())))
        t['degree_and_four_step_returns']=[[list(q),n] for q,n in sorted(counts.items())]
    assert len(set(short))==4 and all(r['negative_octagons']==18 for r in rows)
    return dict(variable='s is squared singular value',determinant='common*(A+B*Re(z)+C*abs(z)^2)',
         common=str(common),A=str(small[0]),B=str(small[1]),C=str(small[2]),
         moment_8_difference_at_unit_gain='288*(1-Re(z))',tests=tests,
         distinct_walk_histograms=len(set(map(str,labels))),
         scope='One test edge has complex hopping z. All other regular links have hopping 1. Walk signatures are vertex-diagonal even moments through 20 mod 10009, without the six deleted endpoints.')
if __name__=='__main__':
    data=main()
    print({k:v for k,v in data.items() if k!='tests'})
    (P/'toe_20261215_phase_probe_results.json').write_text(json.dumps(data,indent=2)+'\n')
