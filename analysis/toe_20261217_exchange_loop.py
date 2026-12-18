"""Grid exchange, shell Green function, homogeneous path gravity and force diagnostics."""
import json
from pathlib import Path
import numpy as np
import sympy as s
from scipy.optimize import brentq
from scipy.linalg import expm

def read(name):return json.loads(Path(__file__).with_name(name).read_text())

def run():
    code=read('toe_20261217_holocycle.json')['stats']['phase_gate']
    masks=code['triads']
    def phase(v):return sum((u&v)==u for u in code['monomials'])%2
    A=np.array([[phase(x^y) for x in masks.values()] for y in masks.values()])
    g=read('toe_20261217_cubic_oscillator.json')['grids']
    C=read('toe_20261217_triad_fibers.json')['triad_to_grid']
    B=np.array([[len(set(h)&set(g[C[i][0]]))%2 for h in g] for i in masks])
    I=np.eye(40,dtype=int)
    L=12*I-A
    assert np.array_equal(B@B.T,6*L-48*I+12)
    T=np.array([[int(j in C[i]) for j in range(120)] for i in masks])
    assert np.array_equal(T@T.T,3*I) and np.array_equal(B,A@T)
    H=np.block([[np.zeros_like(A),B],[B.T,np.zeros((120,120))]])
    Q=H/np.sqrt(12)
    q,counts=np.unique(np.rint(np.linalg.eigvalsh(Q)).astype(int),return_counts=True)
    assert np.allclose(np.linalg.eigvalsh(Q),np.repeat(q,counts))
    assert np.array_equal(H@H@(H@H-12*np.eye(160,dtype=int))@(H@H-48*np.eye(160,dtype=int))@
                          (H@H-432*np.eye(160,dtype=int)),np.zeros_like(H))
    P2=(A+4*I-16*np.ones_like(A)/40)/6
    reflection=np.eye(160)-2*sparse_block(P2,T.T@P2@T/3)
    assert np.allclose(expm(1j*np.pi*Q),reflection)
    from scipy.sparse.csgraph import shortest_path
    dist=shortest_path(H,directed=False,unweighted=True)
    assert np.max(dist)==3
    for j in range(4):
        assert np.array_equal(np.linalg.matrix_power(H,j)[dist==j]>0,np.ones(np.sum(dist==j),bool))
    # Simple random walk with unit mean holding time
    deg=H.sum(1)
    W=H/np.sqrt(deg[:,None]*deg)
    lam=np.linalg.eigvalsh(np.eye(160)-W)
    lam[0]=0
    def dimension(t):
        v=np.exp(-lam*t)
        return 2*t*(lam@v)/v.sum()
    from scipy.optimize import minimize_scalar
    tmax=minimize_scalar(lambda t:-dimension(t),bounds=(0,100),method='bounded').x
    # Translation-invariant lifts using signed voltages on cycles
    # Tree gauge removes V-1 shifts. Hessian of lowest normalized band = 2/volume times cycle Gram.
    from scipy.sparse.csgraph import minimum_spanning_tree
    tree=minimum_spanning_tree(H).toarray()
    edges=np.argwhere(np.triu(H))
    chord=[k for k,(i,j) in enumerate(edges) if not tree[i,j] and not tree[j,i]]
    D=np.eye(160)[edges[:,0]]-np.eye(160)[edges[:,1]]
    assert len(chord)==1281
    # Select four distinct chords and project onto the divergence-free space.
    Z=np.zeros((len(edges),4))
    Z[chord[:4]]=np.eye(4)
    R=Z-D@np.linalg.lstsq(D,Z,rcond=None)[0]
    assert np.allclose(D.T@R,0)
    metric=R.T@R/len(edges)
    assert np.linalg.eigvalsh(metric).min()>0
    v=np.array([1.,-2.,3.,1.])
    def band(h):
        M=W.astype(complex)
        i,j=edges.T
        M[i,j]*=np.exp(1j*h*(Z@v))
        M[j,i]=M[i,j].conj()
        return np.linalg.eigvalsh(np.eye(160)-M)[0]
    fd=2*band(.001)/1e-6
    assert abs(fd-v@metric@v)<1e-6
    # Rank obstruction from the original E6 root permutations (no group identification needed).
    lines=read('toe_20261217_cubic_oscillator.json')['lines']
    gens=[]
    for root in read('toe_20261217_phase_flats.json')['roots']:
        perm=list(range(27))
        for code in root:
            i,j=divmod(code,27)
            perm[i],perm[j]=perm[j],perm[i]
        lp=[lines.index(sorted(perm[v] for v in t)) for t in lines]
        gp=[list(map(sorted,g)).index(sorted(lp[v] for v in grid)) for grid in g]
        ap=[list(masks).index(next(k for k in C if sorted(C[k])==sorted(gp[v] for v in C[m]))) for m in masks]
        gens.append(np.r_[ap,40+np.array(gp)])
        k=gens[-1]
        assert np.array_equal(k[k],np.arange(160)) and np.array_equal(H[np.ix_(k,k)],H)
    rng=np.random.default_rng(17)
    orbit={(0,int(np.flatnonzero(H[0])[0]))}
    used=[]
    for trial in range(1000):
        p=np.arange(160)
        word=rng.integers(len(gens),size=8)
        for j in word:p=gens[j][p]
        if np.array_equal(p,np.arange(160)) or not np.array_equal(p[p[p[p[p]]]],np.arange(160)):continue
        assert np.array_equal(H[np.ix_(p,p)],H)
        used.append((word.tolist(),p))
        prev=0
        while prev!=len(orbit):
            prev=len(orbit)
            orbit.update({(int(m[i]),int(m[j])) for _,m in used for i,j in orbit})
        if len(orbit)==1440:break
    print('orbit',len(orbit),len(used))
    assert len(orbit)==1440
    # If p is conjugate to p^2 even a 3D real representation kills it.
    conjugators=[]
    for _,p in used:
        queue=[(p,[])]
        seen={p.tobytes()}
        for h,path in queue:
            if np.array_equal(h,p[p]):
                conjugators.append(path)
                break
            for j,k in enumerate(gens):
                conj=k[h[k]]
                if conj.tobytes() not in seen:
                    seen.add(conj.tobytes())
                    queue.append((conj,path+[j]))
    assert len(conjugators)==len(used)
    # Isotropic example breaking that symmetry: three edge-disjoint square circulations.
    vol=np.zeros((len(edges),3))
    squares=[]
    for j,key in enumerate(masks):
        if j==3:break
        c,d=[40+v for v in C[key][:2]]
        a,b=np.flatnonzero(A[j])[:2]
        squares.append(list(map(int,[a,c,b,d])))
        for pair,sign in [((a,c),1),((b,c),-1),((b,d),1),((a,d),-1)]:
            vol[np.flatnonzero(np.all(edges==pair,axis=1))[0],j]=sign
    assert not np.any(D.T@vol) and np.array_equal(vol.T@vol,4*np.eye(3))
    return dict(conjugators=conjugators,squares=squares,words=[w for w,_ in used],charge=dict(zip(map(str,q),map(int,counts))),diameter=int(dist.max()),
                shells=np.bincount(dist[0].astype(int)).tolist(),peak_dimension=dimension(tmax),
                peak_time=tmax,cycle_rank=len(chord),chords=edges[chord[:4]].tolist(),
                metric=metric.tolist(),fd=fd,analytic=v@metric@v,loop=loop())

def sparse_block(a,b):
    from scipy.linalg import block_diag
    return block_diag(a,b)

def loop():
    from scipy.special import zeta
    # Real bosonic components on R^4 x S^1. Finite winding contribution only.
    c=3/(64*np.pi**6)
    n=np.arange(1.,4097)
    def pot(x,j=0):
        return -c*sum(m*q**j*np.sum(np.cos(n*q*x+j*np.pi/2)/n**(5-j))
                      for q,m in [(0,80),(1,48),(2,30),(6,2)])
    v0=-160*c*zeta(5)
    vpi=-67*c*zeta(5)
    curv=156*c*zeta(3)
    assert np.allclose([pot(0),pot(np.pi),pot(np.pi,2)],[v0,vpi,curv],rtol=1e-7,atol=1e-15)
    grid=np.linspace(0,np.pi,129)
    saddles=[brentq(lambda x:pot(x,1),a,b) for a,b in zip(grid,grid[1:]) if pot(a,1)*pot(b,1)<0]
    saddles=[t for t in saddles if 1e-7<t<np.pi-1e-7]
    h0=67.4/3.08567758149e19*6.582119569e-16
    rho=3*.685*(2.435e27*h0)**2
    energy=(rho/(vpi-v0))**.25
    length=.1973269804/energy
    # Dimensional Vainshtein estimate r_V^3 = r_s lambda^2 for a uniform body
    ratio=(8*np.pi*6.67430e-11*20000*(length*1e-6)**2/(3*299792458**2))**(1/3)
    return dict(V0=v0,Vpi=vpi,delta=vpi-v0,curvature=curv,
                extrema=[[x,pot(x),pot(x,2)] for x in saddles],
                rho_eV4=rho,conditional_meV=1000*energy,conditional_um=length,
                short_um=length*np.sqrt(10)/4,screening_ratio=ratio,
                KK_ratio_squared=1.6)

if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
