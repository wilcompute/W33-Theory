import numpy as np,json
from scipy.linalg import solve_continuous_lyapunov
from scipy.special import gammaln
from pathlib import Path

def mode(lam,s=1,g=.7,v=1.3,r=.2,a=.5,u=None,b=1.):
    w=v*np.sqrt(lam);u=w if u is None else u
    Gamma=g*lam**b*u
    F=np.array([[-Gamma,1],[-w*w,-Gamma]])
    Dp=r*a*a*lam**s
    D=np.diag([g*lam**b,g*lam**b*u*u+Dp])
    V=solve_continuous_lyapunov(F,-D)
    energy=.5*(w*w*V[0,0]+V[1,1]);occ=energy/w-.5
    exact=(w/u+u/w-2)/4+Dp/(4*Gamma*w)
    assert abs(occ-exact)<1e-7*max(1,exact)
    assert np.linalg.det(V)>=.25-1e-7
    chi=lam/(w*w+Gamma*Gamma)
    return dict(lambda_=lam,s=s,b=b,omega=w,width=Gamma,relative_width=Gamma/w,chi_B=chi,occupation=float(occ),exact_occ=exact,purity_cov=float(1/(2*np.sqrt(np.linalg.det(V)))))
def kernel(L):
    k=2*np.pi*np.arange(L)/L
    lam=4*(np.sin(k[:,None,None]/2)**2+np.sin(k[None,:,None]/2)**2+np.sin(k[None,None,:]/2)**2)
    K=np.fft.ifftn(np.sqrt(lam)).real
    assert abs(K.sum())<1e-11
    z=K.copy();z[0,0,0]=0
    assert z.max()<1e-10
    l1=np.abs(K).sum();assert l1<=2*np.sqrt(6)+1e-8
    a=np.minimum(np.arange(L),L-np.arange(L))
    dist=np.sqrt(a[:,None,None]**2+a[None,:,None]**2+a[None,None,:]**2)
    def cut(R):
        mask=(dist>0)&(dist<=R)
        W=np.where(mask,-K,0)
        symbol=float(np.sum(W*(1-np.cos(k[1]*np.arange(L)[:,None,None]))))
        tail=float(-K[dist>R].sum())
        return dict(R=R,ratio=symbol/np.sqrt(lam[1,0,0]),tail=tail)
    return dict(L=L,l1=l1,diag=K[0,0,0],cuts=[cut(R) for R in sorted(set([2,4,L//4,L//2]))])
def walk_trunc(lam,M):
    m=np.arange(1,M+1,dtype=float)
    # a_m = Gamma(m-1/2)/(2 sqrt(pi) Gamma(m+1))
    a=np.exp(gammaln(m-.5)-gammaln(m+1)-np.log(2*np.sqrt(np.pi)))
    # positive d=1-P^m for low lambda
    d=-np.expm1(m*np.log1p(-lam/6))
    val=np.sqrt(6)*np.dot(a,d)
    assert 0<val<np.sqrt(lam)
    return val
if __name__=='__main__':
    modes=[]
    for L in (8,16,32,64,128,256,512,1024,2048):
        lam=4*np.sin(np.pi/L)**2
        q=[mode(lam,s=s) for s in (1,2,3)]
        for m in q:m['L']=L
        assert abs(q[0]['occupation']*q[0]['relative_width']-.2*.5**2/(4*1.3**2))<1e-8
        assert abs(q[2]['occupation']/lam-.2*.5**2/(4*.7*1.3**2))<1e-7
        pure=mode(lam,r=0);assert abs(pure['occupation'])<1e-7 and abs(pure['purity_cov']-1)<1e-7
        modes.extend(q)
    dipoles=[dict(L=L,**mode(4*np.sin(np.pi/L)**2,s=2,b=.5)) for L in (8,16,32,64,128,256,512,1024,2048)]
    assert abs(dipoles[-1]["occupation"]/np.sqrt(dipoles[-1]["lambda_"])-.2*.5**2/(4*.7*1.3**2))<1e-8
    kernels=[kernel(L) for L in (8,16,32,64,128)]
    walk=[]
    for L in (16,64,256,1024):
        lam=4*np.sin(np.pi/L)**2
        for M in (16,256,int(1/lam),int(10/lam)):
            val=walk_trunc(lam,M);m=mode(lam,r=0,u=1.3*val)
            walk.append(dict(L=L,M=M,scaled_M=M*lam,ratio=val/np.sqrt(lam),mismatch_occ=m['occupation']))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(modes=modes,dipoles=dipoles,kernels=kernels,walk=walk),indent=2)+'\n')
    print('PASS',len(modes),len(kernels),len(walk));print(modes[-3:]);print(dipoles[-1]);print(kernels[-1]);print(walk[-4:])
