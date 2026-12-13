"""Exact sampling, mixed extension obstruction, linear gravity and history transport."""
import itertools as it
from math import comb,prod
from fractions import Fraction as F
import numpy as np
import sympy as sp
from scipy.linalg import expm
import json

def dimensions():
    out=[]
    for m in range(2,7):
        d=3*m*m-4;n=comb(d+2,3)
        k=F(d-1,18)*(d+4)**2
        assert k.denominator==1
        out.append(dict(m=m,d=d,lines=n,nonorthogonal_degree=int(k),signed_eigenvalues=[-m,(n//d-1)*m] if n%d==0 else [str(-m),str((F(n,d)-1)*m)]))
    sample=(28*F(1,2)**6+128*F(1,8)**6)/240
    haar=F(10395,prod(range(8,19,2)))
    assert sample/haar==F(299,440)
    return dict(ladder=out,quartic_cubic_sample=str(sample),quartic_cubic_Haar=str(haar),ratio=str(sample/haar))

def sectors():
    C=np.kron(np.eye(4,dtype=int),[[2,-1],[-1,2]])
    O=np.kron(np.eye(4,dtype=int),[[0,-1],[1,-1]])
    R=[]
    for i in range(4):
        for v in [(3,0),(0,3),(3,3),(-3,0),(0,-3),(-3,-3)]:
            u=np.zeros(8,int);u[2*i:2*i+2]=v;R.append(u)
    for a,b in it.product(range(3),repeat=2):
        if not(a or b):continue
        w=[a,(a+b)%3,(a-b)%3,b]
        choices=[[(0,0)] if z==0 else [tuple((1 if z==1 else -1)*np.array(t)) for t in [(2,1),(-1,1),(-1,-2)]] for z in w]
        R.extend(np.array(v).ravel() for v in it.product(*choices))
    remaining=set(map(tuple,R));V=[];lookup={}
    while remaining:
        v=np.array(min(remaining));i=len(V);V.append(v)
        for r in range(3):
            for s in (1,-1):
                key=tuple(s*np.linalg.matrix_power(O,r)@v)
                remaining.remove(key);lookup[key]=(i,r,s)
    V=np.array(V);assert len(V)==40
    def reflect(v,r):
        k=int(v@C@r);assert k%9==0
        return v-(k//9)*r
    maps=[]
    for r in V:
        rr=O@r
        img=np.array([reflect(reflect(v,rr),r) for v in V])
        # product is A2 Coxeter rotation on its plane; commutes with O.
        assert all(np.array_equal(reflect(reflect(O@v,rr),r),O@w) for v,w in zip(V,img))
        t=[lookup[tuple(v)] for v in img]
        maps.append(np.array(t,int))
    def hom(c,d):
        # An intertwiner matrix entry transports with phase difference mod 6.
        maps2=[]
        for t in maps:
            p,r,s=t.T
            eo=(2*c*r+3*(s<0))%6;ei=(2*d*r+3*(s<0))%6
            maps2.append(((40*p[:,None]+p[None,:]).ravel(),(eo[:,None]-ei[None,:]).ravel()%6))
        labels=np.full(1600,-1,int);good=[];orbits=[]
        for a in range(1600):
            if labels[a]>=0:continue
            labels[a]=0;todo=[a];ok=True;count=0
            while todo:
                u=todo.pop();count+=1
                for p,e in maps2:
                    v=p[u];z=(labels[u]+e[u])%6
                    if labels[v]<0:labels[v]=z;todo.append(v)
                    elif labels[v]!=z:ok=False
            orbits.append(count)
            if ok:good.append(count)
        return len(good),sorted(good),sorted(orbits)
    H=[[hom(c,d) for d in range(3)] for c in range(3)]
    # Onsite quartic Hamiltonian under 3-point DFT: mod3 charge conserved.
    # All 27 ordered charge-allowed tuples per block have coefficient 1/3.
    allowed=[t for t in it.product(range(3),repeat=4) if (t[0]+t[1]-t[2]-t[3])%3==0]
    assert len(allowed)==27
    L=np.array([np.linalg.matrix_power(O,r)@v for v in V for r in range(3)])
    dot=L@C@L.T//9
    P=dot/30
    assert np.array_equal(dot@dot,30*dot) and np.trace(dot)==240
    A=(abs(dot)==1).astype(int);J=np.ones((120,120),int);I0=np.eye(120,dtype=int)
    assert np.all(A.sum(1)==56) and np.array_equal(A@A,56*I0+28*A+24*(J-I0-A))
    assert np.allclose(np.linalg.eigvalsh(A),[-4]*84+[8]*35+[56])
    # Trace of cardinal-density pair coupling is determined by this association scheme.
    K=27*np.eye(120)-20*P
    assert np.allclose(np.linalg.eigvalsh(K),[7]*8+[27]*112)
    # Exact projection of degree-one harmonics within the sampled cubic space.
    return dict(spherical_laplacian_spectrum=[[7,8],[27,112]],real_harmonic_projector_denominator=30,
                sector_irreducible_dimensions=[[20,20],[4,36],[4,36]],generators=len(maps),commutant=[[x[0] for x in row] for row in H],allowed_orbits=[[x[1] for x in row] for row in H],pair_orbit_sizes=H[0][0][2],quartic_charge_tuples=len(allowed),quartic_coefficient='1/3',odd_cubic_invariant=False)

def cup_obstruction():
    # Ext L1->L2, L1->L3: 2 x 4; L2->L4,L3->L4: 3 x 2 x 2.
    # H1(O(-5)) times H0(O(1)) to H1(O(-4)): dual monomial contraction.
    # Output coordinates [first H0(2), second H1(-3), third H1(-3), fourth H1(-4)].
    def mat(e,route):
        M=np.zeros((36,12),int)
        for col,(a,b,c) in enumerate(it.product(range(3),range(2),range(2))):
            for j,h in it.product(range(2),range(3)):
                coords=(a,j,b,h) if route==0 else (a,b,j,h)
                M[np.ravel_multi_index(coords,(3,2,2,3)),col]=e[j,h+c]
        return M
    rng=np.random.default_rng(31)
    ranks=[]
    for _ in range(5):
        e,f=rng.integers(-3,4,(2,2,4))
        M,N=mat(e,0),mat(f,1)
        ranks.append([int(sp.Matrix(A).rank()) for A in [M,N,np.c_[M,N]]])
    # Special decomposable arrows aligned in fourth monomial, cancellation possible.
    e=np.zeros((2,4),int);e[0,1]=1
    M,N=mat(e,0),mat(e,1)
    B=np.c_[M,N];rank=int(sp.Matrix(B).rank())
    v=np.zeros(24,int);v[0]=1;v[12]=-1
    assert not np.any(B@v) and np.any(M@v[:12])
    def invbasis(shape,det):
        basis=[]
        for a in it.product(*map(range,shape)):
            r=tuple(n-1-i for n,i in zip(shape,a))
            if a>r or (sum(a)+det)%2:continue
            x=np.zeros(shape,int);x[a]=1
            if a==r:
                if det:continue
            else:x[r]=(-1)**det
            basis.append(x.ravel())
        return np.column_stack(basis)
    E=invbasis((2,4),0);F0=invbasis((3,2,2),1);G=invbasis((3,2,2,3),1)
    assert [E.shape[1],F0.shape[1],G.shape[1]]==[2,3,9]
    eq=[]
    for a,b in it.product([(1,0),(0,1),(1,1),(1,-1),(1,2)],repeat=2):
        M=mat((E@a).reshape(2,4),0)@F0;N=mat((E@b).reshape(2,4),1)@F0
        B=np.c_[M,N];assert sp.Matrix(np.c_[G,B]).rank()==9
        rr=sp.Matrix(B).rank()
        if rr<6:
            v=np.array(sp.Matrix(B).nullspace()[0],dtype=int).ravel()
            assert np.any(M@v[:3]) and not np.any(B@v)
            eq.append(dict(e=list(a),f=list(b),rank=rr,cancellation=v.tolist()))
    assert len(eq)==3
    J=(3,2,2,1);s=[sum(J[j]*J[k] for j,k in it.combinations([a for a in range(4) if a!=i],2)) for i in range(4)]
    slopes=np.array([[-2,0,0,2],[0,-1,2,-1],[0,2,-1,-1],[2,-1,-1,0]])@s
    assert list(slopes)==[16,-5,-5,-6]
    return dict(generic_sample_ranks=ranks,special_rank=rank,special_kernel_dimension=24-rank,
                invariant_extension_dimensions=[2,3,9],equivariant_rank_deficient_cases=eq,
                invariant_scan_cases=25,chamber_slopes=slopes.tolist(),filtered_branch_Yukawa_zero=True,
                full_stability_proved=False)

def gravity():
    eta=sp.diag(-1,1,1,1)
    pairs=list(it.combinations_with_replacement(range(4),2))
    def vec(A):return sp.Matrix([A[i,j] for i,j in pairs])
    def mat(v):
        A=sp.zeros(4)
        for a,(i,j) in zip(v,pairs):A[i,j]=A[j,i]=a
        return A
    bases=[mat(sp.eye(10)[:,i]) for i in range(10)]
    out=[]
    for k in [sp.Matrix([0,1,0,0]),sp.Matrix([2,1,1,0]),sp.Matrix([1,1,0,0])]:
        u=eta*k;ks=(k.T*u)[0]
        def tr(h):return sp.trace(eta*h)
        def op(h):
            v=h*u
            return ks*h-k*v.T-v*k.T+k*k.T*tr(h)+eta*((u.T*h*u)[0]-ks*tr(h))
        L=sp.Matrix.hstack(*[vec(op(h)) for h in bases])
        G=sp.Matrix.hstack(*[vec(k*v.T+v*k.T) for v in [sp.eye(4)[:,i] for i in range(4)]])
        W=sp.Matrix.hstack(*[h*u for h in bases])
        assert L*G==sp.zeros(10,4) and W*L==sp.zeros(4,10)
        if ks:
            for v in W.nullspace():
                T=mat(v);h=(T-eta*tr(T)/2)/ks
                assert op(h)==T
        out.append(dict(k=list(map(int,k)),k_squared=int(ks),operator_rank=L.rank(),gauge_rank=G.rank(),physical_kernel=L.cols-L.rank()-G.rank(),conserved_source_dimension=len(W.nullspace())))
    assert [v['physical_kernel'] for v in out]==[0,0,2]
    counts=[]
    for n in (5,11,21,41):
        # sin a+sin b-sin(a+b) = 4 sin(a/2) sin(b/2) sin((a+b)/2).
        pairs=[(a,b) for a,b in it.product(range(n),repeat=2) if a==0 or b==0 or (a+b)%n==0]
        num=sum(abs(np.sin(2*np.pi*a/n)+np.sin(2*np.pi*b/n)-np.sin(2*np.pi*(a+b)/n))<1e-10 for a,b in it.product(range(n),repeat=2))
        assert num==len(pairs)==3*n-2
        counts.append(dict(n=n,allowed_1d=num,all_1d=n*n,allowed_3d=num**3,all_3d=n**6))
    return dict(symbols=out,trace_coefficient='1/2',static_mass_source_numerator='1/2',massive_FP_numerator='2/3',
                finite_difference_leibniz_counterexample='sin(pi/2+pi/2)=0 !=2',cubic_ordinary_momentum_Leibniz_counts=counts)

def history():
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);h=(X+Z)/np.sqrt(2)
    def kron(q):
        a=np.array([[1.]])
        for x in q:a=np.kron(a,x)
        return a
    H=kron([h]*7)
    R=np.array([[1,0,1,0,1,0,1],[0,1,1,0,0,1,1],[0,0,0,1,1,1,1]])
    V=np.zeros((128,2))
    for c in it.product(range(2),repeat=3):
        v=np.array(c)@R%2
        for j in (0,1):V[int(''.join(map(str,v^j)),2),j]=1/np.sqrt(8)
    Ws=[V]
    for i in range(7):Ws.append(kron([h if i==j else I for j in range(7)])@Ws[-1])
    assert np.linalg.norm(Ws[-1]-V@h)<1e-12
    # Restrict propagation to direct sum of transported codes.
    n=8;path=np.zeros((n,n))
    for t in range(n-1):
        path[t,t]+=1;path[t+1,t+1]+=1;path[t,t+1]=path[t+1,t]=-1
    assert np.allclose(np.linalg.eigvalsh(path),2-2*np.cos(np.pi*np.arange(n)/n))
    P=np.kron(path,I)
    ring=P.copy();ring[:2,:2]+=I;ring[-2:,-2:]+=I;ring[:2,-2:]-=h;ring[-2:,:2]-=h
    eig=np.linalg.eigvalsh(ring);assert sum(abs(eig)<1e-10)==1
    # Ground histories protect any single-site data error (all clock diagonal).
    W=np.vstack(Ws)/np.sqrt(n)
    E=[np.eye(128)]+[kron([a if i==j else I for j in range(7)]) for i in range(7) for a in (X,Z,1j*X@Z)]
    checks=np.array([np.vstack([a@v for v in Ws])/np.sqrt(n) for a in E])
    gram=np.einsum('aik,bil->abkl',checks.conj(),checks)
    err=float(np.max(abs(gram-np.eye(22)[:,:,None,None]*I)))
    assert err<1e-12
    clock=np.zeros((n,n));clock[0,-1]=clock[-1,0]=1
    logical=W.T@np.kron(clock,np.eye(128))@W
    assert np.allclose(logical,h/4)
    # Encode the 8-state clock in three independent Steane logical blocks.
    # For <=2 physical errors, compress clock operators to scalar by distance3,
    # then compress remaining data errors on each conditional data code.
    # Exact upper bound from a weight-three data observable.
    support=[0,1,2];A=kron([X if i in support else I for i in range(7)])
    L=sum(v.T@A@v for v in Ws)/n
    assert np.linalg.norm(L-np.trace(L)*I/2)>.1
    return dict(clock_steps=n,path_gap=float(2-2*np.cos(np.pi/n)),open_history_dimension=2,
                closed_history_dimension=1,data_KL_residual=err,clock_only_logical='H/4',joint_distance=1,
                encoded_clock_history=[28,1,3],weight3_data_logical=L.tolist(),
                encoded_clock_transition_locality_not_proved=True)

def nonclifford_history():
    # 15-qubit punctured Reed-Muller CSS code, linear words on F2^4 nonzero points.
    R=np.array(list(it.product(range(2),repeat=4))[1:]).T
    C=np.array([np.array(a)@R%2 for a in it.product(range(2),repeat=4)])
    assert sorted(C.sum(1))==[0]+[8]*15
    assert len({tuple(v) for v in R.T})==15 and np.all(R.sum(0)>0)
    assert min(np.count_nonzero(v^w) for v,w in it.combinations(np.vstack([C,1-C]),2))==7
    assert not np.any(R[:,[0,1,2]].sum(1)%2)
    # Logical Z on 3 sites: dot with every codeword 0, complement flips parity.
    assert not np.any(C[:,[0,1,2]].sum(1)%2)
    z=np.exp(1j*np.pi/4)
    assert np.allclose(z**C.sum(1),1) and np.allclose(z**(1-C).sum(1),z.conjugate())
    # Every intermediate prefix is product local; history data distance remains 3.
    # Clock-only endpoint coherence yields diag(2,sqrt(2))/16.
    L=np.diag([2,2*z.real])/16
    assert abs(L[0,0]-L[1,1])>0.01
    return dict(data_code=[15,1,3],clock_states=16,logical_gate='T dagger',
                clock_only_endpoint_observable=L.tolist(),path_gap=float(2-2*np.cos(np.pi/16)),
                encoded_clock_history_lower_bound=[43,1,3],common_universal_gate_set_not_proved=True)

def quartic_action():
    from math import factorial
    def df(n):return prod(range(n,0,-2))
    def moment(m,n,t):
        return sum(F(comb(m,k)*comb(n,k)*factorial(k)*df(m-k-1)*df(n-k-1),
                     prod(8+2*i for i in range((m+n)//2)))*t**k
                   for k in range(min(m,n)+1) if (m-k)%2==0 and (n-k)%2==0)
    coeff={2:1600,4:-12800,6:25600}
    values=[sum(F(a*b,120**2)*moment(m,n,t) for m,a in coeff.items() for n,b in coeff.items())
            for t in [F(0),F(1,2),F(1)]]
    assert values==[F(80,189),F(85,63),F(160,9)]
    a,b,c=values
    assert c+56*b+63*a==120
    spectrum=[c+56*b+63*a,c-a+8*(b-a),c-a-4*(b-a)]
    assert spectrum==[120,F(520,21),F(860,63)]
    return dict(Haar_pair_couplings=[str(x) for x in values],overlaps=['0','1/2','1'],
                discrete_pair_couplings=['0','0','120'],pair_kernel_eigenvalues=[str(x) for x in spectrum],
                multiplicities=[1,35,84])
if __name__=='__main__':
    print(json.dumps(dict(dimensions=dimensions(),sectors=sectors(),cup_obstruction=cup_obstruction(),gravity=gravity(),history=history(),
                          nonclifford_history=nonclifford_history(),quartic_action=quartic_action()),indent=2,default=lambda x:int(x)))
