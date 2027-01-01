"""Nested Euclidean 1-5 refinements. Squared lengths are independent variables."""
from itertools import combinations
import numpy as np


def split(simplex,v):
    return [tuple(sorted(set(simplex)-{x}|{v})) for x in simplex]


base = tuple(range(5))
outer = split(base,5)
cells = outer[1:]+split(outer[0],6)
edges = sorted(set(e for simplex in cells for e in combinations(simplex,2)))
internal = [e for e in edges if max(e)>=5]
hinges = sorted(set(t for simplex in cells for t in combinations(simplex,3)))


def evaluate(simplices,d):
    deficit = {t:np.pi*(1+(max(t)>=5)) for t in hinges}
    present = set()
    for simplex in simplices:
        M = d[np.ix_(simplex,simplex)]
        G = (M[0,1:,None]+M[None,0,1:]-M[1:,1:])/2
        assert np.linalg.eigvalsh(G)[0]>0
        W = np.vstack((-np.ones(4),np.eye(4)))
        K = W@np.linalg.inv(G)@W.T
        for i,j in combinations(range(5),2):
            t = tuple(v for k,v in enumerate(simplex) if k not in (i,j))
            present.add(t)
            deficit[t] -= np.arccos(np.clip(-K[i,j]/np.sqrt(K[i,i]*K[j,j]),-1,1))
    S = 0.
    grad = dict.fromkeys(edges,0.)
    for t in sorted(present):
        es = list(combinations(t,2))
        x = np.array([d[e] for e in es])
        area = np.sqrt(x.sum()**2-2*x@x)/4
        S += area*deficit[t]
        for e,y in zip(es,x):
            grad[e] += (x.sum()-2*y)*deficit[t]/(16*area)
    return S, np.array([grad[e] for e in internal]),max(abs(deficit[t]) for t in present if max(t)>=5) if len(simplices)>1 else 0.


def test():
    rng = np.random.default_rng(887)
    points = np.vstack((np.zeros(4),np.eye(4),np.zeros((2,4))))
    rows = []
    for _ in range(4):
        for v,s in [(5,base),(6,outer[0])]:
            w = rng.uniform(.8,1.2,5)
            points[v] = w@points[list(s)]/sum(w)
        d = np.sum((points[:,None]-points[None,:])**2,axis=-1)
        a,g,curv = evaluate(cells,d)
        assert abs(a-evaluate([base],d)[0])<1e-11 and np.linalg.norm(g)<1e-10
        J = np.zeros((10,8))
        for i,(v,w) in enumerate(internal):
            for j in [5,6]:
                J[i,4*(j-5):4*(j-4)] = 2*(points[v]-points[w])*(int(v==j)-int(w==j))
        assert np.linalg.matrix_rank(J)==8
        def shift(e,eps):
            y = d.copy()
            y[e] += eps
            y[e[::-1]] += eps
            return evaluate(cells,y)
        def hessian(eps):
            return np.array([(shift(e,eps)[1]-shift(e,-eps)[1])/(2*eps) for e in internal]).T
        H = (4*hessian(5e-7)-hessian(1e-6))/3
        eig = np.linalg.svd(H,compute_uv=False)
        assert eig[1]>1.e-3 and eig[2]<1.e-5 and np.linalg.norm(H@J)<1.e-5
        # Off-shell deformation of the shared internal edge
        delta,grad,defect = shift((5,6),.0002)
        assert defect>1e-4 and np.linalg.norm(grad)>1e-4
        # Eliminate the second center, keeping a curved first triangulation.
        coarse = d.copy()
        coarse[1,5] += .002
        coarse[5,1] += .002
        # New center at the metric barycenter of simplex 12345.
        sub = list(outer[0])
        D = coarse[np.ix_(sub,sub)]
        coarse[sub,6] = coarse[6,sub] = D.mean(axis=1)-D.mean()/2
        ac,gc,dc = evaluate(outer,coarse)
        af,gf,df = evaluate(cells,coarse)
        assert dc>.001 and abs(ac-af)<1e-11 and np.linalg.norm(gc-gf)<1e-10
        rows.append(list(map(float,[a,curv,*eig[:3],np.linalg.norm(H@J),defect,delta-a,np.linalg.norm(grad),dc,af-ac,np.linalg.norm(gc-gf)])))
    return rows

if __name__=='__main__':
    print(test())
