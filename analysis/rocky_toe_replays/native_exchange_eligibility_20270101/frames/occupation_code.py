"""Native charge-four determinant pair is an exact SQS diagonal-information code."""
import itertools as it,json,math
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import numpy as np
from sympy import Matrix,ZZ
from sympy.matrices.normalforms import smith_normal_form
from phase_frames import reduce_col
from cayley_u1 import matrices
from cayley_winding import forms

def main():
    _,H,num,Q16,_=matrices()
    ids=np.flatnonzero(num==4)
    h=H[np.ix_(ids,ids)].real.astype(np.int64);I=np.eye(len(ids),dtype=np.int64)
    G=I.copy()
    for e in [-12,-8,0,4]:G=G@(h-e*I)
    Q=Q16[np.ix_(ids,ids)].real.astype(np.int64)
    B=np.array([reduce_col((16*I-Q)@G),reduce_col(Q@G)]).T
    assert np.array_equal(B.T@B,28*np.eye(2)) and np.array_equal(h@B,-24*B)
    v=B@np.array([[1,1],[1,-1]],int)//2
    assert np.array_equal(v.T@v,14*np.eye(2)) and np.count_nonzero(v[:,0]*v[:,1])==0
    supports=[{tuple(i for i in range(8)if m>>(7-i)&1)for m,r in zip(ids,v[:,j])if r}for j in range(2)]
    A,C,*_=forms();assert {frozenset(s)for s in supports}=={frozenset(A),frozenset(C)}
    # For all occupation patterns on up to four sites, exact compressed projectors.
    counts={}
    for k in range(1,5):
        count=0;leak=0;worst=0
        for S in it.combinations(range(8),k):
            for bits in it.product((0,1),repeat=k):
                sel=np.ones(len(ids),bool)
                for i,b in zip(S,bits):sel&=((ids>>(7-i))&1)==b
                M=v[sel].T@v[sel]
                assert M[0,1]==0
                count+=1;leak+=int(M[0,0]!=M[1,1]);worst=max(worst,abs(int(M[0,0]-M[1,1])))
        if k<4:assert leak==0
        counts[k]={'patterns':count,'non_scalar':leak,'max_probability_difference':str(F(worst,14))}
    # A known <=3-set can dephase in any occupation function with no logical record;
    # unknown one-site diagonal error correctable by pair support <=2.
    # Integer phase lattice: differences within EACH design generate full A7 root lattice.
    arr=[np.array([[int(i in s)for i in range(8)] for s in sorted(sup)],int)for sup in supports]
    D=np.r_[arr[0][1:]-arr[0][0],arr[1][1:]-arr[1][0]]
    sm=smith_normal_form(Matrix(D),domain=ZZ)
    invariant=[int(sm[i,i])for i in range(8)]
    assert list(map(abs,invariant))==[1]*7+[0]
    # For every two-reference selection, count charge-four electric ice configurations.
    # Six controlled sites, three occupied: twenty potential balanced link patterns.
    # Projected phase orbit in each pattern = row-block rank from the original doublet.
    ice=[]
    for ref in it.combinations(range(8),2):
        ctrl=[i for i in range(8)if i not in ref]
        mask=sum(1<<(7-i)for i in ctrl)
        rankcounts=Counter()
        allpatterns=Counter()
        for m in range(7):
            for S in it.combinations(ctrl,m):
                p=sum(1<<(7-i)for i in S);sel=(ids&mask)==p
                if not np.any(sel):continue
                r=int(np.linalg.matrix_rank(v[sel],tol=1e-9))
                allpatterns[(m,r)]+=1
                if m==3:rankcounts[r]+=1
        assert rankcounts==Counter({0:6,1:12,2:2})
        # Actual one-particle chart embedding has two refs, not independent rotor.
        ice.append({'refs':ref,'balanced_pattern_rank_counts':dict(rankcounts),
                  'all_sector_ranks':[[m,r,n]for (m,r),n in sorted(allpatterns.items())],
                  'entire_phase_orbit_span_dimension':sum(r*n for (m,r),n in allpatterns.items())})
    data={'ground_supports':[sorted(s)for s in supports],'three_site_privacy':counts,'phase_difference_smith':invariant,'ice_patterns':ice}
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print('PASS: exact SQS branches, occupation privacy',counts,'phase lattice SNF',invariant,'ice',ice[0])
if __name__=='__main__':main()
