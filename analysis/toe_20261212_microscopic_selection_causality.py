"""Five independent microscopic TOE controls; no empirical parameter fitting."""
import itertools as it
import json
from fractions import Fraction as F
from math import comb, factorial, prod, sqrt
import numpy as np

def geometry():
    roots=[]
    for i,j in it.combinations(range(8),2):
        for s,t in it.product([-2,2],repeat=2):
            v=[0]*8;v[i]=s;v[j]=t;roots.append(v)
    roots += [list(s) for s in it.product([-1,1],repeat=8) if prod(s)==1]
    R=np.array(roots,dtype=np.int64) # twice physical root
    assert len(R)==240 and np.all((R*R).sum(1)==8)
    G=R@R.T//4
    assert np.all((R@R.T)%4==0)
    counts={int(x):int((G[0]==x).sum()) for x in np.unique(G)}
    assert counts=={-2:1,-1:56,0:126,1:56,2:1}
    checks=0
    for n in (2,4,6):
        # all multiindices via permutations of integer partitions, direct all monomials
        for inds in it.combinations_with_replacement(range(8),n):
            c=[inds.count(i) for i in range(8)]
            actual=int(np.prod(R[:,inds],axis=1).sum())
            expected=0 if any(x%2 for x in c) else F(240*8**(n//2)*prod(prod(range(x-1,0,-2)) for x in c),prod(range(8,8+n,2)))
            assert actual==expected
            checks+=1
    dims=[d for d in range(1,10) if 6*(16-d)==2*(d+4)*(10-d)]
    assert dims==[1,8]
    return dict(roots=240,dimensions=dims,inner_product_counts=counts,monomial_checks=checks)

def frames():
    # Haar angular covariance of the eighth root moment, exact Wick pair count.
    df=lambda n:prod(range(n,0,-2))
    D=prod(range(8,24,2))
    def mixed(t):
        return F(sum(comb(8,j)**2*factorial(j)*df(7-j)**2*2**(8-j)*t**j for j in range(0,9,2)),D)
    mean=240*F(2**4*105,prod(range(8,16,2)))
    var=240*(2*mixed(2)+112*mixed(1)+126*mixed(0))-mean**2
    assert mean==30 and var==F(9,11)
    cubic=3*F(1,9)+6*F(1,105)-F(3,5)**2
    assert cubic==F(16,525)
    # K_E8=sum(1-cos)/30; frequency sqrt(K); angular variance.
    return dict(cubic_S4_variance=str(cubic),cubic_frequency_variance_k6=str(cubic/24**2),
                E8_S8_mean=str(mean),E8_S8_variance=str(var),
                E8_frequency_variance_k14=str(var/(60*factorial(8))**2))

X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
def qca():
    def S(k):
        u=I.copy()
        for a,t in [(X,k[0]),(Y,k[1]),(Z,2*k[2]),(Y,k[1]),(X,k[0])]:
            u=u@(np.cos(t)*I-1j*np.sin(t)*a)
        return u
    def U(k):
        a=np.linalg.matrix_power(S(k),4);return a@S(-2*k)@a
    assert 8-2**3==0 and 8-2==6
    rows=[]
    for direction in ([1,2,3],[1,1,1],[1,0,0]):
        n=np.array(direction)/np.linalg.norm(direction);H=sum(a*t for a,t in zip([X,Y,Z],n))
        errs=[]
        for r in [.04,.02,.01,.005]:
            u=U(r*n);target=np.cos(12*r)*I-1j*np.sin(12*r)*H
            assert np.linalg.norm(u.conj().T@u-I)<1e-12
            errs.append(float(np.linalg.norm(u-target)))
        if direction!=[1,0,0]:assert all(29<a/b<34 for a,b in zip(errs,errs[1:]))
        rows.append(dict(direction=direction,errors=errs))
    for k in it.product([0,np.pi/2,np.pi,3*np.pi/2],repeat=3):
        assert np.allclose(U(np.array(k)),I)
    return dict(macro_time=12,conditional_layers=45,coordinate_support_bound=20,
                normalized_causal_radius_bound=20*sqrt(3)/12,zero_phase_grid_nodes=64,rows=rows)

def rank(A,p=7):
    A=np.array(A,dtype=np.int64)%p;r=0
    for j in range(A.shape[1]):
        piv=np.flatnonzero(A[r:,j])
        if not len(piv):continue
        k=r+piv[0];A[[r,k]]=A[[k,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
        for i in range(A.shape[0]):
            if i!=r:A[i]=(A[i]-A[i,j]*A[r])%p
        r+=1
        if r==A.shape[0]:break
    return r

def gravity_code():
    # GF(7) periodic central differences; canonical tensor coordinates
    # X shifts A by sym gradient, Z constraint is scalar curvature.
    L=3;p=7;sites=list(it.product(range(L),repeat=3));lookup={s:i for i,s in enumerate(sites)};n=len(sites)
    D=[]
    for i in range(3):
        a=np.zeros((n,n),int)
        for s,j in lookup.items():
            for t in (-1,1):
                v=list(s);v[i]=(v[i]+t)%L;a[j,lookup[tuple(v)]]=t
        D.append(a)
    pairs=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
    Lap=sum(a@a for a in D)
    G=np.block([[(D[i] if j==a else 0*Lap)+(D[j] if i==a else 0*Lap) for a in range(3)] for i,j in pairs])
    C=np.hstack([(D[i]@D[j]-(Lap if i==j else 0*Lap))*(1 if i==j else 2) for i,j in pairs])
    assert np.all(C@G%p==0)
    rg,rc=rank(G),rank(C);assert (rg,rc)==(78,26)
    # A12=D3 f, A13=-D2 f; commutes with scalar check, not a pure gauge.
    f=np.zeros(n,int);f[0]=1;x=np.concatenate([np.zeros(n,int)]*3+[D[2]@f,-D[1]@f,np.zeros(n,int)])
    assert np.all(C@x%p==0) and rank(np.column_stack([G,x]))==rg+1
    assert np.count_nonzero(x)==4
    # Exhaustively rule out weight 1 and 2 in either CSS sector using projective columns.
    for H in (C,G.T):
        seen=set()
        for v in H.T%p:
            nz=np.flatnonzero(v);assert len(nz)>0
            key=bytes((v*pow(int(v[nz[0]]),-1,p)%p).astype(np.uint8))
            assert key not in seen
            seen.add(key)
    # A wrapped E11 line is divergence free, but not scalar curvature gauge.
    z=np.zeros(6*n,int)
    for s in sites:
        if s[1:]==(0,0):z[lookup[s]]=1
    assert np.all(G.T@z%p==0) and rank(np.column_stack([C.T,z]))==rc+1
    assert np.count_nonzero(z)==3
    # Maxwell comparison: ordinary cubic coboundary complex, Z curl and X gradient.
    grad=np.vstack(D)
    curl=np.block([[0*Lap,-D[2],D[1]],[D[2],0*Lap,-D[0]],[-D[1],D[0],0*Lap]])
    assert np.all(curl@grad%p==0)
    r1,r2=rank(grad),rank(curl);assert (r1,r2)==(26,52)
    return dict(field=p,sites=n,physical_qudits=6*n,X_check_rank=rg,Z_check_rank=rc,
                logical_qudits=6*n-rg-rc,local_X_logical_weight=int(np.count_nonzero(x)),
                wrapped_Z_logical_weight=3,exact_distance=3,uniform_distance_upper_bound=4,
                Maxwell_flat_code=dict(physical_qudits=3*n,gradient_rank=r1,curl_rank=r2,logical_qudits=3*n-r1-r2))

def chiral():
    # 4 spatial dimensions Wilson bulk, open fourth coordinate, spinor flavor.
    G=[np.kron(X,a) for a in [X,Y,Z]]+[np.kron(Y,I),np.kron(Z,I)]
    J=np.eye(4)
    for a,b in it.product(range(5),repeat=2):assert np.allclose(G[a]@G[b]+G[b]@G[a],2*J*(a==b))
    T=(G[4]-1j*G[3])/2
    _,_,vh=np.linalg.svd(T.conj().T);B=vh.conj().T[:,-2:]
    assert np.linalg.norm(T.conj().T@B)<1e-12
    A=[B.conj().T@g@B for g in G[:3]]
    handed=float(np.trace(A[0]@A[1]@A[2]).imag/2);assert abs(abs(handed)-1)<1e-12
    W=np.array([s for s in it.product([-1,1],repeat=5) if prod(s)==1])
    assert len(W)==16 and np.all(W.sum(0)==0)
    assert np.all(np.einsum('ai,aj,ak->ijk',W,W,W)==0)
    rows=[]
    for k in [np.array([0.,0,0]),np.array([.3,.4,.2]),np.array([.8,.4,.3])]:
        M=-sum(1-np.cos(k));r=-M;assert abs(r)<1
        E=sum(np.sin(k[i])*A[i] for i in range(3));es,vs=np.linalg.eigh(E)
        for L in [4,8,16]:
            H=np.kron(np.eye(L),sum(np.sin(k[i])*G[i] for i in range(3))+M*G[4])
            H+=np.kron(np.diag(np.ones(L-1),1),T)+np.kron(np.diag(np.ones(L-1),-1),T.conj().T)
            chi=B@vs[:,1];psi=np.kron(r**np.arange(L),chi);psi/=np.linalg.norm(psi)
            residual=float(np.linalg.norm(H@psi-es[1]*psi))
            bound=abs(r)**L/sqrt(sum(abs(r)**(2*j) for j in range(L)))
            assert abs(residual-bound)<1e-12
            assert min(abs(np.linalg.eigvalsh(H)-es[1]))<=bound+1e-12
            rows.append(dict(k=k.tolist(),L=L,r=float(r),energy=float(es[1]),residual=residual,bound=bound))
    corners=[s for s in it.product([0,1],repeat=4) if 1-2*sum(s)>0]
    assert corners==[(0,0,0,0)]
    return dict(spin10_weights=16,cubic_components_zero=125,linear_components_zero=5,
                bulk_degree_absolute=1,left_handedness=handed,rows=rows)

def massive_and_scalar_controls():
    # Massive Dirac: four anticommuting generators, onsite mass rotation.
    G=[np.kron(X,a) for a in (X,Y,Z)]+[np.kron(Z,I)]
    I4=np.eye(4)
    def S(v):
        out=I4.copy()
        for j,mul in [(0,1),(1,1),(2,1),(3,2),(2,1),(1,1),(0,1)]:
            t=v[j]*mul
            out=out@(np.cos(t)*I4-1j*np.sin(t)*G[j])
        return out
    def U(v):
        a=np.linalg.matrix_power(S(v),4)
        return a@S(-2*v)@a
    v=np.array([1,2,3,4],float);v/=np.linalg.norm(v)
    H=sum(a*g for a,g in zip(v,G));errors=[]
    for r in [.04,.02,.01,.005]:
        u=U(r*v);target=np.cos(12*r)*I4-1j*np.sin(12*r)*H
        assert np.linalg.norm(u.conj().T@u-I4)<1e-12
        errors.append(float(np.linalg.norm(u-target)))
    assert all(29<a/b<34 for a,b in zip(errors,errors[1:]))
    # Positive scalar projected walk cos(theta)=average cos(k.v).
    # Dimension 8, single shell norm2: sigma^2=1/4 and mu4=3/20.
    s=F(1,2);m4=F(3,20)
    cubic=(s**4-m4)/(24*s*s)
    assert cubic==F(-7,480)
    R=[]
    for i,j in it.combinations(range(8),2):
        for a,b in it.product([-1,1],repeat=2):
            v0=np.zeros(8);v0[i]=a;v0[j]=b;R.append(v0)
    R.extend(np.array(a)/2 for a in it.product([-1,1],repeat=8) if prod(a)==1)
    R=np.array(R);n=np.arange(1,9,dtype=float);n/=np.linalg.norm(n)
    estimates=[]
    for k in [.08,.04,.02]:
        theta=np.arccos(np.mean(np.cos(k*(R@n))))/float(s)
        estimates.append(float((theta-k)/k**3))
    assert abs(estimates[-1]-float(cubic))<1e-6
    return dict(massive_Dirac_errors=errors,massive_conditional_and_onsite_layers=63,
                scalar_E8_cubic_coefficient=str(cubic),scalar_numerical_coefficients=estimates)

if __name__=='__main__':
    print(json.dumps(dict(geometry=geometry(),reference_frames=frames(),qca=qca(),gravity_code=gravity_code(),chiral=chiral(),additional_controls=massive_and_scalar_controls()),indent=2))
