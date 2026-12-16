"""Exact interval tests after a uniformly sampled endpoint reversal and recentering."""
from pathlib import Path
from collections import Counter
import json,numpy as np
P=Path(__file__).parent
def read(s):return json.loads((P/f'toe_20261215_{s}_results.json').read_text())
E=[tuple(v['endpoints']) for v in read('temporal_native_five_fronts')['native']['edgeCases']]
def main():
    rows=[];count=0
    M=74*np.eye(74,dtype=np.int64)-1
    for r in read('charge_inertia')['rows']:
        m=r['deleted'];V=[i for i,j,l,h in r['intervals'] if i==j]
        low=set(range(80))-set(V)
        common=[v for v in range(80) if sum(v in e and sum(e)-v in low for e in E)==3]
        assert len(common)==int(r['index_lower']==r['index_upper']==1)
        if common:count+=r['orbit_size']
        S=np.array([[1-2*int(i in e) for i in V] for k,e in enumerate(E) if k not in m],np.int64)
        G=S.T@S
        A=np.zeros((74,74),np.int64);B=A.copy()
        for a,b,l,h in r['intervals']:
            i,j=V.index(a),V.index(b)
            if i!=j:assert G[i,j]==145
            A[i,j]=A[j,i]=l//10**6
            B[i,j]=B[j,i]=-(-h//10**6)
        C=(A+B)//2;R=np.diag((B-C).sum(1))
        # Exact object arithmetic. Matrices sandwich every admissible D.
        def avg(X):return (M.astype(object)@X@M)*G
        L=avg(C-R);U=avg(C+R)
        d=L.diagonal()
        a=min((d[i]+d[j]-2*L[i,j],i,j) for i in range(74) for j in range(i))
        assert a[0]>0
        Q=np.linalg.qr(np.vstack([np.eye(73),-np.ones(73)]))[0]
        y=Q@np.linalg.eigh(Q.T@U.astype(float)@Q)[1][:,0]
        z=np.rint(y*10000).astype(np.int64)
        z[-1]=-sum(z[:-1]);z=z.astype(object)
        upper=int(z@U@z)
        assert sum(z)==0 and upper<0
        rows.append(dict(deleted=m,orbit_size=r['orbit_size'],common_center=common,minimum_dipole_lower=int(a[0]),
                         charge=dict(zip(V,z.tolist())),collective_upper=upper))
    assert count==80*4*54==17280
    return dict(denominator=74**2*157*10**12,unprojected_link_factor='145/157',index_one=count,rows=rows)
if __name__=='__main__':
    d=main()
    (P/'toe_20261216_exchange_results.json').write_text(json.dumps(d,indent=2)+'\n')
    print('PASS',len(d['rows']),min(t['minimum_dipole_lower'] for t in d['rows']))
