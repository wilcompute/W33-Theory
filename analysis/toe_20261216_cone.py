"""Exact minimal closure under two adjacency operators and propagation controls."""
from toe_20261216_exchange import E,read,P
import numpy as np,json
from sympy import Matrix,factor
from scipy.sparse.csgraph import shortest_path
from scipy.linalg import expm
def closure(A,U,scale):
    X=U;S=X;ranks=[]
    for _ in range(75):
        piv=S.rref()[1];ranks.append(len(piv))
        if len(ranks)>1 and ranks[-1]==ranks[-2]:break
        X=A*X;S=S.row_join(X)
    T=S[:,list(piv)];idx=list(T.T.rref()[1])
    D=T[idx,:].inv()*(A*T)[idx,:]
    assert A*T==T*D
    H=T.T*T
    assert H*D==D.T*H
    return dict(ranks=ranks,pivots=list(piv),matrix=[[str(a/scale) for a in r] for r in D.tolist()],
                polynomial=str(factor((D/scale).charpoly().as_expr())))
def dynamic(m):
    V=sorted(set(range(80))-{v for i in m for v in E[i]})
    H=np.array([[int((min(i,j),max(i,j)) in E) for j in V] for i in V])
    d=shortest_path(H,directed=False,unweighted=True)
    assert np.isfinite(d).all()
    arcs=list(zip(*np.nonzero(H)));index={e:i for i,e in enumerate(arcs)}
    G=np.zeros((len(arcs),len(arcs)))
    B=np.zeros((len(arcs),74));tail=[]
    for a,(i,j) in enumerate(arcs):
        tail.append(i);B[a,i]=1/np.sqrt(H[i].sum())
        for k in np.flatnonzero(H[i]):G[index[j,i],index[i,k]]=2/H[i].sum()-int(k==j)
    assert np.allclose(G.T@G,np.eye(len(G)))
    R=B.copy();series=[]
    for t in range(int(d.max())+1):
        p=np.zeros_like(H,dtype=float)
        np.add.at(p,tail,R**2)
        assert np.max(p[d>t],initial=0)==0
        assert np.min(p[d==t])>0
        series.append([t,float(np.min(p[d==t])),float(np.max(p[d==t])),float(np.mean((p*d).sum(0)))])
        R=G@R
    # Antisymmetric divergence-free circulation around a cycle
    basis=Matrix(np.array([[int(i==u)-int(i==v) for u,v in arcs if u<v] for i in range(74)])).nullspace()
    h=np.zeros(len(arcs))
    for (u,v),x in zip([(u,v) for u,v in arcs if u<v],basis[0]):
        h[index[u,v]]=float(x);h[index[v,u]]=-float(x)
    assert np.allclose(G@h,h)
    p=abs(expm(-.1j*H))**2
    return dict(diameter=int(d.max()),cone=series,stationary_cycle_dimension=len(basis),
                continuous_at_tenth_max_distance=[float(x(p[d==d.max()])) for x in (np.min,np.max)])
def run():
    rows=[]
    for f in json.load(open(P/'toe_20261216_frame_results.json')):
        m=f['marks'];V=sorted(set(range(80))-{v for i in m for v in E[i]})
        A=Matrix([[int((min(i,j),max(i,j)) in E) for j in V] for i in V])
        U=Matrix([[int((min(i,j),max(i,j)) in E) for j in f['branches']]+[int(i<40)] for i in V])
        Q=74*Matrix.eye(74)-Matrix.ones(74)
        a=closure(A,Q*U,1);b=closure(Q*A,Q*U,74)
        print(m,a['ranks'],b['ranks'],b['polynomial'],flush=True)
        rows.append(dict(m=m,raw=a,neutral=b,propagation=dynamic(m)))
    return dict(rows=rows,native=dynamic([59,93,139]))
if __name__=='__main__':
    (P/'toe_20261216_cone_results.json').write_text(json.dumps(run(),indent=2)+'\n')
