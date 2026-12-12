"""Singlet extension of E8 four-adjoint code; passive penalty and pair-swap entangler."""
from fractions import Fraction as F
from math import pi,sqrt,ceil
import numpy as np
from itertools import product,combinations
from scipy.linalg import eigh
import json

def run():
    # Hom(R,R^4) ≅ Inv(R^5). The fifth carrier is not a selected root,
    # it closes the carrier index using the invariant metric.
    dims=[1,248,3875,27000,30380];mult=[1,5,3,3,4]
    assert sum(mult)==16 and sum(dims)==248**2
    # Local pair twirl: P O P=sum_r Tr(P_r O)/d_r L_r;
    # two-block subsystem swap trace Tr((P_r⊗P_s)SWAP)=δ_rs d_r.
    comp=[[F(int(i==j),dims[i]) for j in range(5)] for i in range(5)]
    assert comp[0][0]==1 and max(comp[i][j] for i,j in product(range(5),repeat=2) if (i,j)!=(0,0))==F(1,248)
    # Direct phase via one Hadamard test of W², apply -1 on zero,
    # uncompute. Full state error <=2 |a|, endpoints exact. Four W calls.
    err=F(2,248);assert err<F(1,100)
    # Exact polynomial on chosen two-state logical subspace, or entire 16x16.
    # P0=(1+z)/2 and P_b as previous endpoint polynomial.
    def mul(p,q):
        r=[F(0)]*(len(p)+len(q)-1)
        for i,x in enumerate(p):
            for j,y in enumerate(q):r[i+j]+=x*y
        return r
    def poly(ds):
        p=[F(1,2),F(1,2)]
        for d in ds:
            b=F(1,d);p=mul(p,[F(1,4)/(1-b*b),(1-2*b*b)/(2*(1-b*b)),F(1,4)/(1-b*b)])
        assert min(p)>0 and sum(p)==1
        return dict(degree=len(p)-1,walk_queries=4*(len(p)-1),coefficients=list(map(str,p)))
    t=pi/(1+1/248);bound=2+3*t+t*t/2
    # Pair swap product is a Hermitian involution; energy penalty C_A+C_B normalized gap1.
    # On code diag(1,0,0,1/d), entangling angle t(1+1/d)=pi.
    # Exact low-dimensional independent test using four spin-half singlets.
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    def kron(xs):
        out=np.array([[1.]])
        for x in xs:out=np.kron(out,x)
        return out
    def spin(a,i,n):return kron([a/2 if j==i else I for j in range(n)])
    def total(n):
        return sum((sum(spin(a,i,n) for i in range(n)))@sum(spin(a,i,n) for i in range(n)) for a in (X,Y,Z))
    def swap(n,i,j):
        U=np.zeros((2**n,2**n))
        for m in range(2**n):
            y=m
            if ((m>>i)^(m>>j))&1:y^=(1<<i)|(1<<j)
            U[y,m]=1
        return U
    C=total(4);ev,V=eigh(C);P=V[:,abs(ev)<1e-10];assert P.shape==(16,2)
    _,U=eigh(P.conj().T@(np.eye(16)-swap(4,0,1))@P/2);P=P@U[:,::-1]
    B=np.kron(P,P);H0=(np.kron(C,np.eye(16))+np.kron(np.eye(16),C))/2
    S=swap(8,0,4)@swap(8,1,5);A=B.conj().T@S@B
    assert np.linalg.norm(A-np.diag([1,0,0,1/3]))<1e-12
    tt=pi/(1+1/3);goal=B@np.diag(np.exp(-1j*tt*np.array([1,0,0,1/3])))
    rows=[]
    for k in (4,16,64,256,1024):
        ev,V=eigh(k*H0+S);out=V@(np.exp(-1j*tt*ev)[:,None]*(V.conj().T@B))
        err0=float(np.linalg.norm(out-goal,2));leak=float(np.linalg.norm(out-B@(B.conj().T@out),2))
        bound0=(2+3*tt+tt*tt/2)/(k-1)
        assert err0<=bound0
        rows.append(dict(penalty=k,error=err0,leakage_amplitude=leak,rigorous_bound=bound0))
    return dict(code_dimension=16,carriers_per_block=5,parent='normalized total Casimir (gap 1), sum of two-body exchanges plus constant',
        pair_ranks=mult,compressed_double_swap=[[str(v) for v in row] for row in comp],
        approximate_endpoint=dict(walk_queries=4,error_bound=str(err),direct_phase_no_flag=True),
        exact_selected_qubits=poly([248]),exact_all_code=poly(dims[1:]),
        passive_gate=dict(time=t,rigorous_full_state_error_bound_numerator=bound,penalty_sufficient_for_point01=1+ceil(bound/.01)),
        SU2_comparator=rows,scope='5-adjoint singlet encoding; ideal 4-carrier cross double-swap Hamiltonian or controlled swaps/reflections, no hardware synthesis; passive protection costs large energy, pair interaction strengths supplied')
if __name__=='__main__':print(json.dumps(run(),indent=2))
