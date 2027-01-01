"""Exact finite nonlinear matrix constraints, dynamic half-density and multi-clock flat transport."""
import math,json,itertools as it
from pathlib import Path
import numpy as np
import sympy as s
from scipy.linalg import expm

def tr(X):return s.expand(s.trace(X))
def ac(A,B):return (A*B+B*A).applyfunc(s.expand)
def comm(A,B):return (A*B-B*A).applyfunc(s.expand)
def eq(A,B):return (A-B).applyfunc(s.simplify)==s.zeros(*A.shape)
def exact_matrices(n):
    # actual complex Hermitian integer matrices, not just commuting diagonal controls
    I=s.I
    L=s.zeros(n);P=s.zeros(n);N=s.zeros(n);M=s.zeros(n);A=s.zeros(n)
    for i in range(n):
        for j in range(i,n):
            for k,X in enumerate((L,P,N,M)):
                x=(i+2)*(j+3)+k*(i-j+2)
                if i==j:X[i,i]=x
                else:X[i,j]=x+I*((i+1)*(k+2)-j);X[j,i]=s.conjugate(X[i,j])
            if i==j:A[i,j]=I*(i+1)
            else:A[i,j]=1+i+2*j+I*(i-j);A[j,i]=-s.conjugate(A[i,j])
    # Make L positive by sum-square plus identity where needed, exact.
    L=(L*L+s.eye(n)).applyfunc(s.expand)
    return L,P,N,M,A

def powers(L,d):
    rows=[s.eye(L.rows)]
    for i in range(d):rows.append((rows[-1]*L).applyfunc(s.expand))
    return rows
def poly_gradient(L,N,d):
    if d==0:return s.zeros(L.rows)
    P=powers(L,d-1)
    return sum(((P[i]*N*P[d-1-i]).applyfunc(s.expand)for i in range(d)),s.zeros(L.rows)).applyfunc(s.expand)
def divided_second_matrix(L,N,M,d):
    # anti-Hermitian structure A' from f(x)=x^d; f^[2] is complete homogeneous degree d-2.
    n=L.rows
    if d<2:return s.zeros(n)
    out=s.zeros(n);P=powers(L,d-2)
    for i in range(d-1):
        for j in range(d-1-i):
            k=d-2-i-j
            out+=(P[i]*(M*P[j]*N-N*P[j]*M)*P[k]).applyfunc(s.expand)
    return out.applyfunc(s.expand)
def matrix_algebra():
    rows=[]
    for n in (2,3,4):
        L,P,N,M,A=exact_matrices(n);F=P*P/2-powers(L,3)[3]
        assert eq(L,L.H) and eq(P,P.H)
        D=lambda B:tr(P*comm(B,L))
        # Exact full nonlinear HH for general polynomial potentials degrees 0..6.
        for d in range(7):
            UN=poly_gradient(L,N,d);UM=poly_gradient(L,M,d)
            # {H_N,H_M}=Tr gradL_N gradP_M - gradP_N gradL_M
            bracket=tr(UN*ac(M,P)/2-ac(N,P)*UM/2)
            C=divided_second_matrix(L,N,M,d)/2
            assert eq(C,-C.H)
            assert s.simplify(bracket-D(C))==0
            if d==3:
                B=M*L*N-N*L*M;K=comm(M,N)
                assert eq(C,(B+K*L+L*K)/2)
            LD=comm(A,L);PD=comm(A,P)
            # variation {H_N,D_A} from full canonical action
            cov=tr(UN*LD+ac(N,P)*PD/2)
            Fd=(P*P/2+powers(L,d)[d]).applyfunc(s.expand)
            assert s.simplify(cov-tr(comm(N,A)*Fd))==0
            rows.append(dict(n=n,degree=d,HH=str(s.expand(bracket)),DH_covariant=True,structure_antiHermitian=True))
        AA=s.I*N # anti-Hermitian additional rotation
        # canonical derivatives of D_A: grad_P=[A,L], grad_L=[P,A].
        dd=tr(comm(P,A)*comm(AA,L)-comm(A,L)*comm(P,AA))
        assert s.simplify(dd-D(comm(A,AA)))==0
    return dict(tests=len(rows),polynomial_brackets=rows,proof='f^[2] yields A_ij via divided differences; all Hermitian lapses')
def regular_constraint():
    rows=[]
    for n in (2,3,4,5):
        # simple positive L diagonal eigenvalues i², so Π_i=±√2 i³ on negative cubic shell.
        for signs in it.product((-1,1),repeat=n):
            lam=np.array([(i+1)**2 for i in range(n)],float);pp=np.sqrt(2)*np.array(signs)*lam**1.5
            # differential normal generators δL={N,Π}/2 on n² real Hermitian directions.
            vals=[(pp[i]+pp[j])/2 for i in range(n)for j in range(i,n)for _ in range(1 if i==j else 2)]
            assert min(abs(x)for x in vals)>1e-10 and len(vals)==n*n
            rows.append(dict(n=n,signs=signs,rank=n*n,min_singular=float(min(abs(x)for x in vals))))
    # Exact shell evolution under identity lapse: dot L=Π, dot Π=3 L².
    # One negative branch L=2/(t+c)^2; dotPi=12/(t+c)^4=3 L².
    t=s.symbols('t',positive=True);l=2/t**2;p=s.diff(l,t)
    assert s.simplify(p*p/2-l**3)==0 and s.simplify(s.diff(p,t)-3*l*l)==0
    # generating function p_i=grad_i S, exact Hessian on diagonal simple branch; conjugation-invariant gradient by spectral calculus.
    x=s.symbols('x',positive=True);assert s.diff(2*s.sqrt(2)*x**s.Rational(5,2)/5,x)==s.sqrt(2)*x**s.Rational(3,2)
    return dict(branch_tests=len(rows),rows=rows,generic_surface_dimension='n^2',generic_reduced_dimension=0,
                example_L='2/t^2',example_Pi='-4/t^3')
def coupled_metric():
    n=3
    L,P,_,_,AA=exact_matrices(n)
    # use real SPD metric and symmetric real canonical variables
    L=s.re(L).applyfunc(s.expand);P=s.re(P).applyfunc(s.expand);N=s.diag(1,2,4);M=s.diag(3,-1,2);q=s.Matrix([1,-2,3]);p=s.Matrix([2,1,-1]);Q=q*q.T
    def grads(N):
        # a=1,b=3 => H_L=Tr N(Π²/2+L³)
        gp=N*p;gq=ac(L,N)*q/2
        gP=ac(N,P)/2;gL=poly_gradient(L,N,3)+ac(N,Q)/4
        return gq,gp,gL,gP
    gq,gp,gL,gP=grads(N);hq,hp,hL,hP=grads(M)
    bracket=(gq.T*hp-gp.T*hq)[0]+tr(gL*hP-gP*hL)
    B=M*L*N-N*L*M;A=B/2
    Dm=(p.T*A*q)[0];Dl=tr(P*comm(A,L))
    assert s.simplify(bracket-Dm-Dl)==0
    # check cross cancellation explicitly for commuting N,M
    cross=tr(ac(N,Q)*ac(M,P)/8-ac(M,Q)*ac(N,P)/8);assert s.simplify(cross)==0
    # D,H covariance with dynamical L under SO: derivative w.r.t. L precisely restores missing contribution.
    A0=s.Matrix([[0,1,0],[-1,0,1],[0,-1,0]])
    # {H_N,D_A}=dH_N along action.
    matter_fixed=(gq.T*A0*q+gp.T*A0*p)[0]
    L_advection=tr(ac(N,Q)/4*comm(A0,L))
    expected=((p.T*comm(N,A0)*p)[0]/2+(q.T*ac(L,comm(N,A0))*q)[0]/4)
    assert s.simplify(matter_fixed+L_advection-expected)==0
    assert L_advection!=0
    # noncommuting lapses cross term nonzero; explicit anomaly
    M2=s.Matrix([[1,2,0],[2,3,1],[0,1,2]])
    anomaly=tr(ac(N,Q)*ac(M2,P)/8-ac(M2,Q)*ac(N,P)/8)
    assert anomaly==tr(P*comm(comm(M2,N),Q))/8 and anomaly!=0
    return dict(commuting_HH=str(bracket),D_matter=str(Dm),D_metric=str(Dl),cross='0',
                missing_D_if_frozen=str(Dl),frozen_DH_defect=str(matter_fixed-expected),
                dynamic_DH_repair=str(L_advection),noncommuting_lapse_cross_anomaly=str(anomaly))
def halfdensity():
    # Odd periodic nearest-neighbor lines: map site v to edge weights v_i+v_j invertible.
    rings=[]
    for n in (3,5,7,9,11):
        B=s.zeros(n)
        for i in range(n):B[i,i]=1;B[i,(i+1)%n]=1
        assert B.det()==2
        rings.append(dict(n=n,det=2,isolated_edge_generators=n,full_so_closure=n*(n-1)//2))
    # Exact commutator connected graph pair rotations generate all spatial edges (3D cubic q3).
    cells=list(it.product(range(3),repeat=3));idx={x:i for i,x in enumerate(cells)};N=len(cells)
    edges=set()
    for x in cells:
        for a in range(3):
            y=list(x);y[a]=(y[a]+1)%3;edges.add(tuple(sorted((idx[x],idx[tuple(y)]))))
    es=set(edges);rounds=[len(es)]
    while True:
        new=set()
        for i,j in es:
            for k,l in es:
                if len({i,j}&{k,l})==1:new.add(tuple(sorted(({i,j}|{k,l})-({i,j}&{k,l}))))
        if new<=es:break
        es|=new;rounds.append(len(es))
    assert len(es)==N*(N-1)//2
    # Positive density ρ=ψ², exact current continuity and convergence of half-density vector representation.
    rows=[]
    for n in (17,33,65,129):
        h=2*np.pi/n;x=np.arange(n)*h
        D=np.zeros((n,n))
        for i in range(n):D[i,(i+1)%n]=1/(2*h);D[i,(i-1)%n]=-1/(2*h)
        v=.4+.25*np.sin(x)-.16*np.cos(2*x);vp=.25*np.cos(x)+.32*np.sin(2*x)
        psi=1+.21*np.cos(x)+.17*np.sin(2*x);psip=-.21*np.sin(x)+.34*np.cos(2*x)
        A=np.diag(v)@D/2+D@np.diag(v)/2
        vel=A@psi;rho=psi**2;j=2*psi[:,None]*A*psi[None,:]
        assert np.max(abs(A+A.T))<1e-12 and np.max(abs(j+j.T))<1e-12
        assert np.max(abs(j.sum(axis=1)-2*psi*vel))<1e-12
        target=2*psi*v*psip+vp*rho
        # Ordinary scalar evolution misses divergence term exactly in continuum.
        scalar_wrong=2*psi*v*psip
        rows.append(dict(n=n,half_density_error=float(np.max(abs(vel-v*psip-.5*vp*psi))),
                         density_error=float(np.max(abs(2*psi*vel-target))),total_current=float(j.sum()),
                         ordinary_scalar_wrong_error=float(np.max(abs(scalar_wrong-target))),
                         norm_conservation_residual=float(abs(rho.sum()-(expm(.4*A)@psi@ (expm(.4*A)@psi))))))
    assert rows[-1]['density_error']<.002
    return dict(odd_cycle=rings,cubic_q3_sites=N,initial_edges=len(edges),closure_rounds=rounds,continuity=rows)
def multi_clock():
    # Native pair direction disagreement penalties on a 5-qubit chain, alternating X/Z.
    n=5;D=2**n;I2=np.eye(2);X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);Y=np.array([[0,-1j],[1j,0]])
    def kron(A):
        a=np.array([[1.]])
        for v in A:a=np.kron(a,v)
        return a
    P=[];h=[]
    for j in range(n-1):
        a=X if j%2==0 else Z
        pp=kron([a if i in (j,j+1) else I2 for i in range(n)])
        P.append(pp);h.append((np.eye(D)-pp)/2)
    t=np.array([.4,.7,.5,.6]);delta=[.31,.23,.19,.27]
    def U(T):
        A=np.eye(D,dtype=complex)
        for i,u in enumerate(T):A=A@expm(-1j*u*h[i])
        return A
    def Hs(T):
        A=np.eye(D,dtype=complex);out=[]
        for i,u in enumerate(T):
            out.append(A@h[i]@A.conj().T);A=A@expm(-1j*u*h[i])
        return out
    hs=Hs(t);flat=[];bare=[];naive=[];exactloops=[]
    eps=1e-6
    for i,j in it.combinations(range(len(t)),2):
        ei=np.eye(len(t))[i];ej=np.eye(len(t))[j]
        di=(Hs(t+eps*ei)[j]-Hs(t-eps*ei)[j])/(2*eps)
        dj=(Hs(t+eps*ej)[i]-Hs(t-eps*ej)[i])/(2*eps)
        C=hs[i]@hs[j]-hs[j]@hs[i]
        flat.append(float(np.linalg.norm(-1j*(di-dj)+C,2)))
        bare.append(float(np.linalg.norm(h[i]@h[j]-h[j]@h[i],2)))
        wi=expm(-1j*delta[i]*h[i]);wj=expm(-1j*delta[j]*h[j])
        naive.append(float(np.linalg.norm(wi@wj-wj@wi,2)))
        def link(T,k):
            ep=np.eye(len(t))[k]*delta[k];return U(T+ep)@U(T).conj().T
        Lij=link(t+delta[i]*ei,j)@link(t,i)
        Lji=link(t+delta[j]*ej,i)@link(t,j)
        exactloops.append(float(np.linalg.norm(Lij-Lji,2)))
    assert max(flat)<1e-8 and max(exactloops)<1e-10
    # Exact analytic longest string magnitude from sequential anticommuting neighbors.
    longest=P[-1].astype(complex)
    for i in range(len(P)-2,-1,-1):longest=1j*P[i]@longest
    # each conjugation chosen sin branch; its Hilbert-Schmidt coefficient magnitude
    c=float(abs(np.trace(longest.conj().T@hs[-1]))/D);expected=.5*float(np.prod(np.sin(t[:-1])))
    assert abs(c-expected)<1e-12
    # physical support measured by commutators with endpoint single-qubit Pauli probes.
    endpoint=max(np.linalg.norm(hs[-1]@kron([a]+[I2]*(n-1))-kron([a]+[I2]*(n-1))@hs[-1],2)for a in (X,Y,Z))
    assert endpoint>1e-6
    return dict(qubits=n,local_penalties=len(h),bare_commutator_norms=bare,dressed_curvature_residual=max(flat),
                naive_step_mismatch=max(naive),flat_link_plaquette_residual=max(exactloops),longest_string_coefficient=c,
                expected_longest_string=expected,dressed_endpoint_commutator=float(endpoint))

if __name__=='__main__':
    z=dict(status='PASS',matrix=matrix_algebra(),regular=regular_constraint(),coupled=coupled_metric(),half_density=halfdensity(),clock=multi_clock())
    Path(__file__).with_suffix('.json').write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
