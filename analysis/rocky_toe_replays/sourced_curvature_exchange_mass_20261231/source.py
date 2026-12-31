"""Nonlinear null-sliced scalar: signed variational instability vs local energy-conserving discrete gradient."""
import json
import numpy as np
rng=np.random.default_rng(1316502)

def V(q,m,g):return m*m*q*q/2+g*q**4/4
def vp(q,m,g):return m*m*q+g*q**3
def dg(z,x,m,g):return m*m*(z+x)/2+g*(z**3+z*z*x+z*x*x+x**3)/4
def dgz(z,x,m,g):return m*m/2+g*(3*z*z+2*z*x+x*x)/4
def dgx(z,x,m,g):return m*m/2+g*(z*z+2*z*x+3*x*x)/4
def D(y,a):return (np.roll(y,-1)-y)/a
def Dc(y,a):return (np.roll(y,-1)-np.roll(y,1))/(2*a)
def next_field(x,y,a,m,g):
    target=np.roll(y,-1)+np.roll(y,1)
    z=target-x
    for i in range(35):
        res=z+x+a*a*dg(z,x,m,g)-target
        err=np.max(abs(res))
        if err<2e-14:return z
        z-=res/(1+a*a*dgz(z,x,m,g))
    assert np.max(abs(z+x+a*a*dg(z,x,m,g)-target))<1e-10
    return z

def energy(x,y,a,m,g):
    d=y-x;b=(x+y)/2
    # positive node energy from averaging incident edge squares
    dr=np.roll(d,-1);dl=np.roll(d,1)
    db=D(b,a);dbl=np.roll(db,1)
    pos=a*((d+dr)**2/(16*a*a)+(d+dl)**2/(16*a*a)+(db*db+dbl*dbl)/4+(V(x,m,g)+V(y,m,g))/2)
    e=a*(d*d/(2*a*a)+(D(x,a)*D(y,a)+np.roll(D(x,a)*D(y,a),1))/4+(V(x,m,g)+V(y,m,g))/2)
    F=((dr*dr-d*d)/(8*a))
    assert np.max(abs(pos-e-F+np.roll(F,1)))<1e-10
    return e,pos,F

def momentum(x,y,a):return -np.dot(y,Dc(x,a))

runs=[];wards=[]
for L in (9,18,41):
    for a in (.2,.7):
        for m,g in ((.6,0.),(.6,.9),(0.,1.)):
            x=rng.normal(size=L)*.5;y=rng.normal(size=L)*.5
            E0=sum(energy(x,y,a,m,g)[1]);P0=momentum(x,y,a)
            dev=[];Pdev=[];norm=[];maxv=[];eroot=[]
            for n in range(100):
                z=next_field(x,y,a,m,g)
                r=z+x+a*a*dg(z,x,m,g)-np.roll(y,-1)-np.roll(y,1)
                e0,pos0,F0=energy(x,y,a,m,g);e1,pos1,F1=energy(y,z,a,m,g)
                delta=z-x
                J=-D(y,a)*(delta+np.roll(delta,-1))/(4*a)
                J1=J-(F1-F0)/a
                eward=np.max(abs(e1-e0+a*(J-np.roll(J,1))))
                pward=np.max(abs(pos1-pos0+a*(J1-np.roll(J1,1))))
                # candidate sine momentum: exact balance, not generally conserved.
                dp=momentum(y,z,a)-momentum(x,y,a)
                pexpect=a*a*np.dot(dg(z,x,m,g),Dc(y,a))
                # sign: P(y,z)-P(x,y)=-(z+x) dot Dc y
                # = a² dot G,Dc y, yes.
                assert abs(dp-pexpect)<1e-10
                assert eward<1e-10 and pward<1e-10 and np.min(pos1)>-1e-12
                dev.append(abs(sum(pos1)-E0));Pdev.append(abs(momentum(y,z,a)-P0));norm.append(float(max(abs(z))));eroot.append(np.max(abs(r)))
                wards.append(dict(L=L,a=a,m=m,g=g,local_energy=float(eward),positive_density_ward=float(pward),momentum_balance=float(abs(dp-pexpect))))
                x,y=y,z
            assert max(dev)<1e-8
            if g==0: assert max(Pdev)<1e-10
            runs.append(dict(L=L,a=a,m=m,g=g,E0=float(E0),energy_drift=float(max(dev)),momentum_excursion=float(max(Pdev)),max_field=float(max(norm)),root_residual=float(max(eroot))))
# Exact causal domain for nonlinear q-histories; no support outside Minkowski one-cell cone.
causal=[]
for L in (61,127):
    for g in (.3,1.,3.):
        a=.7;m=.6;x=np.zeros(L);y=np.zeros(L);y[0]=1.
        for n in range(1,18):
            z=next_field(x,y,a,m,g)
            dist=np.minimum(np.arange(L),L-np.arange(L))
            out=np.max(abs(z[dist>n]))
            assert out==0
            x,y=y,z
        causal.append(dict(L=L,g=g,steps=17,outside_cone=float(out)))
# Signed midpoint extension of previous triangle quadrature, null h=a.
# Total potential W = spring + a sum(2 V(mid)-V(q)).
def W(q,a,m,g):
    return sum((np.roll(q,-1)-q)**2/(2*a)+a*(2*V((q+np.roll(q,-1))/2,m,g)-V(q,m,g)))
def Wp(q,a,m,g):
    mid=(q+np.roll(q,-1))/2
    return (2*q-np.roll(q,-1)-np.roll(q,1))/a + a*(vp(mid,m,g)+np.roll(vp(mid,m,g),1)-vp(q,m,g))
def sym_next(x,y,a,m,g):return 2*y-x-a*Wp(y,a,m,g)
escape=[]
for L in (8,16):
    for a,g in ((.5,.5),(1.,1.),(.8,.7)):
        m=.5;Q0=2*np.sqrt((4-a*a*m*m)/(a*a*g));sign=(-1.)**np.arange(L)
        x=y=Q0*sign
        Ws=[W(y,a,m,g)];amps=[Q0]
        for n in range(4):
            z=sym_next(x,y,a,m,g)
            Z=-2*y*np.ones(L)+a*a*vp(y,m,g)-x
            assert np.max(abs(z-Z))<1e-11*max(1,max(abs(z)))
            assert z[0]>2*y[0] and z[0]>0
            x,y=y,z;amps.append(float(y[0]));Ws.append(float(W(y,a,m,g)))
        assert Ws[-1]<0
        escape.append(dict(L=L,a=a,g=g,amplitudes=amps,potential=Ws))
# Homogeneous history Jacobian: discrete gradient not canonical area-preserving for quartic.
jac=[]
for i in range(101):
    a=.7;m=.6;g=0. if i==0 else .9
    x,y=rng.normal(size=2)
    z=next_field(np.array([x]),np.array([y]),a,m,g)[0]
    determinant=(1+a*a*dgx(z,x,m,g))/(1+a*a*dgz(z,x,m,g))
    eps=1e-6
    def mp(x,y):return np.array([y,next_field(np.array([x]),np.array([y]),a,m,g)[0]])
    J=np.column_stack(((mp(x+eps,y)-mp(x-eps,y))/(2*eps),(mp(x,y+eps)-mp(x,y-eps))/(2*eps)))
    err=abs(np.linalg.det(J)-determinant)
    assert err<1e-8
    if g: assert abs(determinant-1)>1e-7
    jac.append(dict(g=g,x=float(x),y=float(y),z=float(z),determinant=float(determinant),finite_difference_error=float(err)))
# No unweighted Euler-Lagrange residual, compare neighboring mixed time derivatives for independent histories.
helm=[]
for g in (0.,.5,1.):
    for i in range(40):
        a=.7;m=.6;x,y,z,t=rng.normal(size=4)
        lhs=1+a*a*dgz(z,x,m,g);rhs=1+a*a*dgx(t,y,m,g)
        if g==0:assert lhs==rhs
        helm.append(dict(g=g,mixed_derivative_gap=float(abs(lhs-rhs))))
print(json.dumps(dict(runs=runs,wards=wards,causal=causal,signed_escape=escape,jacobian=jac,helmholtz=helm),indent=2))
