"""Polarize the same sixth-order coefficient on neutral charges supported
on the regular vertices. Accumulate contributions before specializing to a
single link. The resulting matrix has an exact sparse support.
"""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
import tempfile,json,math
import numpy as np
from toe_20261215_integer_law import graph,read,original,patterns,exact,build,unit
P=Path(__file__).parent

def compute(E,L0,row,fn,cache):
    m=row['deleted']
    _,targets,jobs=patterns(E,L0,m)
    low={x for i in m for x in E[i]}
    reg=sorted(set(range(80))-low)
    entries=defaultdict(lambda:[F(0),F(0),F(0)])
    for job in jobs:
        val=exact(job,fn,cache,targets)
        freq=Counter(x for e in job[0] for x in E[e])
        sites=sorted(v for v in reg if freq[v]>=2)
        assert len(sites) in (1,2)
        if len(sites)==2:
            assert len(job[0])==6 and job[2]=='bond' and E.index(tuple(sites)) in targets
        assert set(job[0])&targets=={e for e in targets if len(set(E[e])&set(sites))==1}
        for v in sites:
            for w in sites:
                if w>=v:
                    t=entries[v,w]
                    for k,q in enumerate(val):t[k]+=q
    assert len(entries)==74+len(targets)
    records=[]
    A=np.zeros((80,80),float)
    B=np.zeros_like(A)
    for (i,j),(a,b,t) in sorted(entries.items()):
        lo=math.floor(unit*(a-t))
        hi=math.ceil(unit*(b+t))
        v=round(unit*(a+b)/2)
        records.append([i,j,lo,hi,v])
        A[i,j]=A[j,i]=v
        B[i,j]=B[j,i]=max(v-lo,hi-v)
        if i!=j:assert lo>0
    prev=next(t for t in read('integer_law')['results'] if t['deleted']==m)
    for e,lo,hi in prev['intervals']:
        i,j=E[e]
        assert abs(A[i,i]+A[j,j]-2*A[i,j]-(lo+hi)/2)<4
    W=A[np.ix_(reg,reg)]
    R=B[np.ix_(reg,reg)]
    Q=np.linalg.qr(np.vstack([np.eye(73),-np.ones(73)]))[0]
    z=np.linalg.eigvalsh(Q.T@W@Q)
    bound=np.max(np.sum(R,axis=1))
    print(m,'negative',sum(z<0),'indeterminate',sum(abs(z)<bound),
          'spectrum',np.round(z[:4]/1e10,3),'radius',round(bound/1e10,3),
          'diag',np.round(np.sort(W.diagonal())[:4]/1e10,3),flush=True)
    return dict(deleted=m,orbit_size=row['orbit_size'],regular_vertices=reg,
                entries=records,nominal_restricted_eigenvalues=z.tolist(),
                max_row_uncertainty=int(bound))

def main(fn):
    E,_,_,_=graph()
    L0=original(E)
    cache={}
    rows=[]
    for r in sorted(read('matching_law')['orbits'],key=lambda q:(q['deleted']!=[59,93,139],not q['joining_edges'])):
        v=compute(E,L0,r,fn,cache)
        rows.append(v)
    return dict(denominator=unit,encoding='[u,v,lower,upper,nominal] in vertex labels. Symmetric. All entries and eigenvalues divided by denominator. Positive common scale omitted. Nominal spectra are floating point.',rows=rows)
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:d=main(build(tmp))
    (P/'toe_20261215_charge_response_results.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
