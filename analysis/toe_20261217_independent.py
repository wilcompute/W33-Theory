"""Independent finite-temperature checks by momentum integration and energy differences."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from itertools import combinations_with_replacement
import json
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.integrate import quad
from math import prod,factorial
def read(path):return json.loads(Path(__file__).with_name(path).read_text())
def setup():
    raw=read('toe_20261216_cubic_memory.json')
    T={tuple(i for i in t if i!=27):s for t,s in zip(raw['blocks'],raw['signs']) if 27 in t}
    ix={a:i for i,a in enumerate(combinations_with_replacement(range(27),3))}
    triples=[]
    for l,t in enumerate(T):
        for i in t:
            for j in range(27):
                b=tuple(sorted([k for k in t if k!=i]+[j]))
                triples.append((ix[b],27*i+j,l,prod(factorial(b.count(k)) for k in set(b))))
    r,c,h,w=np.array(triples).T
    def matrix(z):
        M=coo_matrix((z[h],(r,c)),shape=(len(ix),729)).tocsr()
        return M.conj().T@coo_matrix((w*z[h],(r,c)),shape=M.shape).tocsr()
    G=matrix(np.array(list(T.values())))
    n,k=connected_components(abs(G),directed=False)
    cols=np.array([np.flatnonzero(k==j) for j in range(n) if sum(k==j)==6])
    assert cols.shape==(72,6)
    def spec(theta):
        M=matrix(np.array(list(T.values()))*np.exp(1j*theta)).toarray()
        return np.maximum(0,np.linalg.eigvalsh(M[cols[:,:,None],cols[:,None,:]]))
    return spec
def thermal(z,fermi):
    def integrand(p):
        a=np.exp(-np.hypot(z,p))
        return p*p*(-np.log1p(a) if fermi else np.log1p(-a))
    return quad(integrand,0,np.inf,epsabs=2e-12)[0]/(2*np.pi**2)
def main():
    spec=setup()
    U=np.array(read('toe_20261217_standard_flats.json')['phase_lifts_times_30'][0])/30
    t=read('toe_20261217_trapping.json')['finite']
    checks=[]
    for row in t:
        T=row['T']
        r=row['r']
        x=spec(U@np.array(row['angles'] if 'angles' in row else [np.pi-row['angle'],np.pi,np.pi+row['angle']]))
        val=72*180*np.log(6)-(x*x*np.log(np.maximum(1e-28,x))).sum()
        for y,num in zip(*np.unique(x.round(12),return_counts=True)):
            z=np.sqrt(y)/T
            val+=num*T**4/row['epsilon']*(3*thermal(z,False)+8*thermal(z*r,True))
        assert abs(val-row['potential'][0])<1e-6
        checks.append(float(val-row['potential'][0]))
    return dict(errors=checks,max_error=max(map(abs,checks)))
if __name__=='__main__':
    out=main()
    print(out)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
