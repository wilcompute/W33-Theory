#!/usr/bin/env python3
"""Exact Ward moments and compact Wilson cube controls; emits JSON."""
import itertools as it, json, math, numpy as np
from scipy.sparse import coo_matrix, diags, csr_matrix
from scipy.sparse.linalg import eigsh, cg, LinearOperator
from scipy.special import ive
from scipy.optimize import minimize_scalar
from fractions import Fraction

def cube():
    V=list(it.product(range(2), repeat=3))
    edges=[]
    for x in V:
        for a in range(3):
            if not x[a]:
                y=list(x); y[a]=1; edges.append((x,tuple(y)))
    C=[]
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3
        for side in range(2):
            x=[0]*3;x[a]=side
            p=[tuple(x)]
            x[u]=1;p.append(tuple(x));x[v]=1;p.append(tuple(x));x[u]=0;p.append(tuple(x));p.append(p[0])
            row=np.zeros(len(edges),dtype=int)
            for x,y in zip(p,p[1:]):
                if (x,y) in edges: row[edges.index((x,y))]+=1
                else: row[edges.index((y,x))]-=1
            C.append(row*(2*side-1))
    C=np.array(C);assert np.all(C.sum(axis=0)==0)
    D=np.array([[int(y==v)-int(x==v) for x,y in edges] for v in V])
    assert np.all(D@C.T==0)
    assert np.linalg.matrix_rank(C)==5
    return C
C=cube()
lam, modes=np.linalg.eigh(C.T@C)
fs=[modes[:,np.where(np.isclose(lam,k))[0][0]] for k in sorted(set(np.rint(lam[lam>0.1]).astype(int)))]
def space(R):
    # n_6=0, and face-coordinate spread <= R, permutation symmetric.
    n=np.indices((2*R+1,)*5,dtype=np.int16).reshape(5,-1).T-R
    n=n[(np.maximum(n.max(axis=1),0)-np.minimum(n.min(axis=1),0))<=R]
    N=len(n); E=n@C[:5]; Q=(E**2).sum(axis=1)/2
    b=2*R+1; p=b**np.arange(5); ids=(n+R)@p
    lookup=np.full(b**5,-1,dtype=int);lookup[ids]=np.arange(N)
    Ts=[]
    for step in np.concatenate([np.eye(5,dtype=int),-np.ones((1,5),dtype=int)]):
        q=n+step
        valid=np.flatnonzero(np.max(abs(q),axis=1)<=R)
        dest=lookup[(q[valid]+R)@p]
        src=valid[dest>=0];dest=dest[dest>=0]
        Ts.append(coo_matrix((np.ones(len(src)),(dest,src)),shape=(N,N)).tocsr())
    X=[(T+T.T)*.5 for T in Ts]; Y=[(T-T.T)*.5 for T in Ts] # i*sin
    Hmag=sum(X,csr_matrix((N,N)))
    return n,E,Q,X,Y,Hmag

def run(R,K):
    n,E,Q,X,Y,Hmag=space(R); N=len(Q)
    H=diags(Q)-K*Hmag
    v0=np.exp(-Q/(2*math.sqrt(K+1)));v0/=np.linalg.norm(v0)
    val,vec=eigsh(H,k=1,which='SA',tol=2e-12,v0=v0)
    e=float(val[0]); psi=vec[:,0]
    if np.sum(psi)<0:psi=-psi
    res=np.linalg.norm(H@psi-e*psi)
    cos=np.array([psi@(x@psi) for x in X])
    assert np.ptp(cos)<1e-8 # cubic symmetry
    A=H-diags(np.full(N,e))
    Lop=LinearOperator((N,N),matvec=lambda v:A@v+psi*(psi@v))
    results=[]
    for f in fs:
        g=C@f; lam=g@g
        Epsi=(E@f)*psi;Epsi-=psi*(psi@Epsi)
        # Y=i sin, [H,E]=-iK sin = -K Y? Direct residual check both sign.
        S=sum((gi*(yp@psi) for gi,yp in zip(g,Y)))/math.sqrt(lam)
        target=(A@Epsi)/(K*math.sqrt(lam))
        ward=min(np.linalg.norm(S-target),np.linalg.norm(S+target))
        assert ward<max(1e-8,res*10)
        # inverse frequency sum via electric f-sum, and independent resolvent
        m1=float(Epsi@(A@Epsi)); target1=K*.5*np.dot(g*g,cos)
        assert abs(m1-target1)<max(1e-7,res*30)
        S-=psi*(psi@S)
        Minv,info=cg(Lop,S,rtol=1e-10,atol=1e-12,maxiter=3000)
        assert info==0
        minv=float(S@Minv); exact=float(np.dot(g*g,cos)/(2*K*lam))
        assert abs(minv-exact)<1e-8
        Einv,info=cg(Lop,Epsi,rtol=1e-10,atol=1e-12,maxiter=3000);assert info==0
        chi=float(Epsi@Einv)
        helicity=1-2*chi
        assert -1e-8<=helicity<=1+1e-8
        # Rayleigh quotient of resolvent-weighted electric spectral measure.
        omega_rms=math.sqrt(m1/chi)
        # Electric m0 and moment variance of spectral frequency.
        m0=float(Epsi@Epsi); m2=float(np.dot(A@Epsi,A@Epsi))
        var=max(m2/m0-(m1/m0)**2,0)
        # physical spectral centroid, comparison to harmonic weak-coupling sqrt(K lambda).
        results.append(dict(lam=float(lam),cos=float(cos.mean()),ward_res=float(ward),
            inverse_sine=minv,exact_inverse_sine=exact,eff_helicity=float(helicity),
            omega_rms=omega_rms,harmonic=math.sqrt(K*lam),electric_mean=m1/m0,electric_sd=math.sqrt(var)))
    # Wrapped magnetic monopole charge on the closed oriented cube.
    # Midpoint Fourier-cell quadrature of the genuine finite-cutoff wavefunction.
    # The sharp minimum magnetic defect cost is 7-5cos(pi/5).
    defect_cost=7-5*math.cos(math.pi/5)
    monopoles=[]
    if R<=6:
        for M in [max(12,2*R+4),max(16,2*R+6)]:
            x=2*np.pi*(np.arange(M)+.5)/M-np.pi
            offset=x[0]
            coef=np.zeros((M,)*5,dtype=complex)
            np.add.at(coef,tuple((n%M).T),psi*np.exp(1j*offset*n.sum(axis=1)))
            dens=abs(np.fft.ifftn(coef)*M**5)**2
            assert abs(dens.mean()-1)<1e-10
            angles=x[:,None,None,None,None]+x[None,:,None,None,None]+x[None,None,:,None,None]+x[None,None,None,:,None]+x[None,None,None,None,:]
            m=np.floor((angles+np.pi)/(2*np.pi)).astype(int)
            prob=float(np.sum(dens[m!=0])/M**5)
            testcos=float(np.sum(dens*np.cos(angles))/M**5)
            assert abs(testcos-cos[-1])<1e-9
            upper=6*(1-float(cos.mean()))/defect_cost
            assert prob<=upper+1e-12
            monopoles.append(dict(grid=M,defect_prob=prob,upper=upper))
    return dict(R=R,K=K,N=N,E0=e,res=float(res),cases=results,monopoles=monopoles)

def bound(r):
    opt=minimize_scalar(lambda beta:-( (ive(1,beta)/ive(0,beta))**4-beta*(ive(1,beta)/ive(0,beta))/(8*r)),
        bounds=(1e-4,max(10,10*math.sqrt(r))),method='bounded')
    return dict(K_over_U=r,beta=float(opt.x),lower_cos=float(-opt.fun))

def defect_theory():
    # All cube spanning-tree complements: first-five face rows determinant ±1.
    # 384 spanning trees of the cube's graph; all other minors are zero.
    ds=[]
    for inds in it.combinations(range(12),5):
        ds.append(int(round(np.linalg.det(C[:5,inds]))))
    assert set(ds)=={-1,0,1} and sum(d!=0 for d in ds)==384
    # Irwin-Hall law for sum of 5 U(0,1).
    def F(m):
        if m<0:return Fraction(0)
        if m>5:return Fraction(1)
        return sum(Fraction((-1)**j*math.comb(5,j)*(m-j)**5,math.factorial(5)) for j in range(m+1))
    haar={str(q):str(F(q+3)-F(q+2)) for q in range(-2,3)}
    assert Fraction(1)-Fraction(haar['0'])==Fraction(9,20)
    defect_cost=7-5*math.cos(math.pi/5)
    dps=[]
    for M in [5,10,20,30,60,100]:
        dp=np.full(2*M+1,np.inf);dp[0]=0
        cost=1-np.cos(np.pi*np.arange(M+1)/M)
        for step in range(6):
            x=np.full_like(dp,np.inf)
            for j in range(M+1):
                x[j:]=np.minimum(x[j:],dp[:len(dp)-j]+cost[j])
            dp=x
        assert abs(dp[-1]-defect_cost)<1e-12
        dps.append(dict(grid=M,min_cost=float(dp[-1])))
    # Conditional Haar density floor delta on each link, computed in the log domain.
    # exp(-2t K d) times one-link heat kernel min/max controls Psi ratio.
    lower=[]
    for r in [1,2,5,10,20,50,100,1000]:
        d=4; t=math.pi/(2*math.sqrt(r*d)); a=math.exp(-2*math.pi**2/t)
        logdelta=-4*t*r*d-math.pi**2/t+2*(math.log1p(-a)-math.log1p(a))
        logp=math.log(9/20)+5*logdelta
        lower.append(dict(K_over_U=r,t_for_U1=t,log_density_floor=logdelta,
                          log_cube_defect_floor=logp,log10_cube_defect_floor=logp/math.log(10),
                          upper_defect_from_von_mises=min(1,6*(1-bound(r)['lower_cos'])/defect_cost)))
    return dict(cotree_unimodular_minors=384,haar_charge_distribution=haar,
                sharp_defect_cost=defect_cost,defect_cost_mesh_checks=dps,periodic_bounds=lower)

if __name__=='__main__':
    rows=[run(R,K) for R,K in [(2,.1),(3,.1),(3,1),(4,1),(3,10),(4,10),(5,10),(6,10),(4,30),(5,30),(6,30),(5,100)]]
    print(json.dumps(dict(C=C.tolist(),cube_nonzero_curl_eigenvalues=lam[lam>0.1].tolist(),cases=rows,
                        periodic_von_mises_bounds=[bound(r) for r in [1,2,5,10,20,50,100,1000]],defect_theory=defect_theory()),indent=2))
