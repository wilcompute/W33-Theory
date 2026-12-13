"""Exact-in-time sourced TT wave action on changing-curvature FLRW, and spin/SUSY comparator."""
import itertools as it,json
from collections import Counter
import numpy as np
from scipy.integrate import quad
from scipy.linalg import block_diag
def gravity():
    k=1.7
    def basis(t):
        z=k*t;s,c=np.sin(z),np.cos(z)
        V=np.array([[c-s/z,s+c/z],[k*(-s-c/z+s/z**2),k*(c-s/z-c/z**2)]])
        # a=t², h=v/a, p=a v'-a'v.
        return np.array([[1/t**2,0],[-2*t,t**2]])@V
    def part(t):return np.array([t/10,t**4/10])
    def J(t):return (4*t**3+k*k*t**5)/10
    def transfer(a,b):
        T=basis(b)@np.linalg.inv(basis(a));d=part(b)-T@part(a)
        return T,d
    def action(a,b):
        T,d=transfer(a,b);A,B=T[0];C,D=T[1]
        H=np.array([[A,-1],[-1,D]])/B
        l=np.array([d[0]/B,d[1]-D*d[0]/B])
        # Zero-endpoint classical path; S_on=1/2 int J h.
        p0=-d[0]/B
        co=np.linalg.solve(basis(a),np.array([0,p0])-part(a))
        c=quad(lambda t:J(t)*(basis(t)[0]@co+part(t)[0])/2,a,b,epsabs=1e-12)[0]
        return H,l,c,B
    H,l,c,B=action(1,1.7)
    records=[]
    for t in np.linspace(1.05,1.65,13):
        h1,l1,c1,B1=action(1,t);h2,l2,c2,B2=action(t,1.7)
        A=np.zeros((3,3));A[:2,:2]+=h1;A[1:,1:]+=h2
        b=np.r_[l1,0]+np.r_[0,l2]
        ids=[0,2];K=A[np.ix_(ids,ids)]-np.outer(A[ids,1],A[1,ids])/A[1,1]
        ll=b[ids]-A[ids,1]*b[1]/A[1,1]
        cc=c1+c2-b[1]**2/(2*A[1,1])
        T,d=transfer(1,1.7);T1,d1=transfer(1,t);T2,d2=transfer(t,1.7)
        er=max(np.linalg.norm(K-H),np.linalg.norm(ll-l),abs(cc-c),np.linalg.norm(T2@T1-T),np.linalg.norm(T2@d1+d2-d),abs(B1*B2*A[1,1]-B),abs(np.linalg.det(T)-1))
        records.append(float(er))
    assert max(records)<1e-9
    # Physical TT projector in 3-space.
    n=np.array([1,2,3],float);n/=np.linalg.norm(n);P=np.eye(3)-np.outer(n,n)
    pairs=list(it.combinations_with_replacement(range(3),2))
    E=[]
    for i,j in pairs:
        M=np.zeros((3,3));M[i,j]=M[j,i]=1 if i==j else 1/np.sqrt(2);E.append(M)
    T=np.array([[np.sum(a*(P@b@P-P*np.trace(P@b)/2)) for b in E] for a in E])
    assert np.linalg.matrix_rank(T,tol=1e-12)==2 and np.linalg.norm(T@T-T)<1e-12
    return dict(scale_factor='eta^2',curvature_scalar='12/eta^6 (flat FLRW, conventional sign)',source='(4 eta^3+k^2 eta^5)/10',
                k=k,interval=[1,1.7],H=H.tolist(),linear=l.tolist(),constant=c,
                split_tests=len(records),max_gluing_residual=max(records),TT_rank=2,source_and_prefactor_gluing=True,
                scope='linear tensor perturbation on prescribed dust FLRW, overall gravitational normalization absorbed; not nonlinear backreacting perfect Regge action')
def spin():
    # SU2^4 characters: 8=(2,2,1,1)+(1,1,2,2).
    W=[(a,b,0,0) for a,b in it.product((-1,1),repeat=2)]+[(0,0,a,b) for a,b in it.product((-1,1),repeat=2)]
    H=Counter(tuple(sum(W[i][j] for i in m) for j in range(4)) for m in it.combinations_with_replacement(range(8),3))
    dec={}
    for w in it.product(range(4),repeat=4):
        n=sum((-1)**sum(z)*H[tuple(v+2*b for v,b in zip(w,z))] for z in it.product((0,1),repeat=4))
        if n:dec[w]=n
    assert all(n>0 for n in dec.values()) and sum(np.prod([x+1 for x in w])*n for w,n in dec.items())==120
    mult=[sum(n*np.prod([x+1 for x in w[1:]]) for w,n in dec.items() if w[0]==k) for k in range(4)]
    assert mult==[24,22,12,4]
    # Ordinary massive N=1 multiplets with superspin 0,1/2,1.
    M=np.array([[2,1,0],[1,2,1],[0,1,2],[0,0,1]])
    nums=np.array([10,4,4]);assert np.array_equal(M@nums,mult)
    # Refined obstruction: R_{3/2} is (4,1,1); R_1 must contain 2 copies.
    key=(3,0,0);r3=dec.get((3,*key),0);r1=dec.get((2,*key),0)
    assert (r3,r1)==(1,0)
    # Explicit massive-rest supersymmetry on abstract 120 states.
    # Fock with two creation modes, parity, and superspin spectators.
    F=[]
    for i in range(2):
        C=np.zeros((4,4))
        for x in range(4):
            if not (x>>i)&1:C[x|1<<i,x]=(-1)**((x&((1<<i)-1)).bit_count())
        F.append(C)
    Q=[block_diag(*[np.sqrt(2)*np.kron(c,np.eye(j+1)) for j,n in enumerate(nums) for _ in range(n)]) for c in F]
    assert Q[0].shape==(120,120)
    err=0
    for i,j in it.product(range(2),repeat=2):
        err=max(err,np.linalg.norm(Q[i]@Q[j]+Q[j]@Q[i]),np.linalg.norm(Q[i]@Q[j].T+Q[j].T@Q[i]-2*(i==j)*np.eye(120)))
    assert err<1e-12
    return dict(SU2_four_branching=[dict(highest_weights=list(w),multiplicity=n) for w,n in sorted(dec.items())],
                spin_multiplicities=list(map(int,mult)),bosonic_dimensions=60,fermionic_dimensions=60,
                abstract_massive_N1_multiplets={'superspin0':10,'superspin1/2':4,'superspin1':4},CAR_residual=float(err),
                full_internal_singlet_supercharges_possible=False,obstruction='spin3/2 internal (4,1,1) lacks required spin1 partners',
                scope='representation-level rest-frame construction, not physical spin-statistics, super-Poincare field theory, or dynamics')
if __name__=='__main__':print(json.dumps(dict(gravity=gravity(),spin=spin()),indent=2,default=int))
