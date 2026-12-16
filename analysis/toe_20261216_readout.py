"""Recover a signed launch from the exceptional second-neighbor pairs and test its switch."""
import json,numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize_scalar
from toe_20261216_exchange import P,E,read
from toe_20261215_spectral_w33 import generated
from itertools import product
from collections import Counter
def data(s):return json.loads((P/f'toe_20261216_{s}_results.json').read_text())
def run():
    d=data('dark');V=d['vertices'];K=np.array(d['basis'])
    A=np.array([[int((min(i,j),max(i,j)) in E) for j in V] for i in V])
    T=data('second')['intervals']
    unusual=[(i,j) for i,j,c,l,h in T if c not in V and l>0]
    count=Counter(v for t in unusual for v in t)
    pivot,=[i for i in count if count[i]==4]
    ends=sorted(set(count)-{pivot})
    assert len(ends)==4
    support=[V.index(i) for i in ends]
    R=np.linalg.matrix_power(A,4)-6*A@A+6*np.eye(74,dtype=int)
    from sympy import Matrix
    assert Matrix(R[:,support]).rank()==3
    assert np.array_equal(np.flatnonzero(K[:,0]),support) and not (R@K[:,0]).any()
    # Marking involution independently fixes the switch and negates the chain.
    m={59,93,139}
    perm,=[p for p in generated(read('matching_law')['generators'],160)
           if set(p[i] for i in m)==m and p!=bytes(range(160))]
    vertex=[E[perm[next(i for i,e in enumerate(E) if v in e)]][int(v>=40)] for v in range(80)]
    assert all((vertex[a],vertex[b])==E[perm[i]] for i,(a,b) in enumerate(E))
    assert perm[39]==39 and all(vertex[vertex[v]]==v for v in V)
    assert np.array_equal(K[[V.index(vertex[v]) for v in V]],-K)
    odd=sum(vertex[v]!=v for v in V)//2
    # Independent time-domain comparison in the full graph and chain.
    U=K/np.linalg.norm(K,axis=0);J=U.T@A@U
    prob=lambda t:float(abs(expm(-1j*J*t)[3,0])**2)
    t=minimize_scalar(lambda x:-prob(x),bounds=(1.,3.),method='bounded').x
    predicted=expm(-1j*J*t)[:,0];res=[]
    for e in [39,next(i for i,(a,b) in enumerate(E) if a in V and b in V and b in ends)]:
        for z in [0,-1,1j]:
            H=A.astype(complex)
            for a in d['flips']:
                i,j=map(V.index,E[a]);H[i,j]=H[j,i]=-1
            i,j=map(V.index,E[e]);H[i,j]=z;H[j,i]=np.conj(z)
            y=expm(-1j*H*t)@U[:,0]
            res.append([e,str(z),float(np.linalg.norm(y-U@predicted)),float(abs(U[:,3]@y)**2)])
    assert max(r[2] for r in res[:3])<1e-12 and min(r[2] for r in res[3:])>.01
    return dict(pivot=pivot,launch=ends,vertex_involution=vertex,odd_dimension=odd,
                test_time=t,transfer=prob(t),controls=res)
if __name__=='__main__':
    d=run();print(d)
    (P/'toe_20261216_readout_results.json').write_text(json.dumps(d,indent=2)+'\n')
