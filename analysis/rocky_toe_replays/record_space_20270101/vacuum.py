"""Charged metrics, a nonholomorphic mediator and a soft threshold diagnostic."""
import numpy as np,json,itertools as it
from pathlib import Path
from fractions import Fraction
p=Path(__file__).resolve().parent
src=p.parent/'equal_cost_links_20270101/matter'
read=lambda f:json.loads((src/(f+'.json')).read_text())
d=read('exact')
rows={tuple(tuple(x) for x in t):float(Fraction(v)) for t,v in zip(d['triples'],d['modular'][0]['values'])}
dims=[4,3,3,4,4]
def Y(a,b):
    c=(-a-b)%5
    return np.array([[[rows.get(tuple(sorted(((a,i),(b,j),(c,k)))),0.) for k in range(dims[c])]for j in range(dims[b])]for i in range(dims[a])])
def vec(x):return np.array([float(Fraction(z)) for z in x])
h0,h1,h2=[vec(i['h']) for i in read('split')]
Y0=Y(0,0)
proj=np.linalg.solve(Y0[0],np.einsum('i,ijk->jk',h0,Y0))
ell=proj[0]
assert np.allclose(proj,np.outer(h0,ell))
def half(G):
    w,Q=np.linalg.eigh(G)
    assert min(w)>0
    return (Q*w**-.5)@Q.conj().T
def norm(x,G):return np.sqrt(np.vdot(x,G@x).real)
def act(x,A):return np.einsum('i,ijk->jk',x,A)
def test(G,x):
    n=5-x
    B=list(map(half,G))
    # Riesz-dual neutral direction with the isolated component subtracted.
    y=np.linalg.solve(G[0],ell)
    y/=ell@y
    dest=y-h0
    assert abs(ell@dest)<1e-8
    S=np.eye(4)[1]/norm(np.eye(4)[1],G[0])
    r=vec(read('radical')['radicals'][str(n)])
    r=r/norm(r,G[n])
    z=np.linalg.solve(B[n],r)
    def sv(v):
        a=(-2*x)%5
        M=B[a].T@act(v,Y(0,a))@B[-a]/norm(h0,G[0])
        w=np.linalg.svd(M,compute_uv=False)
        return (w/w[0]).tolist()
    ups=[sv(v) for v in (h1,h1+h2,dest)]
    assert ups[0][1]<1e-8 and min(ups[2])>1e-9
    D=act(dest,Y(0,n))
    assert np.linalg.matrix_rank(D)==3 and np.linalg.norm(r@D)<1e-7
    def m(t,v,b):
        return B[b].T@act(v,Y(t,b))@B[(-t-b)%5]
    def blocks(u,eta):
        N=B[n]@u
        J=np.eye(4)+eta*np.outer(dest,ell)
        weak=np.c_[m(0,S,0),B[0].T@J.T@act(N,Y(n,0))@B[-n]]
        col=np.c_[m(0,S,n),m(n,N,n)]
        return weak,col
    # A positive penalty on the isolated Higgs row selects the radical.
    gate=B[n].T@D@B[-n]
    gaps=np.linalg.svd(gate,compute_uv=False)
    assert np.linalg.norm(z@gate)/gaps[0]<1e-9
    # One-loop test. Paired scalar/fermion, positive universal soft shift.
    # Normalize the two blocks by the same fixed reference.
    ref=max(np.linalg.norm(t,2) for t in blocks(z,0))
    # Auxiliary heavy pair at fixed moduli. Eliminate the shifted linear constraint.
    source=rng.normal(size=4)+1j*rng.normal(size=4)
    y=ell@source
    shifted= act(source+dest*y,Y(0,n))
    assert np.allclose(shifted,act(source,Y(0,n))+y*D)
    def diagnostic(eta):
        def potential(u):
            H,C=blocks(u/np.linalg.norm(u),eta)
            w=np.concatenate([np.repeat(np.linalg.svd(t/ref,compute_uv=False)**2,mul) for t,mul in [(H,2),(C,3)]])
            f=lambda l:l*l*(np.log(l+1e-300)-1.5)
            return float((f(w+.1)-f(w)).sum())
        def gradient(e):
            return np.array([sum(a*(potential(z+e*a*v)-potential(z-e*a*v))/(2*e) for a in [1,1j]) for v in np.eye(4)])
        g=gradient(.0001)
        assert np.linalg.norm(g-gradient(.00005))<1.e-5*(1+np.linalg.norm(g))
        step=min(.01,np.linalg.norm(g)/100)
        return [potential(z),float(np.linalg.norm(g)),potential(z-step*g/np.linalg.norm(g))]
    return dict(x=x,up=ups,gate_min=float(gaps[-1]/gaps[0]),norm_ratio=float(norm(dest,G[0])/norm(h0,G[0])),loop=[diagnostic(eta) for eta in (0,1)])
data=json.loads((p/'metric3.json').read_text())
rng=np.random.default_rng(16)
out=[]
for n,u,part in it.product([7,9,11],[0,1],['train','held']):
    G=[np.array(r[part],complex) for r in data if (r['n'],r['measure'])==(n,u)]
    for x in [1,2]:
        a=test(G,x)
        if n==11 and part=='held': print(u,a)
        out.append(dict(n=n,measure=u,part=part,**a))
(p/'vacuum.json').write_text(json.dumps(out,indent=1)+'\n')
