"""Finite qutrit Gauss vacuum, transverse electric structure and strip tests."""
import itertools, json, math
import numpy as np

def single():
    e=np.array(list(itertools.product((-1,0,1),repeat=4)),int)
    B=np.array([[-1,0,0,1],[1,-1,0,0],[0,1,-1,0],[0,0,1,-1]])
    g=e@B.T
    valid=np.flatnonzero(np.max(abs(g),axis=1)==0)
    assert len(valid)==3
    v=np.zeros(81);v[valid]=1/np.sqrt(3)
    H=np.eye(81)-np.outer(v,v)
    for i in range(4):
        assert np.linalg.norm(g[:,i,None]*H-H*g[None,:,i])<1e-12
    z=e[:,0]*v
    assert np.linalg.norm(H@z-z)<1e-12
    assert abs(z@z-2/3)<1e-12
    return dict(full_dimension=81,gauss_dimension=3,pole_gap=1.,link_variance=float(z@z))
def loops(L):
    # periodic cubic oriented edges indexed by source (x,y,z), axis.
    pts=list(itertools.product(range(L),repeat=3)); index={p:i for i,p in enumerate(pts)}
    def shift(p,d):
        a=list(p);a[d]=(a[d]+1)%L;return tuple(a)
    def eidx(p,d): return 3*index[p]+d
    cols=[]
    for x in range(0,L,2):
        for y in range(L):
            for z in range(0,L,2):
                p=(x,y,z); a=shift(p,0);b=shift(p,2)
                cols.append([(p,0,1),(a,2,1),(b,0,-1),(p,2,-1)])
    seen=set(); dc=0
    for col in cols:
        div={}
        for p,d,s in col:
            pp=shift(p,d)
            div[p]=div.get(p,0)-s;div[pp]=div.get(pp,0)+s
            j=eidx(p,d);assert j not in seen;seen.add(j);dc+=1
        assert not any(div.values())
    # exact structure from sums per independent quantum loop, no sampling.
    k=2*np.pi*np.arange(L)/L
    S=[]
    for q in k:
        w=np.array([sum(s*np.exp(1j*q*p[0]) for p,d,s in c if d==2) for c in cols])
        S.append(float((2/3)*np.vdot(w,w).real/L**3))
    assert np.max(np.abs(S-4*np.sin(k/2)**2/6))<1e-12
    # direct strip probe: average over all origins to restore one-site translation.
    rows=[]
    for R in range(1,L):
        direct=np.mean([sum((2/3)*sum(s for p,d,s in c if d==2 and (p[0]-o)%L<R)**2 for c in cols)/L**2 for o in range(L)])
        weights=np.array([abs(sum(np.exp(1j*q*j) for j in range(R)))**2 for q in k])
        fourier=np.dot(S,weights)/L
        assert abs(direct-fourier)<1e-12 and abs(direct-1/3)<1e-12
        rows.append(dict(width=R,variance=float(direct)))
    return dict(L=L,links=3*L**3,independent_loops=len(cols),gauss_checks=dc,strip=rows)
def strip(L,R):
    k=2*np.pi*np.arange(1,L)/L
    weights=(np.sin(R*k/2)/np.sin(k/2))**2
    maxwell=float(np.dot(np.abs(np.sin(k/2)),weights)/L)
    rk=float(np.sum(weights)/L)
    circuit=float(np.dot((2/3)*np.sin(k/2)**2,weights)/L)
    exact_inf=(2/np.pi)*sum(1/(2*j-1) for j in range(1,R+1))
    assert abs(rk-R*(1-R/L))<1e-9 and abs(circuit-1/3)<1e-12
    return dict(L=L,R=R,maxwell=maxwell,maxwell_infinite=exact_inf,rk=rk,circuit=circuit)
def main():
    out=dict(single_plaquette=single(),cubic_controls=[loops(L) for L in [2,4,6,8]],strip_scaling=[strip(L,R) for L in [32,64,128,256,512,1024,2048] for R in [1,L//8,L//4,L//2]])
    # Exact one-dimensional Fourier coefficients of Maxwell comparator A=1/2.
    # Verify covariance formula independently through numerical Fourier trapezoid.
    k=2*np.pi*np.arange(65536)/65536;s=np.abs(np.sin(k/2))
    res=max(abs(np.mean(s*np.cos(k*r))-(-2/(np.pi*(4*r*r-1)))) for r in range(51))
    assert res<1e-8
    out["maxwell_covariance_fourier_checks"]=51
    out["maxwell_covariance_trapezoid_residual"]=float(res)
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
