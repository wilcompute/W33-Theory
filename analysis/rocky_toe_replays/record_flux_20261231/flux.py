"""Flux capacity, curvature and determinant readout on the original torus."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'exchange_volume_20261231'))
from growth import Mesh
from itertools import product
import numpy as np


def ranks(m):
    edges = {e:i for i,e in enumerate(sorted(m.deg))}
    a = np.zeros((len(m.faces),len(edges)),dtype=np.int16)
    for k,(x,y,z) in enumerate(m.faces):
        for e,v in [((x,y),1),((y,z),1),((x,z),-1)]:
            a[k,edges[e]]=v
    a %= 3
    r = 0
    for col in a.T:
        nz = np.flatnonzero(col[r:])
        if not len(nz):
            continue
        a[[r,r+nz[0]]]=a[[r+nz[0],r]]
        a[r] = (a[r]*col[r])%3
        idx = np.flatnonzero(col[r+1:])+r+1
        a[idx] = (a[idx]-col[idx,None]*a[r])%3
        r += 1
    cap = len(edges)-m.vertices+1
    assert cap==len(m.cells)+1 and cap-r==3
    return [len(m.cells),cap,r,cap-r]


def matrix(n,edges):
    M = np.eye(n,dtype=complex)
    for i,j in edges:
        M[i,i]+=1
        M[j,j]+=1
        M[i,j]-=1
        M[j,i]-=1
    return M


def test():
    m = Mesh()
    T = min(t for t in m.cells if m.marked(t))
    start = ranks(m)
    rows = [start]
    for k in [2,3,2,3]:
        old = set(m.deg)
        x = m.vertices
        t = T
        T = m.block(t,min(t),k)
        fresh = sorted(set(m.deg)-old)
        assert len(fresh)==4+k and all(j==x for i,j in fresh)
        nxt = ranks(m)
        assert nxt[1]-rows[-1][1]==3+k
        rows.append(nxt)
    # Compare all 3^6 assignments on last new star, one spoke gauge-fixed.
    M = matrix(m.vertices,old)
    nodes = [i for i,j in fresh]
    A = M[:-1,:-1]+np.diag(np.isin(np.arange(x),nodes).astype(float))
    G = np.linalg.inv(A)[np.ix_(nodes,nodes)].real
    c = 1+len(nodes)
    from star import test_star
    K = c*np.eye(len(nodes))/len(nodes)-G
    direct_code = test_star(len(nodes),np.linalg.cholesky(K).conj().T)
    base = c-G.sum()
    import sympy as sp
    exact = sp.Matrix(A.real.astype(int)).inv().extract(nodes,nodes)
    den = int(sp.ilcm(*[v.q for v in exact]))
    W = [[int(v*den) for v in row] for row in exact.tolist()]
    weights = [(i,j,3*W[i][j]) for i in range(len(nodes)) for j in range(i)]
    exact_values = set()
    scores = {}
    for q in product(range(3),repeat=len(nodes)-1):
        b = np.array((0,)+q)
        u = np.exp(2j*np.pi*b/3)
        val = c-np.vdot(u,G@u).real
        formula = base+3*np.triu(G*(b[:,None]!=b[None,:]),1).sum()
        assert abs(val-formula)<1e-11
        exact_values.add(sum(v for i,j,v in weights if b[i]!=b[j]))
        scores[q] = val
        if len(scores)%63==1:
            L = M.copy()
            L[:-1,:-1] = A
            L[nodes,x] = -u
            L[x,nodes] = -u.conj()
            L[x,x] = c
            assert abs(np.linalg.slogdet(L)[1]-np.linalg.slogdet(A)[1]-np.log(val))<1e-11
    assert all(abs(v-scores[tuple((-i)%3 for i in q)])<1e-10 for q,v in scores.items())
    assert len(exact_values)==365
    levels = sorted(exact_values)
    gap = min(y-x for x,y in zip(levels,levels[1:]))/den
    w = np.array(list(scores.values()))
    assert np.argmin(w)==0 and (w<base+1.e-10).sum()==1
    p = 1/w
    p /= p.sum()
    H = float(-p@np.log(p))
    # Binary accept with probability normalized to one in the flat sector.
    accept = base/w
    def h(v):
        y = np.clip(v,1e-15,1-1e-15)
        return -y*np.log2(y)-(1-y)*np.log2(1-y)
    info = h(accept.mean())-h(accept).mean()
    margins = [np.bincount(np.array(list(scores))[:,j],weights=p) for j in range(6)]
    mu = max(abs(x@np.exp(2j*np.pi*np.arange(3)/3)) for x in margins)
    x = np.array(list(scores))
    sign = np.exp(2j*np.pi*x[:,0]/3)
    plus,minus = np.sqrt(p)*sign,np.sqrt(p)*sign.conj()
    assert np.allclose(abs(plus),abs(minus))
    overlap = abs(np.vdot(plus,minus))
    assert overlap<=mu+1e-13
    def transform(dist):
        return np.fft.fftn(dist.reshape((3,)*6)).ravel()
    characters = np.array(list(scores))
    spectrum = transform(p)
    direct = transform(w/w.sum())
    worst = []
    for weight in range(1,7):
        mask = np.count_nonzero(characters,axis=1)==weight
        worst.append(float(np.max(abs(spectrum[mask]))))
        if weight>=3:
            assert np.max(abs(direct[mask]))<1.e-12
    # Full seven-spoke neutral character includes missing gauge-fixing coefficient.
    neutral = np.c_[(-characters.sum(axis=1))%3,characters]
    assert np.all(neutral.sum(axis=1)%3==0)
    # A pair difference supplies at most two nonzero places.
    u = np.ones(6,int)
    assert (u.sum()%3)==0
    amplitude = np.exp(2j*np.pi*(characters@u)/3)
    assert abs(amplitude@(w/w.sum()))<1e-12
    overlap6 = float(abs(amplitude@p))
    # Uniform convergence bound for the reciprocal expansion
    ratio = float((w.max()-w.min())/(w.max()+w.min()))
    assert overlap6 < ratio**3*(1+ratio)/(1-ratio)
    return dict(direct_code=direct_code,all_six=overlap6,by_weight=worst,ratio=ratio,first_overlap=float(overlap),max_overlap=float(mu),gap=float(gap),single_shot_bits=float(info),ranks=rows,states=len(w),distinct_energies=len(set(w.round(10))),
                zero_probability=float(p[0]),entropy_trits=H/np.log(3),
                action_range=float(np.log(w.max()/base)))


if __name__=='__main__':
    print(test())
