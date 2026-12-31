"""Frame-free successor obstruction and covariant massive-clock swerve moment law."""
import numpy as np,math,json
def mink(a,b):
    dog=np.sum(a[...,1:]*b[...,1:],axis=-1)
    return -a[...,0]*b[...,0]+dog
def lift(U,n):
    dot=np.sum(U[...,1:]*n,axis=-1)
    return np.concatenate((dot[...,None],n+U[...,1:]*dot[...,None]/(U[...,:1]+1)),axis=-1)
def boost(V,eta):
    W=V.copy();W[...,0]=np.cosh(eta)*V[...,0]+np.sinh(eta)*V[...,1];W[...,1]=np.sinh(eta)*V[...,0]+np.cosh(eta)*V[...,1];return W
def main():
    rng=np.random.default_rng(197);cases=[];normerr=0.
    # exact conditional first/second moments via isotropic ±Cartesian quadrature in rest frame
    quadrature=np.vstack([np.eye(3),-np.eye(3)])
    for _ in range(100):
        v=rng.normal(size=3)*.9;U=np.r_[np.sqrt(1+v@v),v]
        E=lift(np.tile(U,(6,1)),quadrature);eta=rng.uniform(.04,.4);c=np.cosh(eta);s=np.sinh(eta)
        W=c*U+s*E;g=np.diag([-1,1,1,1])
        target=(c*c+s*s/3)*np.outer(U,U)+(s*s/3)*g
        assert np.max(abs(W.mean(0)-c*U))<1e-12 and np.max(abs(W.T@W/6-target))<1e-12
        assert np.max(abs(mink(W,W)+1))<1e-12
        # Covariance of moment tensors under an arbitrary common boost
        B=boost(np.eye(4),.7).T
        Z=boost(W,.7);assert np.max(abs(Z.T@Z/6-B@target@B.T))<1e-12
    for eta in [.05,.1,.2]:
        N=120000;U=np.zeros((N,4));U[:,0]=1
        c=np.cosh(eta);s=np.sinh(eta);A=c*c+s*s/3
        for n in range(1,81):
            e=rng.normal(size=(N,3));e/=np.linalg.norm(e,axis=1)[:,None];U=c*U+s*lift(U,e)
            if n in [10,40,80]:
                E=U[:,0];expected=c**n;E2=.25+.75*A**n
                stderr=float(np.std(E,ddof=1)/np.sqrt(N));stderr2=float(np.std(E**2,ddof=1)/np.sqrt(N))
                z1=abs(E.mean()-expected)/stderr;z2=abs(np.mean(E**2)-E2)/stderr2
                normerr=max(normerr,float(np.max(abs(mink(U,U)+1))))
                assert z1<6 and z2<6
                cases.append({'kick_rapidity':eta,'ticks':n,'mean_energy_over_rest':float(E.mean()),'exact_energy_ratio':expected,'second_moment':float(np.mean(E**2)),'exact_second_moment':E2,'z1':float(z1),'z2':float(z2)})
    # finite reference rapidity ladder: uniform has total variation 1/N under one translation
    tv=[]
    for N in [3,9,27,81,243,729]:
        p=np.ones(N)/N;a=np.r_[p,0];b=np.r_[0,p];v=np.sum(abs(a-b))/2
        assert abs(v-1/N)<1e-12
        # sharp for any supported distribution, by N shift into disjoint supports
        tv.append({'steps':N,'uniform_tv':float(v),'universal_lower':1/N})
    print(json.dumps({'status':'pass','conditional_tensor_controls':100,'simulation':cases,'max_mass_shell_residual':normerr,'finite_reference_bound':tv},indent=2))
if __name__=='__main__':main()
