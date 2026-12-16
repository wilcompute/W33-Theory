"""Incidence-defined four-planes. Integer certification on sixth-order interval matrices."""
from toe_20261216_exchange import E,P,read
import numpy as np,json
from itertools import combinations
from sympy import Matrix
def test():
    rows=[]
    for r in read('charge_inertia')['rows']:
        if r['index_upper']!=1:continue
        V=[i for i,j,l,h in r['intervals'] if i==j]
        low=set(range(80))-set(V)
        N=[{sum(e)-v for e in E if v in e} for v in range(80)]
        c,=[v for v in range(80) if len(N[v]&low)==3]
        branches=sorted(N[c]&low)
        D=np.zeros((74,74),object);R=D.copy()
        for a,b,l,h in r['intervals']:
            i,j=V.index(a),V.index(b)
            D[i,j]=D[j,i]=(l+h)//2
            R[i,j]=R[j,i]=h-D[i,j]
        def col(T):
            return np.array([74*int(v in T)-len(T) for v in V],object)
        X=col(set(range(40))&set(V))
        B=np.stack([col(N[w]&set(V)) for w in branches],axis=1)
        def safe(Y):
            C=Y.T@D@Y;H=abs(Y).T@R@abs(Y)
            A=Matrix((C-np.diag(H.sum(1))).tolist())
            return [int(A[:k,:k].det()) for k in range(1,4)]
        U=np.column_stack([B,X])
        assert all(U.sum(0)==0)
        H=abs(U).T@R@abs(U)
        C=U.T@D@U
        det=int(Matrix((C+np.diag(H.sum(1))).tolist()).det())
        assert min(safe(B))>0 and det<0
        # Exact witness to failure of dynamical closure under projected D.
        for j in range(4):
            for a,b in combinations(range(74),2):
                if (U[a]==U[b]).all():
                    gap=abs((D[a]-D[b])@U[:,j])-(R[a]+R[b])@abs(U[:,j])
                    if gap>0:break
            else:continue
            break
        else:raise AssertionError
        # Rank penalty vanishes on the neutral orthogonal complement.
        W=np.column_stack([U,np.ones(74,object)])
        H=D-np.diag(R.sum(1))+10**12*(W@W.T)
        # Exact Sylvester test by fraction-free elimination
        prev=1
        for n in range(74):
            pivot=H[0,0]
            assert pivot>0
            H=(pivot*H[1:,1:]-np.outer(H[1:,0],H[0,1:]))//prev
            prev=pivot
        rows.append(dict(marks=r['deleted'],center=c,branches=branches,
                         complement_check_digits=len(str(prev)),positive_minors=safe(B),upper_determinant=det,
                         leakage=[V[a],V[b],j,gap],orbit_size=r['orbit_size']))
    assert sum(r['orbit_size'] for r in rows)==17280
    return rows
if __name__=='__main__':
    rows=test()
    print(len(rows),[r['leakage'] for r in rows])
    (P/'toe_20261216_frame_results.json').write_text(json.dumps(rows,indent=2)+'\n')
