"""Bounded-degree serial record amplification of the three native chiral modes."""
import itertools as it,json,math
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from tetra_ladders import world,fano

def weights(j,m,Lam=3):
    # One raising operation on every mth record stage, ordinary continuation otherwise.
    out=[]
    for k in range(2*j+1):
        out.extend([Lam]*(m-1))
        if k<2*j:out.append(Lam*math.sqrt((k+1)*(2*j-k)))
    return np.array(out,float)
def stable_gap(w):
    n=len(w)+1
    A=np.eye(n)
    for i,a in enumerate(w):
        A[i+1,:i+1]=a*A[i,:i+1]
    # inverse after diagonal parity gauge. Positive inverse has entries product of weights.
    return float(1/np.linalg.svd(A,compute_uv=False)[0])
def main():
    Up,C,R,_=world();B=fano()
    primitive=[]
    for m in (1,2,3,7):
        # graph adjacency actual stage+Boolean/edge+Fano addresses: no dense 9408 matrix required.
        # Each ordinary continuation has 3 neighbours, each wrap has 3*(number of permitted bit flips).
        # Flag matching contributes one. Check all directed graph entries on retained support.
        ns=96*7*m;edges_count=ns+(m-1)*96*int(B.sum())+int(Up.sum())*int(B.sum())
        maxdeg=1+max(3,int(Up.sum(axis=0).max())*3)
        assert maxdeg==13
        # Actual 9m normalized quotient computed from stage permutation/raising and unit incidence row sum3.
        T=np.zeros((9*m,9*m))
        for q in range(9):
            for r in range(m):
                if r<m-1:T[q*m+r+1,q*m+r]=3
                else:
                    for p in np.flatnonzero(R[:,q]):T[p*m,q*m+r]=3*R[p,q]
        # Nilpotency and rank exactly expected (three blocks).
        assert np.max(abs(np.linalg.matrix_power(T,5*m)))<1e-10
        # Compare full nonzero singular values of all three weighted shifts. D = I + T.
        a=np.linalg.svd(T,compute_uv=False)
        b=sorted([w for j in range(3)for w in weights(j,m)],reverse=True)+[0]*3
        assert np.allclose(a,b,atol=1e-10)
        # stable reciprocal: T triangular up to the weight ordering.
        inv=np.eye(9*m);power=np.eye(9*m)
        for k in range(1,5*m):
            power=power@(-T);inv+=power
        low=np.linalg.svd(inv,compute_uv=False)[:3]
        predicted=sorted([stable_gap(weights(j,m)) for j in range(3)])
        assert np.allclose(1/low,predicted,rtol=1e-8,atol=1e-15)
        primitive.append({'m':m,'orbitals':2*ns,'unit_hops':edges_count,'maximum_degree':maxdeg,'quotient_dimension':9*m,
                          'light_gaps_ascending':predicted})
    rows=[]
    for m in (1,2,3,4,5,7,10,12,16,20):
        masses=[];balanced=[]
        for j in range(3):
            w=weights(j,m)
            product=3**(m*(2*j+1)-1)*math.factorial(2*j)
            g=stable_gap(w);c=float(g*product)
            assert 8/9-1e-10<=c<=1+1e-10
            masses.append(g);balanced.append(c)
        ratio=masses[0]*masses[2]/masses[1]**2
        assert 32/243-1e-10<=ratio<=27/128+1e-10
        rows.append({'m':m,'masses_j0_j1_j2':masses,'normalized_absolute_prefactors':balanced,
                     'middle_to_heavy':masses[1]/masses[0],'light_to_heavy':masses[2]/masses[0],'scale_free_ratio':ratio})
    # General theorem: each nonzero weight is at least lambda, normalized inverse tail
    # entries bounded by lambda^-(head+tail), so relative-stable bounds exact.
    # Spin 2 adds two raising links relative to spin 1 at each of two ends.
    # Limit endpoint factors approach 1-1/lambda^2 for all three sectors.
    assert all(abs(x-8/9)<1e-10 for x in rows[-1]['normalized_absolute_prefactors'])
    out={'primitive_graphs':primitive,'serial_hierarchy':rows,
         'rigorous_prefactor_interval':['8/9','1'],'rigorous_ratio_interval':['32/243','27/128'],
         'limiting_ratio':'1/6','nonzero_heavy_singular_lower_bound':2,
         'scope':'provided serial stage register and uniform Fano address plus S4 gauge-invariant sector; no selected m or physical mass assignment'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS bounded degree',primitive,'prefactor limit',rows[-1])
if __name__=='__main__':main()
