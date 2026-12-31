"""Partial fermionic cancellation, exact winding zero modes, chiral spectral repair."""
import json, math
import numpy as np
from scipy.sparse import diags,eye,kron,csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.special import kv, gamma
from scipy.integrate import quad
S1=np.array([[0,1],[1,0]],complex)
S2=np.array([[0,-1j],[1j,0]],complex)
S3=np.diag([1.,-1.])
I2=np.eye(2)
Gam=[np.kron(S1,S1),np.kron(S1,S2),np.kron(S1,S3),np.kron(S2,I2)]
C=np.kron(S3,I2)
for i,g in enumerate(Gam):
    for j,h in enumerate(Gam):
        assert np.max(abs(g@h+h@g-(2*np.eye(4) if i==j else 0)))<1e-15
    assert np.max(abs(g@C+C@g))<1e-15

def local_operators(N,maxdeg=6,frequency=1.):
    # compute polynomial powers before projection into N oscillator levels
    L=N+maxdeg+2
    a=diags(np.sqrt(np.arange(1,L)),1,shape=(L,L),format='csr')
    X=(a+a.T)/np.sqrt(2*frequency); P=(a-a.T)*(-1j*np.sqrt(frequency/2))
    powers=[eye(L,format='csr')]
    for d in range(maxdeg):powers.append(powers[-1]@X)
    xp=[M.tocsr()[:N,:N] for M in powers]
    p2=(P@P).real.tocsr()[:N,:N]
    X2d=kron(xp[1],xp[0],format='csr');Y2d=kron(xp[0],xp[1],format='csr')
    P2=kron(p2,xp[0],format='csr')+kron(xp[0],p2,format='csr')
    return xp,X2d,Y2d,P2

def partial(N,lam):
    xp,X,Y,P2=local_operators(N,4)
    H=.5*P2+kron(xp[2],xp[2],format='csr')
    S=kron(S1,X,format='csr')-kron(S2,Y,format='csr')
    H=kron(I2,H,format='csr')+lam/np.sqrt(2)*S
    # U_x=P_x sigma2; project onto either eigenvalue, U_y pairs exact opposite sectors.
    cols=np.arange(N*N); xp_sign=(-1)**(cols//N)
    vals=[]
    for sgn in [1,-1]:
        P=csr_matrix((np.r_[np.full(N*N,1/np.sqrt(2),complex),1j*sgn*xp_sign/np.sqrt(2)],(np.r_[cols,N*N+cols],np.r_[cols,cols])),shape=(2*N*N,N*N))
        B=P.getH()@H@P
        e=np.sort(eigsh(B,k=3,which='SA',return_eigenvectors=False,tol=1e-10,maxiter=20000,ncv=48,v0=np.random.default_rng(301).normal(size=B.shape[0])+1j*np.random.default_rng(302).normal(size=B.shape[0])))
        vals.append(e)
    assert abs(vals[0][0]-vals[1][0])<1e-7
    return dict(N=N,lambda_=lam,sector_plus=vals[0].tolist(),sector_minus=vals[1].tolist(),ground_pair=float(vals[0][0]),first_distinct_gap=float(vals[0][1]-vals[0][0]))
def trial_bounds():
    c=np.pi**2/2+1/16
    # f_R mean x=1.5R, and exact g=1 spin penalty difference (eps/√2)*1.5R
    rows=[]
    for eps in [.1,.03,.01,.003,.001]:
        a=1.5*eps/np.sqrt(2);R=(2*c/a)**(1/3)
        upper=c/R**2+a*R
        rows.append(dict(epsilon=eps,R=R,upper=upper,scaled=upper/eps**(2/3)))
    unstable=[]
    eps=.1
    for R in [5,10,30,90,270]:
        upper=c/R**2-1.5*eps/np.sqrt(2)*R
        unstable.append(dict(R=R,upper=upper))
    assert unstable[-1]['upper']<0
    return dict(subcritical=rows,supercritical=unstable)

def bessel_zero(n,l,g=1.):
    c=n/(n+1);nu=(n-l)/(n+1);A=l/(n+1);B=(n-1-l)/(n+1)
    rhos=np.geomspace(1e-5,20,101)
    def val(rho):
        f=rho**c*kv(nu,rho);h=rho**c*kv(1-nu,rho)
        # independent derivative via generic Bessel recursion
        df=c/rho*f-.5*rho**c*(kv(nu-1,rho)+kv(nu+1,rho))
        dh=c/rho*h-.5*rho**c*(kv(-nu,rho)+kv(2-nu,rho))
        return f,h,df,dh
    f,h,df,dh=val(rhos)
    residual=float(max(np.max(abs(df-A/rhos*f+h)/(abs(f)+abs(h)+abs(df)+1e-30)),
                       np.max(abs(dh-B/rhos*h+f)/(abs(f)+abs(h)+abs(dh)+1e-30))))
    assert residual<2e-10
    # radial measure r dr = ((n+1)/g)^(2/(n+1))/(n+1)*rho^(2/(n+1)-1)d rho
    factor=((n+1)/g)**(2/(n+1))/(n+1)
    norm=2*np.pi*factor*quad(lambda rho:(rho**(2*c)*(kv(nu,rho)**2+kv(1-nu,rho)**2))*rho**(2/(n+1)-1),0,np.inf,epsabs=1e-9)[0]
    assert norm>0
    # closed form integral int rho Kν² = πν/(2sin πν)
    norm_exact=2*np.pi*factor*(np.pi/(2*np.sin(np.pi*nu)))
    assert abs(norm/norm_exact-1)<1e-8
    return dict(n=n,l=l,nu=nu,angular_m=l-n+1,max_residual=residual,norm=norm,norm_exact=norm_exact)
def spectral(N,n,t=1.,g=1.):
    # Q= Gamma1 p_x+Gamma2 p_y+Gamma3*g Re(z^n)+Gamma4*g*t Im(z^n)
    xp,X,Y,P2=local_operators(N,2*n,frequency=1.6)
    from math import comb
    def poly(m,real):
        M=csr_matrix((N*N,N*N),dtype=float)
        for j in range(m+1):
            z=1j**j;coef=comb(m,j)*(z.real if real else z.imag)
            if coef:M=M+coef*kron(xp[m-j],xp[j],format='csr')
        return M
    # compute squared potential *before* projection: exact polynomial coefficients
    w1sq=csr_matrix((N*N,N*N),dtype=float);w2sq=w1sq.copy()
    for i in range(n+1):
        for j in range(n+1):
            ci=comb(n,i)*1j**i;cj=comb(n,j)*1j**j
            R=kron(xp[2*n-i-j],xp[i+j],format='csr')
            if ci.real*cj.real:w1sq+=ci.real*cj.real*R
            if ci.imag*cj.imag:w2sq+=ci.imag*cj.imag*R
    scalar=.5*(P2+g*g*(w1sq+t*t*w2sq))
    der=[[g*n*poly(n-1,True),g*t*n*poly(n-1,False)],
         [-g*n*poly(n-1,False),g*t*n*poly(n-1,True)]]
    out=[]
    for c,idx in [(1,[0,1]),(-1,[2,3])]:
        H=kron(I2,scalar,format='csr').astype(complex)
        for i in range(2):
            for a in range(2):
                M=(-.5j*Gam[i]@Gam[a+2])[np.ix_(idx,idx)]
                H+=kron(M,der[i][a],format='csr')
        assert (H-H.getH()).nnz==0 or np.max(abs((H-H.getH()).data))<1e-10
        vals=np.sort(eigsh(H,k=min(n+3,8),sigma=-.05,which='LM',return_eigenvectors=False,tol=1e-10,maxiter=40000,ncv=48,v0=np.random.default_rng(303).normal(size=H.shape[0])+1j*np.random.default_rng(304).normal(size=H.shape[0])))
        assert vals[0]>-1e-6
        out.append(dict(chirality=c,energies=vals.tolist()))
    return dict(N=N,n=n,t=t,g=g,sectors=out)

def projected_controls(n=3,g=1.):
    # Bessel-product integral ∫rho^(u-1) K_a K_b, via exact Gamma identity.
    def B(u,a,b):
        return 2**(u-3)*gamma((u+a+b)/2)*gamma((u+a-b)/2)*gamma((u-a+b)/2)*gamma((u-a-b)/2)/gamma(u)
    p=(n+1)/g;c=n/(n+1)
    nus=np.array([(n-l)/(n+1) for l in range(n)])
    norms=np.array([2*np.pi*p**(2/(n+1))/(n+1)*(B(2,v,v)+B(2,1-v,1-v)) for v in nus])
    R=np.array([2*np.pi*p**(4/(n+1))/(n+1)*(B(2+2/(n+1),v,v)+B(2+2/(n+1),1-v,1-v))/norms[l] for l,v in enumerate(nus)])
    z=np.zeros((n,n))
    for i in range(n-1):
        v,u=nus[i],nus[i+1]
        z[i+1,i]=2*np.pi*p**(3/(n+1))/(n+1)*(B(2+1/(n+1),v,u)+B(2+1/(n+1),1-v,1-u))/np.sqrt(norms[i]*norms[i+1])
    assert abs(z[1,0]-z[2,1])<1e-13 and z[1,0]>0
    assert abs(R[0]-R[-1])<1e-13 and abs(R[1]-R[0])>.01
    X=(z+z.T)/2;Y=(z-z.T)/(2j)
    # normalized spin generators and quadrupole
    Jx=X*np.sqrt(2)/z[1,0];Jy=Y*np.sqrt(2)/z[1,0]
    Jz=(Jx@Jy-Jy@Jx)/1j
    assert np.max(abs(Jy@Jz-Jz@Jy-1j*Jx))<1e-12
    assert np.max(abs(Jz@Jx-Jx@Jz-1j*Jy))<1e-12
    # Exact algebra argument in report; numerical rank closure as independent check.
    initial=[1j*Jx,1j*Jy,1j*np.diag(R-R.mean())];basis=[]
    def add(M):
        v=np.r_[M.real.ravel(),M.imag.ravel()]
        for a in basis:
            v-=np.dot(v,a)*a
        d=np.linalg.norm(v)
        if d>1e-8:
            basis.append(v/d);return True
        return False
    for M in initial:add(M)
    def unpack(v):return (v[:9]+1j*v[9:]).reshape(3,3)
    k=0
    while k<len(basis):
        A=unpack(basis[k]);k+=1
        for b in basis[:]:
            B=unpack(b);add(A@B-B@A)
    assert len(basis)==8
    return dict(z=z.tolist(),r2=R.tolist(),spin_commutator_residual=float(np.max(abs(Jx@Jy-Jy@Jx-1j*Jz))),lie_rank=len(basis))

def run():
    partials=[partial(N,l) for N in [16,26] for l in [0.,.5,.8,.95,1.,1.1]]
    bessel=[bessel_zero(n,l) for n in range(1,7) for l in range(n)]
    spectra=[spectral(N,n) for n in [1,2,3] for N in [12,18]]
    spectra += [spectral(18,2,t) for t in [.25,.5,2.]] + [spectral(28,3)]
    return dict(partial=partials,trial_bounds=trial_bounds(),bessel=bessel,spectra=spectra,projected_controls=projected_controls())
if __name__=='__main__':print(json.dumps(run(),indent=2))
