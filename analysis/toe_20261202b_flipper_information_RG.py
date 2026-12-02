"""Independent neutral-flipper, information-metric, and topology-preserving compression tests."""
import numpy as np, sympy as s,itertools as it,json
from scipy.linalg import eigh
def flip():
    C=s.Matrix([[26,9,3,-1,2,0,7,-3,1],[9,10,4,10,-9,-4,0,5,-5],[3,4,28,0,3,-5,-3,1,-2],[-1,10,0,26,0,4,5,2,-6],[2,-9,3,0,14,-1,7,9,5],[0,-4,-5,4,-1,24,4,0,2],[7,0,-3,5,7,4,12,4,-1],[-3,5,1,2,9,0,4,22,-6],[1,-5,-2,-6,5,2,-1,-6,10]])
    E=[]
    for i in range(8):
        a=s.zeros(9,1);a[i]=1
        if i in (0,4):a[8]=-1
        E.append(a)
    Q=s.Matrix.hstack(*E).T*C*s.Matrix.hstack(*E)
    assert Q.det()==-6579841092 and Q.det()%101==50
    rows=[]
    for i,j in it.product(range(3),repeat=2):
        x=s.symbols('x:4');lam=s.Symbol('l');u=[];v=[];idx=0
        for k in range(3):
            if k==i:u.append(s.Integer(1))
            else:u.append(x[idx]);idx+=1
        for k in range(3):
            if k==j:v.append(s.Integer(1))
            else:v.append(x[idx]);idx+=1
        X=s.Matrix([a*b for a in u for b in v]);g=sum(a*b for a,b in zip(u,v));f=(X.T*C*X)[0]
        eq=[g,f]+[s.diff(f,z)-lam*s.diff(g,z) for z in x]
        G=s.groebner(eq,lam,*x,modulus=101,order='grevlex')
        assert list(G)==[1];rows.append([i,j,True])
    return dict(prime=101,quadratic=C.tolist(),traceless_quadratic=Q.tolist(),determinant=int(Q.det()),charts=rows,scope='Empty projective singular locus mod101 implies empty characteristic0 by properness over local DVR. Anisotropic quadratic for neutral A2 minimal orbit only; explicit flavor breaking, no full exceptional chiral vacuum.')

def gravity():
    # At maximally mixed state rho0=I/d, BKM Hessian positive on every tangent.
    # Induced pullback H=d J^T J. Compare with DeWitt eigenvalues in orthonormal basis.
    rng=np.random.default_rng(94);d=4;A=rng.normal(size=(6,d,d))+1j*rng.normal(size=(6,d,d))
    A=(A+A.conj().transpose(0,2,1))/2
    A-=np.trace(A,axis1=1,axis2=2)[:,None,None]*np.eye(d)/d
    F=d*np.einsum('aij,bji->ab',A,A).real
    v=np.array([1,1,1,0,0,0])/np.sqrt(3);G=np.eye(6)-1.5*np.outer(v,v)
    assert min(eigh(F,eigvals_only=True))>0 and abs(min(eigh(G,eigvals_only=True))+.5)<1e-12
    # Discrete 1D vector-field bracket [e_a,e_b]=(D(b)-D(a)) e_(a+b).
    # central difference with q=sin(2pi a/N)/h. Jacobiator exact formula.
    rows=[]
    for N in (8,16,32,64,128):
        D=lambda a:N/(2*np.pi)*np.sin(2*np.pi*a/N)
        def jac(a,b,c):return sum((D(y)-D(x))*(D(z)-D(x+y)) for x,y,z in [(a,b,c),(b,c,a),(c,a,b)])
        x=jac(1,2,3);scale=abs(x)
        rows.append(dict(N=N,jacobiator=x,scaled_N2=scale*N*N))
    assert abs(rows[0]['jacobiator'])>1e-4
    return dict(BKM_eigenvalues=eigh(F,eigvals_only=True).tolist(),DeWitt_eigenvalues=eigh(G,eigvals_only=True).tolist(),jacobi=rows,scope='No negative pullback Hessian at stationary reference state. Naive finite-difference vector-field bracket fails Jacobi, not a no-go for all discrete constraint algebras.')

def topology():
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    N=31;coords=np.arange(N)*2*np.pi/N
    def chern(fr):
        a=np.sum(fr.conj()*np.roll(fr,-1,axis=0),axis=-1);b=np.sum(fr.conj()*np.roll(fr,-1,axis=1),axis=-1)
        assert min(np.min(abs(a)),np.min(abs(b)))>1e-10
        loop=a*np.roll(b,-1,axis=0)*np.roll(a,-1,axis=1).conj()*b.conj()
        return float(np.angle(loop).sum()/(2*np.pi))
    rows=[]
    for m in (-1.,3.):
        p=np.empty((N,N,2),complex)
        for i,j in it.product(range(N),repeat=2):
            a,b=coords[i],coords[j];_,U=eigh(np.sin(a)*X+np.sin(b)*Y+(m+np.cos(a)+np.cos(b))*Z);p[i,j]=U[:,0]
        orig=chern(p)
        for theta in (0.,.3,1.2,1.55):
            # coherent isometric encoding of same line in two orbital copies
            full=np.concatenate((np.cos(theta)*p,np.sin(theta)*p),axis=-1);w=np.sum(abs(full[:,:,:2])**2,axis=-1)
            coarse=full[:,:,:2]/np.sqrt(w[:,:,None]);val=chern(coarse)
            assert abs(val-orig)<1e-10
            rows.append(dict(m=m,theta=theta,min_overlap=float(w.min()),Chern_full=chern(full),Chern_coarse=val))
        # one fixed orbital erases line bundle topology if compression hits zero
        zeros=int(np.sum(abs(p[:,:,0])**2<1e-12))
        rows.append(dict(m=m,one_orbital_min=float(np.min(abs(p[:,:,0])**2)),zero_samples=zeros))
    # Correctability of a single state doesn't preserve a parameter bundle: reset/reprepare each k.
    assert abs(rows[0]['Chern_full'])>0.9 and abs(rows[5]['Chern_full'])<1e-9
    return dict(rows=rows,scope='FHS discrete Chern for QWZ comparator. Global smooth injective compression preserves bundle; pointwise parameter-dependent reset/recovery can erase topology. Not a native interacting RG.')
if __name__=='__main__':print('RESULT '+json.dumps(dict(flip=flip(),gravity=gravity(),topology=topology()),default=lambda z:int(z) if isinstance(z,s.Integer) else float(z)),flush=True)
