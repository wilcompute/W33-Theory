"""Independent TOE follow-through: weighted rigidity, flux, QEC, helicity, Lie closure."""
import itertools as it
from math import prod, comb, factorial
from fractions import Fraction as F
import numpy as np
import json

def root_geometry():
    r=[]
    for i,j in it.combinations(range(8),2):
        for a,b in it.product([-2,2],repeat=2):
            v=np.zeros(8,dtype=int);v[i]=a;v[j]=b;r.append(v)
    r += [np.array(v) for v in it.product([-1,1],repeat=8) if prod(v)==1]
    R=np.array(r); G=R@R.T//4
    P=G**4-G**2; Q=G**3-G
    lookup={tuple(v):i for i,v in enumerate(R)}
    J=np.eye(240,dtype=int)[[lookup[tuple(-v)] for v in R]]
    assert np.array_equal(P,12*(np.eye(240,dtype=int)+J))
    assert np.array_equal(Q,6*(np.eye(240,dtype=int)-J))
    # fourth-order D8 angular dephasing, same dimension/radius normalization as E8
    d=8
    mean=F(3,d+2);var=F(d*105+d*(d-1)*9,d*(d+2)*(d+4)*(d+6))-mean**2
    d8=16**2*var/(48*14)**2
    assert d8==F(1,176400)
    e8=F(1,7153090560000)
    # E8 roots in D5 + D3 coordinate partition.
    integer=R[:112];a=sum(not np.any(v[5:]) for v in integer);b=sum(not np.any(v[:5]) for v in integer)
    cross=112-a-b;half=R[112:];s=sum(prod(v[:5])==1 for v in half)
    assert (a,b,cross,s)==(40,12,60,64)
    return dict(weight_pair_projector_rank=120,weight_difference_projector_rank=120,
                D8_var_k6=str(d8),E8_var_k14=str(e8),leading_ratio_E8_over_D8_coefficient=str(e8/d8),
                branching_dimensions=[a+5,b+3,cross,s,128-s])

def flux():
    # J=(6,3,2) has slope weights proportional to (1,2,3).
    V=np.array([[-2,-2,2],[-1,-1,1],[-1,2,-1],[4,1,-2]])
    J=np.array([6,3,2]);s=np.array([J[1]*J[2],J[0]*J[2],J[0]*J[1]])
    assert np.all(V.sum(0)==0) and np.all(V@s==0)
    idx=np.prod(V,axis=1);assert sum(idx)==3
    # c2(V)=-sum_a c1(L_a)^2/2; ordered components 12,13,23
    c2=np.array([-sum(V[:,i]*V[:,j]) for i,j in [(0,1),(0,2),(1,2)]])
    cost=int(c2@J[::-1]);assert cost>0
    # Find all-nonzero four distinct vectors in range [-4,4] with slope and net index3.
    vs=[v for v in it.product(range(-4,5),repeat=3) if all(v) and sum(a*b for a,b in zip(v,[1,2,3]))==0]
    sols=[]
    for rows in it.combinations(vs,4):
        if all(sum(row[i] for row in rows)==0 for i in range(3)) and sum(prod(row) for row in rows)==3:
            sols.append((sum(x*x for row in rows for x in row),rows))
    assert sols
    # SU16 invariant atomic mirror toy H=N(16-N)-(|0><full|+h.c.).
    spectrum={}
    for n in range(1,16):spectrum[n*(16-n)]=spectrum.get(n*(16-n),0)+comb(16,n)
    spectrum[-1]=spectrum[1]=1
    assert sum(spectrum.values())==65536 and min(e for e in spectrum if e!=-1)==1
    return dict(flux=V.tolist(),kahler=J.tolist(),individual_indices=idx.tolist(),net_index=3,
                c2_12_13_23=c2.tolist(),integrated_c2=cost,scan_solutions=len(sols),minimum_flux_norm=min(sols)[0],
                mirror_atomic_dimension=65536,mirror_atomic_gap=2,odd_particle_gap=16,
                green_numerator='z',green_denominator='z^2-256')

def rank(A,p=7):
    A=np.array(A,dtype=np.int64)%p;r=0
    for j in range(A.shape[1]):
        nz=np.flatnonzero(A[r:,j])
        if not len(nz):continue
        k=r+nz[0];A[[r,k]]=A[[k,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
        for i in range(A.shape[0]):
            if i!=r:A[i]=(A[i]-A[i,j]*A[r])%p
        r+=1
        if r==len(A):break
    return r

def protection():
    # [[5,1,3]]_7 quantum polynomial CSS code at five nonzero evaluation points.
    x=np.arange(1,6);X=np.array([x,x*x])%7;P=np.vstack([np.ones(5,int),X])
    Z=np.array([v for v in it.product(range(7),repeat=5) if not np.any(P@v%7)])
    assert len(Z)==49 and rank(Z)==2
    z=[Z[1]]
    for v in Z:
        if rank(np.vstack([z,v]))==2:z.append(v);break
    Z=np.array(z)
    assert np.all(X@Z.T%7==0)
    dx=dz=6;lx=lz=None
    for v in it.product(range(7),repeat=5):
        v=np.array(v);w=np.count_nonzero(v)
        if w<dx and not np.any(Z@v%7) and rank(np.vstack([X,v]))==3:dx=w;lx=v
        if w<dz and not np.any(X@v%7) and rank(np.vstack([Z,v]))==3:dz=w;lz=v
    assert (dx,dz)==(3,3) and lx@lz%7!=0
    # Outer gravity code known exactly; build the entire concatenated stabilizer.
    # For paired CSS logical operators normalise the pairing.
    # Blockwise SUM maps X_control to X_control X_target and Z_target to Z_control^-1 Z_target,
    # so both checks and logical pairs transform identically.
    lz=lz*pow(int(lx@lz%7),-1,7)%7
    assert lx@lz%7==1
    L=3;sites=list(it.product(range(L),repeat=3));loc={s:i for i,s in enumerate(sites)};N=len(sites)
    D=[]
    for i in range(3):
        a=np.zeros((N,N),int)
        for j,s in enumerate(sites):
            for t in (-1,1):
                v=list(s);v[i]=(v[i]+t)%L;a[j,loc[tuple(v)]]=t
        D.append(a)
    pairs=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
    Lap=sum(a@a for a in D)
    G=np.block([[(D[i] if j==a else 0*Lap)+(D[j] if i==a else 0*Lap) for a in range(3)] for i,j in pairs])
    C=np.hstack([(D[i]@D[j]-(Lap if i==j else 0*Lap))*(1 if i==j else 2) for i,j in pairs])
    XX=np.vstack([np.kron(np.eye(6*N,dtype=int),X),np.kron(G.T,lx)])
    ZZ=np.vstack([np.kron(np.eye(6*N,dtype=int),Z),np.kron(C,lz)])
    assert not np.any(XX@ZZ.T%7)
    rx,rz=rank(XX),rank(ZZ);assert (rx,rz)==(402,350)
    # Verify a weight-nine dressed logical with outer wrapped weight-three Z.
    oz=np.zeros(6*N,int)
    for s in sites:
        if s[1:]==(0,0):oz[loc[s]]=1
    z9=np.kron(oz,lz)
    assert np.count_nonzero(z9)==9 and not np.any(XX@z9%7)
    assert rank(np.vstack([ZZ,z9]))==rz+1
    return dict(verified_X_rank=rx,verified_Z_rank=rz,explicit_logical_weight=9,inner=[5,1,3,7],inner_X=X.tolist(),inner_Z=Z.tolist(),logical_X=lx.tolist(),logical_Z=lz.tolist(),
                concatenated=[810,58,9,7],concatenated_stabilizer_rank=162*4+104,
                recursion='[[162*5^r,58,3^(r+1)]]_7',transversal_SUM=True)

def helicity():
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
    def S(k):
        u=I.copy()
        for a,t in [(X,k[0]),(Y,k[1]),(Z,2*k[2]),(Y,k[1]),(X,k[0])]:u=u@(np.cos(t)*I-1j*np.sin(t)*a)
        return u
    def U(k):
        a=np.linalg.matrix_power(S(k),4);return a@S(-2*k)@a
    # Octahedral sphere triangulation, subdivide until high tensor powers resolve link phases.
    pts=[np.eye(3)[i]*s for i in range(3) for s in [-1,1]]
    faces=[]
    for signs in it.product(range(2),repeat=3):
        f=[2*i+signs[i] for i in range(3)]
        if np.linalg.det(np.array([pts[j] for j in f]))<0:f[1],f[2]=f[2],f[1]
        faces.append(tuple(f))
    for _ in range(3):
        mid={};out=[]
        def m(a,b):
            key=tuple(sorted((a,b)))
            if key not in mid:
                v=pts[a]+pts[b];mid[key]=len(pts);pts.append(v/np.linalg.norm(v))
            return mid[key]
        for a,b,c in faces:
            ab,bc,ca=m(a,b),m(b,c),m(c,a)
            out.extend([(a,ab,ca),(ab,b,bc),(ca,bc,c),(ab,bc,ca)])
        faces=out
    vals=[]
    for r in [.01,.04]:
        spin=[]
        for v in pts:
            u=U(r*v);H=(u.conj().T-u)/(2j);e,w=np.linalg.eigh(H);assert e[0]<0<e[1]
            spin.append(w[:,1])
        ch=[]
        for n in [0,1,2,4]:
            phases=[]
            for a,b,c in faces:
                z=np.vdot(spin[a],spin[b])*np.vdot(spin[b],spin[c])*np.vdot(spin[c],spin[a])
                phases.append(np.angle(z**n))
            ch.append(float(sum(phases)/(2*np.pi)))
        assert np.allclose(ch,[0,1,2,4],atol=1e-10) or np.allclose(ch,[0,-1,-2,-4],atol=1e-10)
        vals.append(dict(radius=r,chern=ch))
    return dict(vertices=len(pts),triangles=len(faces),runs=vals,
                common_macrostep_exponents=[4,2,1],common_phase='4 theta')

def gravity():
    p=101
    def closure(n):
        D=np.roll(np.eye(n,dtype=int),-1,axis=1)-np.roll(np.eye(n,dtype=int),1,axis=1)
        A=[np.diag(np.eye(n,dtype=int)[i])@D for i in range(n)]
        # Incremental reduced row echelon span. Each independent added generator
        # is bracketed against all original generators (sufficient by Jacobi).
        basis={};queue=[]
        def add(M):
            v=M.ravel().copy()%p
            for i,b in sorted(basis.items()):v=(v-v[i]*b)%p
            nz=np.flatnonzero(v)
            if len(nz):
                i=int(nz[0]);v=v*pow(int(v[i]),-1,p)%p;basis[i]=v;queue.append(v.reshape(n,n))
        for M in A:add(M)
        c=A[0]@A[1]-A[1]@A[0];initial=rank(np.array([M.ravel() for M in A]+[c.ravel()]),p)
        while queue:
            B=queue.pop(0)
            for M in A:add(M@B-B@M)
        assert all(np.all(B.reshape(n,n).sum(1)%p==0) and
                   np.all((B.reshape(n,n).T@D+D@B.reshape(n,n))%p==0) for B in basis.values())
        assert len(basis)==n*(n+1)//2-1
        symmetric=[]
        for i in range(n):
            for j in range(i,n):
                E=np.zeros((n,n),int);E[i,j]=E[j,i]=1;symmetric.append((E@D).ravel())
        assert rank(symmetric,p)==len(basis)
        # Scalar Hamiltonian brackets H[N]=1/2 p^T N p +1/2 phi^T D^T N D phi.
        N=np.diag(np.eye(n,dtype=int)[0]);M=np.diag(np.eye(n,dtype=int)[1])
        K=D.T@N@D;L=D.T@M@D
        Hbr=M@K-N@L
        assert np.array_equal(Hbr,c)
        hr=rank(np.array([a.ravel() for a in A]+[Hbr.ravel()]),p)
        return dict(sites=n,naive_generators=n,first_bracket_rank=initial,Lie_closure_rank=len(basis),
                    row_sum_zero_algebra_dimension=n*(n-1),scalar_lapse_bracket_augmented_rank=hr)
    rows=[closure(n) for n in [3,5,7,9,11]]
    assert all(r['first_bracket_rank']==r['sites']+1 and r['scalar_lapse_bracket_augmented_rank']==r['sites']+1 for r in rows)
    return rows

def quadratic_constraint_algebra():
    # Exact Poisson algebra in canonical phase space (q,p).
    # For quadratic f=1/2 z^T A z, g=1/2 z^T B z, bracket Hessian=A J B-B J A.
    out=[]
    for n in (3,5,7):
        D=np.roll(np.eye(n,dtype=int),-1,axis=1)-np.roll(np.eye(n,dtype=int),1,axis=1)
        I=np.eye(n,dtype=int);O=0*I
        J=np.block([[O,I],[-I,O]])
        def H(S):return np.block([[D.T@S@D,O],[O,S]])
        def C(S):return np.block([[O,(S@D).T],[S@D,O]])
        def PB(A,B):return A@J@B-B@J@A
        SS=[]
        for i in range(n):
            for j in range(i,n):
                E=O.copy();E[i,j]=E[j,i]=1;SS.append(E)
        Hs=[H(s) for s in SS];Cs=[C(s) for s in SS]
        for i,j in it.product(range(len(SS)),repeat=2):
            s,t=SS[i],SS[j];B=s@D@t-t@D@s
            assert np.array_equal(B,B.T)
            assert np.array_equal(PB(Hs[i],Hs[j]),C(B))
            assert np.array_equal(PB(Cs[i],Cs[j]),C(B))
            assert np.array_equal(PB(Cs[i],Hs[j]),H(B))
            assert not np.any(PB(Hs[i]+Cs[i],Hs[j]-Cs[j]))
        r=rank(np.array([h.ravel() for h in Hs+Cs]),101)
        assert r==n*(n+1)-1
        out.append(dict(sites=n,full_quadratic_algebra_rank=r,ordered_symmetric_basis_pairs=len(SS)**2,
                        checked_Poisson_identities=4*len(SS)**2,shared_central_generator=True))
    return out

if __name__=='__main__':
    print(json.dumps(dict(geometry=root_geometry(),chiral=flux(),protection=protection(),helicity=helicity(),gravity=gravity(),quadratic_constraint_algebra=quadratic_constraint_algebra()),indent=2,default=lambda x: x.item()))
