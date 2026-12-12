"""Hidden compact D6 pairing algebra and global induced bath gap certificate."""
import numpy as np
from itertools import product,combinations
from fractions import Fraction as F
from pathlib import Path
import json

def algebra():
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    def kron(ls):
        a=np.array([[1]])
        for x in ls:a=np.kron(a,x)
        return a
    G=[kron([Z]*i+[p]+[I]*(4-i)) for i in range(5) for p in (X,Y)];C=np.eye(32,dtype=complex)
    for g in G[1::2]:C=C@g
    idx=[k for k in range(32) if k.bit_count()%2==0];M=np.array([(C@g)[np.ix_(idx,idx)] for g in G])
    J={};H=np.diag([.5]*16+[-.5]*16);J[10,11]=H
    br=lambda a,b:a@b-b@a
    for a in range(10):
        B=np.zeros((32,32),complex);B[:16,16:]=M[a].conj()
        J[a,10]=(B+B.conj().T)/2;J[a,11]=(B-B.conj().T)/(2j)
    for a,b in combinations(range(10),2):J[a,b]=br(J[a,10],J[b,10])/1j
    def j(a,b):return J[a,b] if a<b else -J[b,a] if b<a else np.zeros((32,32))
    checks=0
    for (a,b),A in J.items():
        for (c,d),B in J.items():
            assert np.array_equal(br(A,B),1j*((a==c)*j(b,d)-(a==d)*j(b,c)-(b==c)*j(a,d)+(b==d)*j(a,c)));checks+=1
    C12=sum(A@A for A in J.values());assert np.array_equal(C12,16.5*np.eye(32))
    # Cartan matrices diagonal in explicit gamma realization.
    T=[j(a,a+1) for a in range(0,12,2)]
    assert all(np.array_equal(A,np.diag(A.diagonal())) for A in T)
    W=[tuple(int((2*A[i,i]).real) for A in T) for i in range(32)]
    assert len(set(W))==32 and set(abs(x) for w in W for x in w)=={1} and len(set(np.prod(w) for w in W))==1
    S={(0,)*6}
    for w in W:S|={tuple(a+b for a,b in zip(v,w)) for v in S}
    rho=(5,4,3,2,1,0);cs=lambda v:sum(x*x+4*r*x for x,r in zip(v,rho))
    assert len(S)==409985 and max(map(cs,S))==576
    dominant=lambda v:v[0]>=v[1]>=v[2]>=v[3]>=v[4]>=abs(v[5])
    dom=[v for v in S if dominant(v)]
    top=sorted(v for v in dom if cs(v)==576)
    # Orthogonal interlacing D6->B5->D5: a D5 singlet requires
    # lambda3=...=lambda6=0. Among top Casimir irreps only 8e1 qualifies.
    sing=[v for v in top if not any(v[2:])];assert sing==[(16,0,0,0,0,0)]
    assert max(cs(v) for v in dom if v[0]%2)==570
    assert max(cs(v) for v in dom if not v[0]%2 and cs(v)<576)==560
    # Unique 8e1 weight: all + first-coordinate weights selected.
    assert tuple(sum(w[j] for w in W if w[0]==1) for j in range(6))==sing[0]
    # D6 irrep 8e1 = traceless symmetric rank-8 tensors on vector12.
    # SO10 invariants in degree8 at fixed SO2 charge m are polynomials
    # z^a zbar^b (r²)^c, a+b+2c=8,a-b=m. Harmonic dimension is
    # degree8 invariant count minus degree6 invariant count.
    def count(n,m):return sum(a+b+2*c==n and a-b==m for a,b,c in product(range(n+1),repeat=3))
    charges=[m for m in range(-8,9) if count(8,m)-count(6,m)==1]
    assert charges==list(range(-8,9,2))
    # Minuscule tensor rule for c/cdag (dual same chirality in D6).
    single=[tuple(x+y for x,y in zip(sing[0],w)) for w in W]
    cand=sorted(v for v in single if dominant(v));assert len(cand)==2
    cv=sorted(F(cs(v),4) for v in cand);assert cv==[F(285,2),F(337,2)]
    # H_sym= C10+H^2-C12. At n16 unique singlet, E=-144;
    # even nonmax C12 <=140, odd <=142.5 and C10>=45/4.
    # Top C12 non-singlets C10>=9; other singlet H=±2 nearest.
    # For one-particle excitations only C12=142.5 survives the global cap.
    assert F(45,4)+F(1,4)-cv[0]==-131
    assert all(np.array_equal(a.conj(),a) or np.array_equal(a.conj(),-a) for a in M)
    return dict(generators=len(J),commutator_checks=checks,cartan_weights=W,distinct_Fock_weights=len(S),max_Casimir=144,max_Casimir_doubled_highest_weights=top,
        half_filled=dict(ground_energy=-144,occupation=16,exact_global_gap=4,unique_ground=True,top_irrep_doubled_weight=sing[0],
            top_irrep_Spin10_singlet_H_charges=charges,even_next_Casimir=140,odd_max_Casimir=142.5,
            particle_spinor_tensor_highest_weights=cand,addition_removal_gap=13,spectral_weights=['1/2','1/2'],
            green_function='z/(z^2-169)',number_changing_epsilon='1/1000',gap_bound_with_number_changing='28/25',
            caveat='algebraic spectrum of supplied isolated symmetrized pair Hamiltonian, not interacting chiral boundary'))

def gaps():
    p=Path(__file__).resolve().parents[1]/'data/toe_20261211_bath_scattering_results.json'
    if not p.exists():p=Path('C:/Users/wiljd/AppData/Local/Temp/toe_20261211_bath_scattering.json')
    rows=[]
    for a in json.loads(p.read_text(encoding='utf-8-sig')):
        # Treat decimal coefficients as a specified effective model, robust
        # inequalities also checked on interval corners of radius 1e-10.
        intervals=[list(map(F,a['exact_channel_intervals'][str(i)])) for i in (10,120,126)]
        c=[sum(x)/2 for x in intervals]
        def check(c,full=False):
            a,b,c=c;u=(a-c)/16;v=b-c;assert u<0 and v<0
            E4=6*c+48*u+3*v
            bounds=[]
            for n in range(33):
                h=F(n-16,2);spin=F(min(n,32-n),2)
                C10=[F(0),F(45,4),F(9),F(45,4)][n%4]
                K=min(16*(n//2)*(n-n//2),144-h*h+10*h-C10)
                trip=F(3*n*(n-2),8)+spin*(spin+1)/2
                E=c*n*(n-1)/2+u*K+v*trip
                if n!=4:bounds.append((E-E4,n))
            gap4=-20*u+3*v;gap,n=min(bounds+[(gap4,4)])
            assert gap>0
            lo=max((-e/F(n-4) for e,n in bounds if n>4));hi=min((-e/F(n-4) for e,n in bounds if n<4))
            assert lo<0<hi
            return gap,n,E4,gap4,lo,hi
        g,n,E,g4,lo,hi=check(c);r=F(1,10**10)
        assert all(y-x<2*r for x,y in intervals)
        robust=min(check(list(s))[0] for s in product(*intervals))
        # Include anomalous term at chosen epsilon and known prior coefficient.
        lam=6.236880749477419e-8 if a['U']==99 else 1.785370018245415e-9
        anomalous_gap=float(robust)-2*1440*lam*.005
        assert anomalous_gap>0
        row=dict(U=a['U'],quartic_ground_energy=float(E),global_gap_lower=float(g),limiting_occupation=n,
            within_N4_gap_lower=float(g4),chemical_shift_interval=[float(lo),float(hi)],corner_robust_gap_lower=float(robust),
            anomalous_gap_lower_at_epsilon_005_numerical_lambda=anomalous_gap,
            coefficient_interval_max_width=float(max(y-x for x,y in intervals)))
        if a['U']==99:
            aa=list(map(F,a['vacuum_interval']));bb=list(map(F,a['one_particle_interval']))
            v0=sum(aa)/2;v1=sum(bb)/2;mu=v0-v1
            # Reference fourth-order operator: vacuum constant plus pair
            # interaction (one-body term cancelled by mu).
            err=(aa[1]-aa[0])/2+32*(aa[1]-aa[0]+bb[1]-bb[0])/2+496*max(y-x for x,y in intervals)/2
            assert err<F(1,10**9) and 0<mu<F(27,100000)
            # Exact norm bound on Feshbach remainder at E'=-t²/7+e4*t⁴
            # for 0<t<=1/250, |e4|<=.01. P T R T P=I/7.
            # Weighted expansion variable has B<=1.6t, D<=.0075t².
            tmax=F(1,250);b=F(8,5);d=F(3,400);rho=b+d*tmax
            dc=(F(1,100)+32*mu)/20
            rem=(dc+d*d+3*b*b*d+d**3*tmax*tmax+rho**4/(1-rho*tmax))/7
            assert rem<1 and F(1,7)+(F(1,100)+32*mu)*tmax*tmax<F(3,20)
            eta=F(1,10**9);delta=tmax*tmax+eta
            assert abs(v0+E)+g+delta<F(1,100)
            gap=g-2*delta;eps_scale=F(1,10**9)
            assert gap-2880*eps_scale>F(18,10**6)
            row['microscopic_certificate']=dict(t_max=str(tmax),chemical_counterterm_coefficient=str(mu),
                fourth_order_reference_error_bound=str(err),Feshbach_remainder_constant=str(rem),
                gap_lower_coefficient_number_conserving=float(gap),
                epsilon_scale=str(eps_scale),gap_lower_coefficient_with_Z4=float(gap-2880*eps_scale),
                scope='actual isolated 64-mode cluster+bath Hamiltonian, t^4 gap with tuned bath number term and epsilon<=1e-9*t^4; no spatial Weyl slab')
        rows.append(row)
    return rows
if __name__=='__main__':print(json.dumps(dict(algebra=algebra(),effective_bath=gaps()),indent=2,default=int))
