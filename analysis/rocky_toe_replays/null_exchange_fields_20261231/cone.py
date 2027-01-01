"""Finite-range reflection walk and de Rham/Clifford modes from selected K5."""
import itertools as it, pathlib,json
import numpy as np
from scipy.linalg import eigh, null_space
q=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
Q=q/2
assert np.allclose(Q.T@Q,np.eye(3))
E=list(it.combinations(range(4),2))
def metric(s):
    A=np.zeros((4,4))
    for i,j in E:
        d=np.r_[0,q[i]-q[j]];A+=np.outer(d,d)
    for a in range(4):
        d=np.r_[1,q[a]];A+=s[a]*np.outer(d,d)
    return A
A4=metric([-1]*4);A3=metric([1,-1,-1,-1])
assert np.array_equal(A4,np.diag([-4,12,12,12]))
assert np.array_equal(A3[1:,0],2*q[0])
# exterior representation, creation operators
def cre(n):
    a=np.zeros((n,2**n,2**n),complex)
    for i in range(n):
        for j in range(2**n):
            if not j>>i&1:
                a[i,j|1<<i,j]=(-1)**((j&((1<<i)-1)).bit_count())
    return a
def cliff(d,a):
    X=np.einsum('i,ijk->jk',d,a);return X+X.conj().T
def wedge_iso(J):
    m,n=J.shape
    B=np.zeros((2**m,2**n),complex); B[0,0]=1
    for p in range(1,n+1):
        for S in it.combinations(range(m),p):
            for T in it.combinations(range(n),p):
                B[sum(1<<i for i in S),sum(1<<i for i in T)]=np.linalg.det(J[np.ix_(S,T)])
    return B
a3=cre(3);a7=cre(7)
def sqrtm(A):
    w,U=eigh(A);return (U*np.sqrt(np.maximum(0,w))[None,:])@U.T
def test_branch(A,n):
    beta=-A[1:,0]/A[0,0]
    c2=(A[1:,1:]-np.outer(A[1:,0],A[1:,0])/A[0,0])/(-A[0,0])
    C=sqrtm(c2)/4/n
    J=np.vstack([2*Q@C.T,sqrtm(np.eye(3)-4*C@C.T)])
    assert np.max(abs(J.T@J-np.eye(3)))<1e-12
    V=wedge_iso(J);R=2*V@V.conj().T-np.eye(128)
    rng=np.random.default_rng(172+n)
    maxres=0;maxdisp=0;maxmaxwell=0;maxunit=0;maxiso=0;values=[]
    for k in list(rng.uniform(-1,1,(12,3)))+[np.array([.12,.23,-.1]), np.array([np.pi/2,0,0])]:
        z=np.exp(1j*(q-q[0])@k)
        d=Q.T@z
        f=np.r_[z/2,np.zeros(3)]
        T=cliff(f,a7);w=R@T
        H=cliff(C@d,a3)
        hnorm=np.linalg.norm(C@d)
        assert hnorm<1
        maxunit=max(maxunit,np.linalg.norm(w.conj().T@w-np.eye(128)))
        maxres=max(maxres,np.linalg.norm(V.conj().T@T@V-H),np.linalg.norm(H@H-hnorm**2*np.eye(8)))
        E,U=eigh(H)
        inv=(U*(1/np.sqrt(1-E*E))[None,:])@U.conj().T
        B=(T@V-V@H)@inv
        F=(V+1j*B)/np.sqrt(2)
        maxiso=max(maxiso,np.linalg.norm(F.conj().T@F-np.eye(8)))
        W=np.linalg.matrix_power(-w@w,n)
        phase=(U*np.exp(-2j*n*np.arcsin(E))[None,:])@U.conj().T
        maxdisp=max(maxdisp,np.linalg.norm(W@F-F@phase))
        # physical Maxwell subspace at H deformation: ker contraction on 1-forms; degree2 image
        g=C@d
        if hnorm>1e-8:
            v=null_space(g.conj()[None,:])
            one=np.zeros((8,2),complex);one[[1,2,4],:]=v
            two=H@one/hnorm;P=np.column_stack([one,two])
            assert np.linalg.norm(P.conj().T@P-np.eye(4))<1e-12
            reduced=P.conj().T@H@P
            maxmaxwell=max(maxmaxwell,np.linalg.norm(np.linalg.eigvalsh(reduced)-np.array([-hnorm,-hnorm,hnorm,hnorm])),np.linalg.norm(H@P-P@reduced))
        values.append(float(2*n*np.arcsin(hnorm)))
    assert max(maxres,maxunit,maxdisp,maxmaxwell,maxiso)<1e-10
    directions=rng.normal(size=(40,3));directions/=np.linalg.norm(directions,axis=1)[:,None]
    err=[]
    for eps in [.04,.02,.01,.005]:
        ratios=[]; null_errors=[]
        for k in eps*directions:
            d=Q.T@np.exp(1j*(q-q[0])@k)
            omega=2*n*np.arcsin(np.linalg.norm(C@d))
            goal=np.sqrt(k@c2@k)
            ratios.append(abs(omega**2/goal**2-1))
            for sign in (-1,1):
                full=np.r_[beta@k+sign*omega,k]
                null_errors.append(abs(full@A@full)/((-A[0,0])*goal**2))
        err.append(dict(k_norm=eps,max_relative_squared_cone_error=max(ratios),max_shifted_null_residual=max(null_errors)))
    return dict(metric=A.tolist(),shift=beta.tolist(),centered_cone=c2.tolist(),macrosteps=n,clifford_compression_residual=maxres,unitarity_residual=maxunit,intertwiner_residual=maxdisp,isometry_residual=maxiso,maxwell_residual=maxmaxwell,cone_errors=err,quasienergy_range=[min(values),max(values)])
res4=test_branch(A4,1);res3=test_branch(A3,2)
# primitive reciprocal grid phases: z=(1,e^{ip1},e^{ip2},e^{ip3})
p=2*np.pi*np.arange(40)/40
grid=np.array(list(it.product(p,repeat=3)))
r=np.abs(1+np.exp(1j*grid).sum(axis=1))
unstable=r<2-1e-10
assert np.sum(r<1e-10)>0 and np.sum(abs(r-4)<1e-10)==1
# exact native signed scalar on 4-star: cos root = r/2-4/r; no real root r<2
# verify explicit r=1 gives instability factor root |e^{iomega}|>1
native=0.5-4
growth=-native+np.sqrt(native**2-1)
assert abs(growth+1/growth-7)<1e-12
out=dict(status='PASS',four_star=res4,three_star=res3,primitive_grid_points=len(grid),native_four_star_unstable_points=int(sum(unstable)),native_four_star_unstable_fraction=float(np.mean(unstable)),native_example_r1_growth=float(growth),single_centered_zero_nodes=int(np.sum(abs(r-4)<1e-10)))
print(json.dumps(out,indent=2));pathlib.Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
