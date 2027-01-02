"""Two opposite clock polarities: acoustic staggered mode, exact static comparator."""
import itertools,math,json
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import eigsh
from scipy.optimize import root
import sympy as sp

def exact_weights(L):
    n=L**3;ks=np.array(list(itertools.product(range(L),repeat=3)));lam=2*np.sum(1-np.cos(2*np.pi*ks/L),axis=1)
    lookup={tuple(k):i for i,k in enumerate(ks)}
    A=.2;B=.8;p=.5;c=n/(4*(n-1))
    out=[]
    for k in [(1,0,0),(1,1,0),(1,1,1)]:
        i=lookup[k];q=[j for j in range(1,n)if j!=i]
        qp=[lookup[tuple((np.array(k)-ks[j])%L)]for j in q]
        pair=lam[q]+lam[qp]
        one=2*B*B*p*p*c;two=B*B*c*c*len(q)/n;aux=A*B*(1-p*p)
        # finite-volume equal-time sum rule
        # variance in fixed-count state = diag, minus constant offdiag
        p2=(n-2)/(4*(n-1));exact=.4*(1-.4)-(A*A+2*A*B*p*p+B*B*p2*p2-.4**2)
        assert abs(one+two+aux-exact)<1e-12
        chi=2*(one/lam[i]+B*B*c*c/n*np.sum(1/pair))
        out.append(dict(k=k,single_energy=float(lam[i]),single_weight=one,pair_min=float(min(pair)),pair_weight=two,auxiliary_weight=aux,total_weight=exact,clock_sector_static_chi=float(chi)))
    return dict(L=L,sites=n,rows=out)

def spinwave():
    rows=[]
    # order (staggered y,z, uniform y,z); commutator symplectic form
    O=np.array([[0,0,0,1],[0,0,-1,0],[0,1,0,0],[-1,0,0,0]],float)
    for J,K,S in [(1.,.2,.5),(1.,1.,1.),(.7,3.,2.)]:
        for L in (8,16,32,64,128,256,512):
            for v in [(1,0,0),(1,1,0),(1,1,1)]:
                q=2*np.pi*np.array(v)/L;la=2*np.sum(1-np.cos(q));G=S*S*np.diag([J*la,J*la,J*la+2*K,J*la+2*K])
                e=np.linalg.eigvals(O@G/S);omega=S*np.sqrt(J*la*(J*la+2*K))
                assert np.max(abs(np.sort(e.imag)-np.array([-omega,-omega,omega,omega])))<1e-10
                cov=np.linalg.inv(G); assert abs(cov[0,0]*S*S*J*la-1)<1e-12
                rows.append(dict(J=J,K=K,S=S,L=L,direction=v,omega=float(omega),speed=float(omega/np.linalg.norm(q)),continuum_speed=float(S*np.sqrt(2*J*K)),staggered_chi=float(cov[0,0]),uniform_chi=float(cov[2,2])))
    return rows

def static():
    # normalized readiness at anti-aligned coherent spin angle theta.
    t=sp.symbols('t');N=1+sp.sin(t)+sp.sin(t)**2/2
    GR=(1+t/2)/(1-t/2)
    a=sp.series(N,t,0,7).removeO();b=sp.series(GR,t,0,7).removeO()
    assert a.coeff(t,2)==sp.Rational(1,2) and a.coeff(t,3)==-sp.Rational(1,6)
    assert b.coeff(t,3)==sp.Rational(1,4)
    rec=sp.series(N**-2,t,0,4).removeO();grspace=sp.expand((1-t/2)**4)
    assert rec.coeff(t,2)==2 and grspace.coeff(t,2)==sp.Rational(3,2)
    # Solve exact finite classical static chain including nonlinear exchange
    # and positive source. Endpoints pinned. The theta field is homogeneous
    # slope on each side because sine of every bond angle is conserved.
    rows=[]
    for L in (9,19,39):
        n=L-2;y=n//2
        def grad(x,e):
            a=np.r_[0.,x,0.]
            g=2*(np.sin(a[1:-1]-a[:-2])+np.sin(a[1:-1]-a[2:]))
            g[y]+=e*.4*np.cos(x[y])*(1+np.sin(x[y]));return g
        for eps in (.01,.03,.05):
            sol=root(lambda x:grad(x,eps),np.zeros(n),tol=1e-11)
            err=np.max(abs(grad(sol.x,eps)));assert err<1e-10
            a0=sol.x[y];a=np.r_[0.,sol.x,0.]
            exact=np.array([a0*min(i,L-1-i)/(L//2)for i in range(L)])
            assert np.max(abs(a-exact))<1e-10
            rows.append(dict(L=L,epsilon=eps,source_angle=a0,residual=err,harmonic_residual=float(np.max(abs(a-exact)))))
    return dict(lapse_series=str(sp.series(N,t,0,7)),schwarzschild_lapse_series=str(sp.series(GR,t,0,7)),reciprocal_space_series=str(rec),schwarzschild_space_series=str(grspace),finite_chain=rows)

def quantum(n,K,geom):
    # Spin-1/2 H = -J sum S_i.S_j within each layer + K sum S_A.S_B.
    N=2*n;states=list(itertools.combinations(range(N),n));ix={sum(1<<i for i in a):j for j,a in enumerate(states)}
    if geom=='cube':edges=[(i,i^(1<<a))for i in range(n)for a in range(3)if i<(i^(1<<a))]
    else:edges=[(i,(i+1)%n)for i in range(n)]
    e=[(i,j,-1.)for i,j in edges]+[(i+n,j+n,-1.)for i,j in edges]+[(i,i+n,K)for i in range(n)]
    r=[];c=[];v=[];z=np.empty((len(states),N),dtype=float)
    for x,j in ix.items():
        z[j]=[1. if x>>k&1 else -1. for k in range(N)]
        d=0.
        for a,b,w in e:
            d+=w*z[j,a]*z[j,b]/4
            if z[j,a]!=z[j,b]:r.append(j);c.append(ix[x^(1<<a)^(1<<b)]);v.append(w/2)
        r.append(j);c.append(j);v.append(d)
    H=coo_matrix((v,(r,c)),shape=(len(ix),len(ix))).tocsr()
    ev,V=eigsh(H,k=1,which='SA',tol=1e-11,v0=np.random.default_rng(17).normal(size=len(ix)));g=V[:,0];E=ev[0]
    mean=z.T@(g*g);assert np.max(abs(mean))<1e-8
    rung=float(np.mean((g*g)@(z[:,:n]*z[:,n:])))
    R=(1-rung)/4;f0=.2+.8*R
    if geom=='cube':phase=np.array([(-1.)**(i&1)for i in range(n)])
    else:phase=np.cos(2*np.pi*np.arange(n)/n)
    result=[]
    for p in (np.ones(n),phase):
        # spatial normalized real staggered probe, Krylov full spectral moments
        M=((z[:,:n]-z[:,n:])@p)*g/np.linalg.norm(p)
        M-=g*np.dot(g,M);w=np.dot(M,M)
        q=M/np.sqrt(w);alpha=[];beta=[];old=np.zeros_like(q);b=0.
        for _ in range(min(40,len(g)-1)):
            v=(H@q-E*q)-b*old;a=np.dot(q,v);v-=a*q;b=np.linalg.norm(v);alpha.append(a)
            if b<1e-11:break
            beta.append(b);old,q=q,v/b
        m=len(alpha);T=np.diag(alpha)+np.diag(beta[:m-1],1)+np.diag(beta[:m-1],-1)
        w0,U=np.linalg.eigh(T);wt=U[0]**2;ids=np.where(wt>1e-7)[0]
        result.append(dict(weight=float(w),first_visible_energy=float(w0[ids[0]]),first_visible_fraction=float(wt[ids[0]]),mean_energy=float(alpha[0])))
    return dict(n=n,geometry=geom,K=K,dimension=len(ix),energy=float(E),mean_z_residual=float(np.max(abs(mean))),rung_correlation=rung,opposite_readiness=R,selector_readiness=f0,probes=result)

def main():
    out=dict(independent_exact=[exact_weights(L)for L in (4,8,16,32)],harmonic_antialigned=spinwave(),static_geometry=static(),finite_quantum=[quantum(n,K,g)for n,g in ((4,'ring'),(6,'ring'),(8,'cube'))for K in (.2,1.,4.)],scope='Exact independent-clock spectrum; harmonic/large-spin ordered antialigned alternative and classical continuum/static comparator. Finite quantum controls do not establish spontaneous symmetry or physical gravity.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS finite spectral, acoustic antialigned and static third-order obstruction',len(out['harmonic_antialigned']),len(out['finite_quantum']))
if __name__=='__main__': main()
