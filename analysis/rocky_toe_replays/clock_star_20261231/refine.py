"""Inductive mixed derivative witness plus numerical stress tests on nested stars."""
import json,itertools as it
import sympy as s
import numpy as np

def mixed():
    # Euclidean specialization of the rational coefficient after factoring out sqrt(-T_parent).
    # Old edge (0,1) and uniform change of the five new squared lengths.
    u=s.Symbol('u')
    def length(a,b):
        if a==b:return s.Integer(0)
        return s.Rational(2,5)+u if 5 in (a,b) else s.Integer(1)
    def turn(v,h):
        G=s.Matrix([[(length(v[0],a)+length(v[0],b)-length(a,b))/2 for b in v[1:]] for a in v[1:]])
        B=(-s.ones(4,1)).row_join(s.eye(4))
        J=G.subs(u,0).inv()*B
        C=B.T*J
        d=-J.T*G.diff(u)*J
        i,j=[k for k,a in enumerate(v) if a not in h]
        return -(d[i,j]-C[i,j]*(d[i,i]/C[i,i]+d[j,j]/C[j,j])/2)/5
    total=0
    for k in (2,3,4):
        h=(0,1,k)
        for a in set(range(5))-set(h):
            total+=turn([x for x in range(6) if x!=a],h)/6
    assert total==-15
    return str(total)

def sweep(seed,depth=6):
    rng=np.random.default_rng(seed)
    X=rng.normal(size=(5,4))
    cells=[tuple(range(5))]
    lengths={}
    rows=[]
    for z in range(5,5+depth):
        v=cells.pop(rng.integers(len(cells)))
        X=np.vstack([X,X[list(v)].mean(0)])
        cells.extend(tuple(a for a in v if a!=i)+(z,) for i in v)
        edges=sorted(set(e for c in cells for e in it.combinations(c,2)))
        E=[e for e in edges if e[-1]>=5]
        H=sorted(set(h for c in cells for h in it.combinations(c,3) if h[-1]>=5))
        for e in edges:
            if e not in lengths:
                x=X[e[0]]-X[e[1]]
                lengths[e]=x@x-2*x[0]**2
        eye=np.eye(len(E)+1)
        def gram(v):
            def d(i,j):
                if i==j:return 0*eye[0]
                e=tuple(sorted((i,j)))
                return lengths[e]*eye[0]+(eye[1+E.index(e)] if e in E else 0)
            return np.array([[(d(v[0],a)+d(v[0],b)-d(a,b))/2 for b in v[1:]] for a in v[1:]]).transpose(2,0,1)
        # independent perturbations small enough to preserve all 4-simplex signatures
        perturb=rng.normal(size=len(E))
        def shifts(v):
            G=gram(v)
            return G[0],np.einsum('i,ijk->jk',perturb,G[1:])
        amp=min(.003,min(.2/np.linalg.norm(np.linalg.solve(*shifts(c))) for c in cells))
        old=lengths.copy()
        for e,p in zip(E,perturb):lengths[e]+=amp*p
        Y=np.zeros((len(H),len(E)))
        for c in cells:
            G=gram(c)
            assert (np.linalg.eigvalsh(G[0])<0).sum()==1
            B=np.c_[-np.ones(4),np.eye(4)]
            J=np.linalg.solve(G[0],B)
            C=B.T@J
            d=-J.T@G[1:]@J
            for i,j in it.combinations(range(5),2):
                h=tuple(a for k,a in enumerate(c) if k not in (i,j))
                if h not in H:continue
                Y[H.index(h)]-=np.sqrt(-np.linalg.det(G[0]))*(d[:,i,j]-C[i,j]*(d[:,i,i]/C[i,i]+d[:,j,j]/C[j,j])/2)
        cols=[]
        for h,y in zip(H,Y):
            G=gram(h)
            a=np.trace(np.linalg.inv(G[0])@G[1:],axis1=1,axis2=2)/4
            cols.append((np.outer(a,y)-np.outer(y,a)).ravel())
        M=np.array(cols)
        singular=np.linalg.svd(M/np.linalg.norm(M,axis=1)[:,None],compute_uv=False)
        assert singular[-2]>1e-7 and singular[-1]<1e-3*singular[-2]
        rows.append([len(cells),len(E),len(H),len(H)-1,float(singular[-2]),float(singular[-1])])
        lengths=old
    return rows
if __name__=='__main__':
    print(json.dumps(dict(mixed=mixed(),runs=[sweep(k) for k in (2,5,9)]),indent=2))
