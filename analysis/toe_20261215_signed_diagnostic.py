"""Separate diagnostic: use only the signs as unit hopping amplitudes.
A local change of site signs cannot remove an odd cycle product. Evaluate
the exact shortest closed walks, spectra and fourth-order path interference.
No re-interpretation of a series coefficient as a measured hopping.
"""
from pathlib import Path
import json
import numpy as np
import sympy as sp
from toe_20261215_integer_law import graph,read,original
P=Path(__file__).parent

def main():
    E,M,adj,L=graph()
    L0=original(E)
    results=[]
    for row in read('integer_law')['results']:
        if not row['negative']:continue
        e,=row['negative']
        m=row['deleted']
        low={x for j in m for x in E[j]}
        u=[j for j in range(40) if j not in low]
        v=[j for j in range(40,80) if j not in low]
        W=np.zeros((37,37),np.int64)
        for i,lo,hi in row['intervals']:
            a,b=E[i]
            assert (lo>0)==(i!=e) and (hi<0)==(i==e)
            W[u.index(a),v.index(b)]=1 if lo>0 else -1
        i,j=E[e]
        X=W.copy()
        X[u.index(i),v.index(j)]=0
        witness=np.flatnonzero((L0[:,e]!=0)&(~np.any(L0[:,[k for k,(a,b) in enumerate(E) if a in low or b in low]],axis=1)))
        n=len(witness)
        assert n>0
        B=abs(W)
        def matrix(A):
            Z=np.zeros_like(A)
            return np.block([[Z,A],[A.T,Z]])
        # W has an odd sign on every surviving octagon through e.
        pos,neg=matrix(B),matrix(W)
        tr=[]
        for k in range(1,9):
            tr.append(int(np.trace(np.linalg.matrix_power(pos,k))-np.trace(np.linalg.matrix_power(neg,k))))
        assert tr==[0]*7+[32*n]
        # Opposite vertices on an octagon have one length-four path
        # through e. All other paths between this pair avoid e.
        D=np.linalg.matrix_power(pos,4)
        F=np.linalg.matrix_power(neg,4)
        x,y=map(int,np.unravel_index(np.argmax(D*D-F*F),D.shape))
        assert D[x,y]-F[x,y]==2
        assert np.count_nonzero(D*D<F*F)==0
        def stats(A):
            G=sp.Matrix(A@A.T)
            s=sp.symbols('s')
            q=sp.Poly(G.charpoly(s).as_expr(),s)
            null=q.terms()[-1][0][0]
            assert 37-null==sp.Matrix(A).rank()
            z=np.linalg.svd(A.astype(float),compute_uv=False)
            return dict(rank=37-null,zero_modes=2*null,least_positive_approx=float(z[36-null]),
                        polynomial_nonzero_squared=list(map(int,q.all_coeffs()[:38-null])))
        old=stats(B);new=stats(W);cut=stats(X)
        assert old['rank']==25 and new['rank']==cut['rank']==26
        # An exact first derivative for an independently perturbed link.
        # For either kernel the squared projection is rational.
        def leverage(A,a):
            Z=sp.Matrix.hstack(*sp.Matrix(A).nullspace())
            row=Z[a,:]
            return (row*(Z.T*Z).inv()*row.T)[0]
        q=leverage(B.T,u.index(i))*leverage(B,v.index(j))
        assert q>0
        results.append(dict(deleted=m,edge=e,orbit_size=row['orbit_size'],endpoints=[i,j],
            negative_octagons=n,example_edges=np.flatnonzero(L0[witness[0]]).tolist(),
            moment_difference=tr,positive=old,signed=new,removed=cut,local_splitting_slope_squared=str(q),
            fourth_power=dict(pair=[(u+v)[x],(u+v)[y]],positive=int(D[x,y]),signed=int(F[x,y]))))
        print(m,n,tr[-1],q,results[-1]['fourth_power'])
    return dict(rows=results,scope='Sign-normalized 74-site bipartite test, compared with all-positive and missing-link controls. One sign flip is detectable through loop products. The rank change is also obtained by changing the magnitude, so rank alone is not a sign witness.')
if __name__=='__main__':
    r=main()
    (P/'toe_20261215_signed_diagnostic_results.json').write_text(json.dumps(r,indent=2)+'\n')
