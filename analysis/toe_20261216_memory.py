"""Frequency reduction, moment reconstruction and finite-cutoff eight-order checks."""
from toe_20261216_exchange import E,P,read
import numpy as np,json,math
import scipy.linalg as la
def signature(A):
    w=la.eigvalsh(A)
    return [int(sum(w<0)),float(w[0]),float(w[-1])]
def reduce(D,U,Z):
    B=U.T@D@Z;C=Z.T@D@Z
    return U.T@D@U-B@la.solve(C,B.T),C
def run():
    frames=json.loads((P/'toe_20261216_frame_results.json').read_text())
    rows=[]
    for frame in frames:
        m=frame['marks']
        ds=np.load(P/('toe_20261216_multi_'+'_'.join(map(str,m))+'.npz'))
        V=list(ds['V']);M=ds['A']
        F=np.array([[int((min(v,w),max(v,w)) in E) for w in frame['branches']]+[int(v<40)] for v in V])
        H=np.linalg.qr(np.column_stack([np.ones(74),F]),mode='complete')[0][:,1:]
        U=H[:,:4];Z=H[:,4:]
        D=np.zeros((74,74));R=D.copy()
        for a,b,l,h in next(r for r in read('charge_inertia')['rows'] if r['deleted']==m)['intervals']:
            i,j=V.index(a),V.index(b)
            D[i,j]=D[j,i]=(l+h)/2e12
            R[i,j]=R[j,i]=(h-l)/2e12
        # Unit-mass second-order comparison, stripped sixth matrix times 10^6
        A=U.T@D@U;B=U.T@D@Z;C=Z.T@D@Z
        w,Y=la.eigh(C);assert min(w)>0
        s=.4+.7j;Q=H.T@D@H
        W=A+s*s*np.eye(4)-B@la.solve(C+s*s*np.eye(69),B.T)
        err=la.norm(la.inv(W)-la.inv(Q+s*s*np.eye(73))[:4,:4])
        assert err<1e-9
        # Exact projected trajectory from full evolution vs static elimination.
        S,_=reduce(D,U,Z)
        def response(A,t):
            y,T=la.eigh(A);a=np.sqrt(abs(y))
            return (T[:4]*np.where(y>0,np.cos(t*a),np.cosh(t*a)))@T[:4].T
        memory=[]
        for t in [.25,1,2,4]:
            K=(B@Y*(np.sin(t*np.sqrt(w))/np.sqrt(w)))@(B@Y).T
            memory.append([t,float(la.norm(K)),float(la.norm(response(Q,t)-response(S,t)))])
        rowsK=[]
        for k,X in enumerate(M):
            J,C8=reduce(X[4],U,Z)
            def combine(x):return sum(X[j]*x**j for j in range(5))
            L,Cx=reduce(combine(8),U,Z)
            corners=[sum(X[k0]*8**k0*math.comb(r,k0)/math.comb(4,k0) for k0 in range(r+1)) for r in range(5)]
            rowsK.append(dict(K=k+1,restricted8=signature(U.T@X[4]@U),hidden8=signature(C8),
                              schur8=signature(J),combined8=signature(L),hidden_combined8=signature(Cx),
                              control_min=float(min(la.eigvalsh(H.T@a@H)[0] for a in corners)),
                              combined16=signature(H.T@combine(16)@H)))
        # Observable subspace for a separate nearest-neighbor hopping model
        graph=np.array([[int((min(i,j),max(i,j)) in E) for j in V] for i in V])
        T=74*F-F.sum(0);cols=[]
        for k in range(75):
            cols.append(T);T=graph@T%1000003
        from sympy.polys.matrices import DomainMatrix
        from sympy import GF
        rank=DomainMatrix.from_list(np.column_stack(cols).tolist(),GF(1000003)).rank()
        rows.append(dict(m=m,schur6=signature(S),hidden6=signature(C),error_bound=float(max(R.sum(1))),
                         growth_rate=float(np.sqrt(-la.eigvalsh(Q)[0])),resolvent_error=float(err),
                         samples=memory,adjacency_krylov_lower=rank,cutoffs=rowsK))
        print(m,rank,memory[-1],rowsK[-1],flush=True)
    return rows
if __name__=='__main__':
    (P/'toe_20261216_memory_results.json').write_text(json.dumps(run(),indent=2)+'\n')
