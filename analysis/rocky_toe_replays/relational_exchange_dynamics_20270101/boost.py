"""Frame-conditioned Lorentz equivalence, fixed-fibre obstruction and Wigner holonomy."""
import itertools as it
import json,math
import numpy as np
import sympy as s
E=list(it.combinations(range(5),2))
D=s.Matrix([[int(i==a)-int(i==b) for a,b in E] for i in range(4)])
L=list(it.combinations(range(4),2))
eta=s.diag(-1,1,1,1)
e0=s.Matrix([1,0,0,0])
def ext(A):
    return s.Matrix([[A.extract(i,j).det() for j in L] for i in L])
W=s.Matrix([[s.LeviCivita(*(i+j)) for j in L] for i in L])
J=W*ext(eta)
assert J*J==-s.eye(6)
def boost(axis,m):
    m=s.Rational(m); gamma=(m+1/m)/2; b=(m-1/m)/2
    B=s.eye(4); B[0,0]=B[axis,axis]=gamma;B[0,axis]=B[axis,0]=b
    assert B.T*eta*B==eta and B.det()==1
    return B
def canonical(n):
    assert (n.T*eta*n)[0]==-1 and n[0]>0
    v=n[1:4,0]; B=s.eye(4);B[0,0]=n[0];B[0,1:4]=v.T;B[1:4,0]=v
    B[1:4,1:4]=s.eye(3)+v*v.T/(1+n[0])
    assert B.T*eta*B==eta and B*e0==n
    return B
def fiber(n):
    return eta+2*(eta*n)*(eta*n).T
def transport(B,n):
    nn=B*n; U=ext(canonical(nn).inv()*B*canonical(n))
    assert U.T*U==s.eye(6) and U*J==J*U
    assert ext(B).T*ext(fiber(nn))*ext(B)==ext(fiber(n))
    return U,nn
def run():
    # Null star supplies a canonical normal even when ray amplitudes are ignored.
    rayrows=[]; permutation_checks=0; ray_scalings=0
    for center in range(5):
        z=[-1 if center in e else 1 for e in E]
        A=D*s.diag(*z)*D.T;g=A.inv()
        K=s.Matrix.hstack(*[D[:,j]*(1 if e[0]==center else -1) for j,e in enumerate(E) if center in e])
        assert K.det()!=0
        gram=K.T*g*K;assert gram==(s.eye(4)-s.ones(4))/3
        n=K*s.ones(4,1)/2
        assert (n.T*g*n)[0]==-1 and n.T*g*K==-s.ones(1,4)/2
        for perm in it.permutations(range(4)):
            B=K[:,perm]*K.inv()
            assert B.T*g*B==g and B*n==n
            assert B.det() in (-1,1)
            permutation_checks+=1
        for k in range(10):
            rays=K*s.diag(*[s.Rational((k+2)*(j+3),j+1) for j in range(4)])
            G=-(rays.T*g*rays)
            # Reconstruct normal from projective rays via invariant pair products.
            a=s.sqrt(G[1,2]/(3*G[0,1]*G[0,2]))
            al=[a]+[1/(3*a*G[0,j]) for j in range(1,4)]
            R=rays*s.diag(*al)
            assert R.T*g*R==gram and R*s.ones(4,1)/2==n
            ray_scalings+=1
        rayrows.append(dict(center=center,normal=str(n),gram=str(gram)))
    # Exact GL4 row covariance of the unsigned and signed tree record.
    ids=[I for I in it.combinations(range(10),4) if D[:,I].det()]
    assert len(ids)==125
    row_checks=0
    for axis,m in it.product((1,2,3),(2,3,5,7)):
        B=boost(axis,m)
        for I in ids:
            assert (B*D)[:,I].det()==D[:,I].det()
            row_checks+=1
    # Fixed-fibre Kraus bounds and metric-dependent Hilbert-fibre transport.
    filterrows=[]; fixed_checks=0
    for axis,m in it.product((1,2,3),(2,3,5,10,30)):
        B=boost(axis,m);T=ext(B)
        assert T.T*ext(eta)*T==ext(eta) and T*J==J*T
        spectrum=(T.T*T).eigenvals()
        assert spectrum=={1:2,s.Integer(m*m):2,s.Rational(1,m*m):2}
        K=T/m;reverse=T.inv()/m
        assert reverse*K==s.eye(6)/m**2
        # exact isometric transport: from rest along one pure boost is identity in adapted coordinates
        U,n=transport(B,e0)
        assert U==s.eye(6)
        # For an expanding and contracting eigenvector, success differs; a universal deterministic normalized map is not CPTP.
        v=T.eigenvects()
        vp=next(b[0] for a,_,b in v if a==m); vm=next(b[0] for a,_,b in v if a==s.Rational(1,m))
        vp=vp/s.sqrt((vp.T*vp)[0]);vm=vm/s.sqrt((vm.T*vm)[0])
        assert (vp.T*vm)[0]==0
        # Input pair |vm> and (|vm>+|vp>)/sqrt2; normalized filtered distance increases from 1/sqrt2.
        dist2=s.Rational(m**4,1+m**4)
        assert dist2>s.Rational(1,2)
        filterrows.append(dict(axis=axis,m=m,flat_inverse_loop_success=str(s.Rational(1,m**4)),input_trace_distance2='1/2',filtered_trace_distance2=str(dist2)))
        fixed_checks+=1
    # Active boosts in Minkowski generate a Wigner rotation on a closed normal path.
    hol=[]
    for ax,ay in ((1,2),(2,3),(3,1)):
        for m,k in ((2,3),(3,5),(5,7),(10,3)):
            B=boost(ax,m);C=boost(ay,k)
            U1,n1=transport(B,e0); U2,n2=transport(C,n1)
            back=canonical(n2).inv(); U3,n3=transport(back,n2)
            assert n3==e0
            R=back*C*B
            assert R*e0==e0 and R!=s.eye(4)
            assert U3*U2*U1==ext(R)
            # Electric bivectors along ax,ay transform by the same planar rotation; circular state gives phase.
            i=L.index((0,ax));j=L.index((0,ay));v=s.zeros(6,1);v[i]=1;v[j]=s.I
            amp=s.simplify((v.conjugate().T*ext(R)*v)[0]/2)
            assert s.simplify(amp*s.conjugate(amp))==1
            hol.append(dict(axes=[ax,ay],m=m,k=k,rotation=str(R),circular_phase=str(amp),phase_angle=float(s.arg(amp))))
    # Frame gauge transport of *passive* link data is different: telescopes around a flat plaquette.
    frames=[s.eye(4),boost(1,2),boost(2,3)*boost(1,2),boost(3,5)]
    N=[B*e0 for B in frames]
    ops=[]
    for i in range(4):
        j=(i+1)%4; U,nn=transport(frames[j]*frames[i].inv(),N[i])
        assert nn==N[j]
        ops.append(U)
    H=ops[3]*ops[2]*ops[1]*ops[0];assert H==s.eye(6)
    # General prescribed links with arbitrary curvature transform by endpoint gauge conjugation.
    # Comparing loops only by trace, or with transported probes, is frame independent.
    # Noncompact pure boosts can have nontrivial curvature here; this is an algebraic link model.
    links=[boost(1,2),boost(2,3),boost(1,s.Rational(1,2)),boost(2,s.Rational(1,3))]
    loop=links[3]*links[2]*links[1]*links[0]
    labs=[boost(3,3),boost(1,5),boost(2,2),boost(3,2)]
    new=[labs[(i+1)%4]*A*labs[i].inv() for i,A in enumerate(links)]
    lp=new[3]*new[2]*new[1]*new[0]
    assert lp==labs[0]*loop*labs[0].inv()
    assert ext(lp).trace()==ext(loop).trace()
    return dict(null_stars=rayrows,ray_permutations=permutation_checks,ray_rescaling_checks=ray_scalings,row_gauge_minor_checks=row_checks,filter_checks=fixed_checks,filterrows=filterrows,wigner_holonomies=hol,passive_flat_loop='identity',curved_link_gauge_trace=str(ext(loop).trace()),curved_link_gauge_trace_verified=True)
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
