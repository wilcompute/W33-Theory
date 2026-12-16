"""Spectral continuation in the unit-harmonic truncation and exact single cut checks."""
import json,gzip,itertools,math
from fractions import Fraction as F
from collections import Counter
import numpy as np
from toe_20261216_exchange import read,P,E
def main():
    path=P/'toe_20261216_eighth_results.json'
    raw=path.read_bytes() if path.exists() else gzip.decompress((P/(path.name+'.gz')).read_bytes())
    data=json.loads(raw)['rows']
    Q=np.linalg.qr(np.vstack([np.eye(73),-np.ones(73)]))[0]
    rows=[]
    for r in data:
        T=[]
        for t in r['sparse_upper'].values():
            D=np.zeros((74,74))
            for i,j,a in t:D[i,j]=D[j,i]=a
            T.append(Q.T@D@Q)
        x,V=np.linalg.eigh(T[2])
        v=V[:,0]
        y=np.linalg.eigvalsh(T[4])
        # Power coefficients to Bernstein on [0,8]. Positive definiteness
        # of the five matrices implies positivity of the convex combination.
        corners=[sum(T[k]*8**k*math.comb(i,k)/math.comb(4,k) for k in range(i+1)) for i in range(5)]
        bound=min(np.linalg.eigvalsh(a)[0] for a in corners)
        rows.append(dict(deleted=r['marks'],sixth_negative=int(sum(x<0)),eighth_negative=int(sum(y<0)),
                         sixth_min=x[0],eighth_on_sixth_min=v@T[4]@v,
                         bernstein_floor_0_8=bound,order8_at_8=np.linalg.eigvalsh(corners[-1])[0],
                         at_16=np.linalg.eigvalsh(sum(A*16**j for j,A in enumerate(T)))[0]))
    assert len(rows)==31
    return dict(rows=rows,scope='Dimensionless formal series after removing common positive factor and fourth power. No all-harmonic or perturbative remainder bound.')
if __name__=='__main__':
    d=main()
    print(Counter((r['sixth_negative'],r['eighth_negative']) for r in d['rows']))
    print(min(r['bernstein_floor_0_8'] for r in d['rows']),min(r['eighth_on_sixth_min'] for r in d['rows']),max(r['at_16'] for r in d['rows']))
    (P/'toe_20261216_persistence_results.json').write_text(json.dumps(d,indent=2)+'\n')
