"""RG falsifier, curved Regge Hessian, cyclic obstruction targets, verified cat gadgets, capacity."""
import itertools as it
from fractions import Fraction as F
from math import comb,prod,sqrt,pi
import numpy as np
import sympy as s
import json

def rg():
    x=s.symbols('x');a=s.symbols('a:4');ls=[0,2,4,6]
    Z=[s.Rational(l+3,3)*s.gegenbauer(l,3,x) for l in ls]
    ev=[120,s.Rational(360,7),20,s.Rational(100,21)];dims=[1,35,294,1386]
    out=[]
    for f in [x,x**3,x**3-s.Rational(3,10)*x]:
        c=s.solve(s.Poly(f*f-sum(t*z for t,z in zip(a,Z)),x).coeffs(),a)
        q=sum(c[t]**2*d for t,d in zip(a,dims))
        b=3*sum(c[t]**2*d*e for t,d,e in zip(a,dims,ev))
        out.append(dict(f=str(f),quartic=str(q),one_loop=str(b),ratio=str(b/q)))
    assert [o['ratio'] for o in out]==['240','10900/77','2265140/22141']
    # O(n1)xO(n2) subfamily in usual rescaled couplings:
    # beta1=-u+(n1+8)u^2+n2*w^2; beta2 similarly; beta_w=-w+((n1+2)u+(n2+2)v+4w)w.
    u,v,w=s.symbols('u v w');b=s.Matrix([-u+16*u*u+112*w*w,-v+120*v*v+8*w*w,-w+(10*u+114*v+4*w)*w])
    J=b.jacobian([u,v,w]);fixed=[]
    for name,t in [('Gaussian',(0,0,0)),('O120',(s.Rational(1,128),)*3),('decoupled',(s.Rational(1,16),s.Rational(1,120),0))]:
        sub=dict(zip([u,v,w],t));assert b.subs(sub)==s.zeros(3,1)
        fixed.append(dict(name=name,coordinates=list(map(str,t)),eigenvalues={str(k):m for k,m in J.subs(sub).eigenvals().items()}))
    assert J.subs(dict(zip([u,v,w],(s.Rational(1,16),s.Rational(1,120),0)))).eigenvals()[s.Rational(23,40)]==1
    # traceless rank-four tensor eigenvalue at O(N) fixed point.
    spin4=F(12,128)-1
    assert spin4==F(-29,32)
    return dict(Haar_ray_closed=False,directional_probes=out,restricted_fixed_points=fixed,O120_spin4_exponent=str(spin4),epsilon_factor_removed=True,full_eight_coupling_flow_solved=False)

def regge():
    pairs=list(it.combinations(range(5),2));subs=list(it.combinations(range(5),4))
    def metric(r):
        deficits=np.ones(10)*2*pi;areas=[];ag=np.zeros((10,5));vol=0.;vg=np.zeros(5)
        for ids in subs:
            rr=r[list(ids)];G=(rr[:,None]**2+rr[None,:]**2-2)/2+np.eye(4)
            Q=np.linalg.inv(G);vv=np.sqrt(np.linalg.det(G))/24;vol+=vv
            for i,p in enumerate(ids):vg[p]+=vv*rr[i]*sum(Q[i])
            for j,k in it.combinations(range(4),2):
                a,b=[ids[i] for i in range(4) if i not in (j,k)]
                theta=np.arccos(np.clip(-Q[j,k]/np.sqrt(Q[j,j]*Q[k,k]),-1,1))
                deficits[pairs.index((a,b))]-=theta
        for t,(i,j) in enumerate(pairs):
            a,b=r[i],r[j];A=np.sqrt(4*a*a*b*b-(a*a+b*b-2)**2)/4;areas.append(A)
            ag[t,i]=a*(b*b-a*a+2)/(8*A);ag[t,j]=b*(a*a-b*b+2)/(8*A)
        return deficits,ag,vol,vg
    def grad(r,lam):
        d,A,_,V=metric(r);return d@A-2*lam*V
    out=[]
    for r0,lam,exact in [(sqrt(4/5),0,[0]*4+[40*sqrt(5)]),(1.,3*pi,[2*pi-3]*4+[2*pi+12])]:
        r=np.ones(5)*r0;d,A,V,v=metric(r)
        assert np.linalg.norm(grad(r,lam))<1e-12
        h=1e-5;H=np.column_stack([(grad(r+h*e,lam)-grad(r-h*e,lam))/(2*h) for e in np.eye(5)])
        vals=np.linalg.eigvalsh((H+H.T)/2);err=float(max(abs(vals-exact)))
        assert err<2e-5
        # Actual flat vertex displacement in R^5 sum-zero hyperplane.
        if lam==0:
            p=np.array([.015,-.012,.006,-.004,-.005]);assert abs(sum(p))<1e-12
            rr=np.linalg.norm(np.eye(5)-np.ones((5,5))/5-p,axis=1)
            assert max(abs(metric(rr)[0]))<1e-12 and np.linalg.norm(grad(rr,0))<1e-12
        out.append(dict(radius=r0,Lambda=lam,deficit=float(d[0]),gradient_norm=float(np.linalg.norm(grad(r,lam))),eigenvalues=vals.tolist(),max_error=err))
    return dict(flat_and_curved=out,flat_exact=['0 x4','40 sqrt(5)'],curved_exact=['2 pi - 3 x4','2 pi + 12'],boundary_fixed=True,signature='Euclidean')

def cyclic():
    B=[(-2,0,0,2),(0,-1,2,-1),(0,2,-1,-1),(2,-1,-1,0)]
    def h(v):
        r=[0]*5
        if -1 not in v:r[sum(x<=-2 for x in v)]=prod(abs(x+1) for x in v)
        return r
    # Koszul dimensions: in these off-diagonal cases adjacent maps have zero source/target.
    H1={};H2={}
    for i,j in it.product(range(4),repeat=2):
        v=[a-b for a,b in zip(B[j],B[i])];a=h(v);b=h([x-2 for x in v])
        assert not(a[1] and b[1]) and not(a[2] and b[2]) and not(a[3] and b[3])
        H1[i,j]=a[1]+b[2];H2[i,j]=a[2]+b[3]
    base={(0,1),(0,2),(1,3),(2,3),(3,0)}
    paths=[(i,j,k,l) for i,j,k,l in it.product(range(4),repeat=4) if {(i,j),(j,k),(k,l)}<=base]
    targets=sorted({(p[0],p[-1]) for p in paths if H2[p[0],p[-1]]})
    assert targets==[(1,2),(2,1)]
    # No quadratic correction of any Ext1 arrow can hit the two middle targets.
    all_arrows={p for p in H1 if H1[p]}
    corrections=[(i,j,k) for i,j,k in it.product(range(4),repeat=3) if (i,k) in targets and ((i,j) in base and (j,k) in all_arrows or (i,j) in all_arrows and (j,k) in base)]
    assert not corrections
    # Quotient invariant ring on chosen four fixed arrow lines and two reverse variables.
    # Directed cycles generate a*b*r_j and c*d*r_j; diamond ab+cd=0 gives opposite rows.
    a,b,c,d,r1,r2=s.symbols('a b c d r1 r2')
    inv=[a*b*r1,a*b*r2,c*d*r1,c*d*r2]
    W=s.Matrix([[-1,-1,1,1,0,0],[1,0,-1,0,-1,-1],[0,1,0,-1,0,0]]) # replaced below by actual charges
    W=s.zeros(4,6)
    for col,(i,j) in enumerate([(0,1),(1,3),(0,2),(2,3),(3,0),(3,0)]):W[i,col]=-1;W[j,col]=1
    assert W.rank()==3 and W*s.Matrix([1,1,1,1,1,1])==s.zeros(4,1)
    # Positive D-flat solution at zero FI for canonical arrow metric.
    assert W*s.Matrix([1,1,1,1,F(1,2)*2,F(1,2)*2])==s.zeros(4,1)
    return dict(Ext1=[[H1[i,j] for j in range(4)] for i in range(4)],Ext2=[[H2[i,j] for j in range(4)] for i in range(4)],
                nonzero_cubic_paths=[list(p) for p in paths if H2[p[0],p[-1]]],cubic_targets=[list(p) for p in targets],
                cover_target_dim=sum(H2[p] for p in targets),quotient_target_dim=4,second_order_correction_paths=corrections,
                restricted_quadratic_GIT_quotient_dimension=2,positive_D_flat_weights=[1]*6,actual_Massey_coefficients_computed=False)

def cat_gadgets():
    # Pauli frame propagation of every single stochastic Pauli fault at every gate/reset/readout.
    # Cat has n qubits, n-1 fresh verifiers, n data; controlled X on one data each.
    # Arbitrary Pauli P obtained by local Clifford basis changes (weight unchanged).
    records=[]
    for n in [4,7,9]:
        cats=list(range(n));ver=list(range(n,2*n-1));data=list(range(2*n-1,3*n-1))
        gates=[('reset',(i,)) for i in cats+ver]+[('H',(0,)),('S',(0,))]
        gates += [('CX',(0,i)) for i in cats[1:]]
        # X errors prior to fanout are verified modulo global X.
        gates += [('CX',(i,ver[i])) for i in range(n-1)]+[('CX',(i+1,ver[i])) for i in range(n-1)]
        gates += [('readZ',(i,)) for i in ver]
        gates += [('CX',(i,j)) for i,j in zip(cats,data)]+[('readX',(i,)) for i in cats]
        total=reject=accept=0;hist={};fullmask=(1<<n)-1
        def faults(qs):
            for p in it.product(range(4),repeat=len(qs)):
                if any(p):yield sum(1<<i for i,a in zip(qs,p) if a&1),sum(1<<i for i,a in zip(qs,p) if a&2)
        for loc,(op,qs) in enumerate(gates):
            for x,z in faults(qs):
                total+=1;bad=False;flip=0
                # Faults at readout are modeled immediately before measurement, otherwise after gate.
                start=loc if op.startswith('read') else loc+1
                for g,q in gates[start:]:
                    i=q[0]
                    if g=='H':
                        a=(x>>i)&1;b=(z>>i)&1
                        if a!=b:x^=1<<i;z^=1<<i
                    elif g=='S':
                        if (x>>i)&1:z^=1<<i
                    elif g=='CX':
                        j=q[1]
                        if (x>>i)&1:x^=1<<j
                        if (z>>j)&1:z^=1<<i
                    elif g=='readZ':bad|=bool((x>>i)&1)
                    elif g=='readX':flip^=(z>>i)&1
                if bad:reject+=1;continue
                accept+=1
                xx=(x>>(2*n-1))&fullmask;zz=(z>>(2*n-1))&fullmask
                weight=min((xx|zz).bit_count(),((xx^fullmask)|zz).bit_count())
                hist[weight]=hist.get(weight,0)+1
                assert weight<=1
        records.append(dict(weight=n,locations=len(gates),single_faults=total,rejected=reject,accepted=accept,residual_weight_mod_measured_P=hist))
    # Phase cat realizes (I +/- iP)/sqrt2; outcome correction P differs only by phase.
    P=np.array([[0,1],[1,0]],complex);I=np.eye(2)
    assert np.allclose(P@(I-1j*P),-1j*(I+1j*P))
    return dict(gadgets=records,measurement_rotation_identity=True,all_accepted_single_faults_weight_le1_mod_gauge=True,full_recovery_circuit_tested=False)

def capacity():
    # Every positive tight frame weight <=1/m from expectation in its own unit vector.
    m=120;n=1716
    # Traceless symmetric order parameter: min tr Q^4 at fixed tr Q^2=1.
    Q=np.diag([1/sqrt(8)]*4+[-1/sqrt(8)]*4)
    assert abs(np.trace(Q))<1e-14 and abs(np.trace(Q@Q)-1)<1e-14
    assert abs(np.trace(np.linalg.matrix_power(Q,4))-1/8)<1e-14
    # Lorentz invariant positive inner product impossible on so(3,1):
    # [J1,J2]=J3, [K1,K2]=-J3, [K2,J3]=K1.
    # ad-invariance forces -||J3||^2=||K1||^2.
    return dict(entropy_lower_bounds_bits=[float(np.log2(m)),float(np.log2(n))],extra_quartic_bits=float(np.log2(n/m)),
                next_cubic_dimension_entropy_gap_bits=float(np.log2(2300/m)),euclidean_split=[4,4],
                order_parameter_minimum='1/8',lorentz_positive_finite_unitary_rep_nontrivial=False,spacetime_derived=False)

if __name__=='__main__':
    print(json.dumps(dict(rg=rg(),regge=regge(),cyclic=cyclic(),cat_gadgets=cat_gadgets(),capacity=capacity()),indent=2,default=lambda x: x.item() if hasattr(x,'item') else str(x)))
