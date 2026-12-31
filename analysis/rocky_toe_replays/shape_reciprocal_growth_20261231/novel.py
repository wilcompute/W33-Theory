"""Oriented group-valued mass composition in supplied 2+1 conical gravity."""
import math,itertools as it,json
import numpy as np
import sympy as sp
import mpmath as mp
mp.mp.dps=70
rng=np.random.default_rng(1316201)
eta=np.diag([-1.,1.,1.])
J=np.array([[[0,1],[-1,0]],[[0,1],[1,0]],[[1,0],[0,-1]]],float)
I=np.eye(2)
def X(u):return np.einsum('i,ijk->jk',u,J)
def dot(u,v):return u@eta@v
def cross(u,v):return eta@np.cross(u,v)
def ht(H):return float(np.trace(H)/2)
def vel(b):
    gam=1/np.sqrt(1-np.dot(b,b));return gam*np.r_[1,b]
def rv(r=.9):
    b=rng.normal(size=2);b*=rng.uniform(0,r)/np.linalg.norm(b);return vel(b)
def H(a,u):return np.cos(a)*I+np.sin(a)*X(u)
def coeff(h):return np.array([ht(h),(-h[1,0]+h[0,1])/2,(h[1,0]+h[0,1])/2,(h[0,0]-h[1,1])/2])
def pprod(c,p,d,q,g):
    return c*d+g*g*dot(p,q),c*q+d*p+g*cross(p,q)
# Exact integer/symbolic structure identities.
Js=list(map(sp.Matrix,J.astype(int).tolist()));metric=sp.diag(-1,1,1)
for i,j in it.product(range(3),repeat=2):
    assert Js[i]*Js[j]+Js[j]*Js[i]==2*metric[i,j]*sp.eye(2)
    for k in range(3):
        assert sp.trace(Js[i]*Js[j]*Js[k])/2==sp.LeviCivita(i,j,k)
u=sp.symbols('u0:3');v=sp.symbols('v0:3');w=sp.symbols('w0:3')
XX=lambda u:sum((u[i]*Js[i] for i in range(3)),sp.zeros(2))
assert sp.expand(sp.trace(XX(u)*XX(v)*XX(w))/2-sp.det(sp.Matrix([u,v,w])))==0
g,m1,m2,gamma=sp.symbols('g m1 m2 gamma',real=True,positive=True)
A=m1*m1+m2*m2+2*gamma*m1*m2
B=(m1**4+m2**4)/24+m1*m1*m2*m2/4+gamma*(m1**3*m2+m1*m2**3)/6
assert sp.expand(A*A/24-B-(gamma*gamma-1)*m1*m1*m2*m2/6)==0
# Random actual group matrix identities, Lorentz invariance, composition and orientation effects.
worst=np.zeros(6);elliptic=0;hyper=0;mass_ratios=[]
def braid(T,i):
    out=list(T);a,b=T[i:i+2];out[i:i+2]=[b,np.linalg.inv(b)@a@b];return out
for _ in range(500):
    U=np.array([rv() for _ in range(3)]);a=rng.uniform(.005,.8,3);c=np.cos(a);s=np.sin(a);h=[H(x,y) for x,y in zip(a,U)]
    C=c[0]*c[1]+s[0]*s[1]*dot(U[0],U[1]);P=h[0]@h[1]
    worst[0]=max(worst[0],abs(ht(P)-C))
    C3=np.prod(c)+sum(c[k]*s[i]*s[j]*dot(U[i],U[j]) for i,j,k in [(0,1,2),(0,2,1),(1,2,0)])+np.prod(s)*np.linalg.det(U)
    worst[1]=max(worst[1],abs(ht(P@h[2])-C3))
    # product coordinates, associative.
    gg=.31;cs=[np.cos(x) for x in a];ps=[np.sin(x)*v/gg for x,v in zip(a,U)]
    d,p=pprod(cs[0],ps[0],cs[1],ps[1],gg);d1,p1=pprod(d,p,cs[2],ps[2],gg)
    e,q=pprod(cs[1],ps[1],cs[2],ps[2],gg);d2,p2=pprod(cs[0],ps[0],e,q,gg)
    worst[2]=max(worst[2],abs(d1-d2),np.max(abs(p1-p2)),np.max(abs(coeff(P@h[2])-np.r_[d1,gg*p1])))
    # braid product, braid relation and individual conjugacy.
    tb=braid(h,0)
    worst[3]=max(worst[3],np.max(abs(tb[0]@tb[1]-P)),abs(ht(tb[0])-ht(h[1])),abs(ht(tb[1])-ht(h[0])))
    b1=braid(braid(braid(h,0),1),0);b2=braid(braid(braid(h,1),0),1)
    worst[4]=max(worst[4],max(np.max(abs(x-y)) for x,y in zip(b1,b2)))
    # determinant of product always 1, vector norm classification.
    q=coeff(P);worst[5]=max(worst[5],abs(q[0]**2-dot(q[1:],q[1:])-1))
    if abs(C)<1:elliptic+=1
    elif C<-1:hyper+=1
assert max(worst)<1e-10
# high precision small-g expansion for pair and order-three mass splitting.
asym=[]
for _ in range(20):
    m1,m2=[mp.mpf(float(x)) for x in rng.uniform(.2,2,2)]
    gam=mp.mpf(float(rng.uniform(1.1,5)))
    M=mp.sqrt(m1*m1+m2*m2+2*gam*m1*m2);cor=(gam*gam-1)*m1*m1*m2*m2/(6*M)
    errs=[]
    for gg in [mp.mpf('.01'),mp.mpf('.001'),mp.mpf('.0001')]:
        C=mp.cos(gg*m1)*mp.cos(gg*m2)-gam*mp.sin(gg*m1)*mp.sin(gg*m2)
        ratio=(mp.acos(C)/gg-M)/(gg*gg*cor);errs.append(float(ratio))
    assert abs(errs[-1]-1)<1e-6;asym.append(errs)
# parallel pass exact two-opposite-moving-grains control
rows=[]
for q in (.001,.01,.1,.5):
    a=q/2;gamma=dot(vel(np.array([.5,0])),vel(np.array([-.5,0])))*-1
    C=np.cos(a)**2-gamma*np.sin(a)**2
    ratio=2*np.arccos(C)/(2*q/np.sqrt(.75))
    rows.append(dict(single_deficit=q,total_turn_over_SR_energy=float(ratio)))
# hyperbolic threshold (positive total initial angle < pi)
threshold=[]
for a,b in [(.1,.2),(.3,.6),(.5,.5),(.8,1.),(1.,1.1)]:
    gam=(1+np.cos(a)*np.cos(b))/(np.sin(a)*np.sin(b))
    C=lambda x:np.cos(a)*np.cos(b)-x*np.sin(a)*np.sin(b)
    assert abs(C(gam)+1)<1e-14 and C(gam*1.001)<-1 and -1<C(gam*.999)<1
    threshold.append(dict(angles=[a,b],relative_gamma=float(gam),relative_rapidity=float(np.arccosh(gam)),equal_mass_opposite_speed=(float(np.cos(a)) if a==b else None)))
# Oriented triple relative to reflected axes: same linear momentum norm/energies.
U=np.array([vel(np.array([0.,0.])),vel(np.array([.6,0.])),vel(np.array([0.,.5]))]);m=np.array([1.,.8,.6]);g=.15
mir=U@np.diag([1,1,-1]);a=g*m
h=[H(x,y) for x,y in zip(a,U)];hm=[H(x,y) for x,y in zip(a,mir)]
c3=ht(h[0]@h[1]@h[2]);cm=ht(hm[0]@hm[1]@hm[2]);sw=ht(h[0]@h[2]@h[1])
det=np.linalg.det(U)
assert abs(cm-sw)<1e-14 and abs(c3-cm-2*np.prod(np.sin(a))*det)<1e-14
assert np.max(abs(U@eta@U.T-mir@eta@mir.T))<1e-15
p=m@U;pm=m@mir;MSR=np.sqrt(-dot(p,p));assert abs(MSR-np.sqrt(-dot(pm,pm)))<1e-14
triple=dict(masses=m.tolist(),velocities=U.tolist(),g=g,linear_SR_mass=float(MSR),half_trace_forward=c3,half_trace_reversed=cm,effective_mass_forward=float(np.arccos(c3)/g),effective_mass_reverse=float(np.arccos(cm)/g),oriented_volume=float(det),mass_split=float((np.arccos(c3)-np.arccos(cm))/g))
# exact leading O(g) mass split under orientation reversal, high precision.
mmp=list(map(mp.mpf,m.tolist()));Um=mp.matrix(U.tolist());detmp=mp.det(Um)
G=Um*mp.diag([-1,1,1])*Um.T
MS=mp.sqrt(-sum(mmp[i]*mmp[j]*G[i,j] for i in range(3) for j in range(3)))
lead=-2*mp.fprod(mmp)*detmp/MS
trip_asym=[]
for gg in [mp.mpf('.01'),mp.mpf('.001'),mp.mpf('.0001')]:
    c=[mp.cos(gg*x) for x in mmp];s=[mp.sin(gg*x) for x in mmp]
    base=mp.fprod(c)+sum(c[k]*s[i]*s[j]*G[i,j] for i,j,k in [(0,1,2),(0,2,1),(1,2,0)])
    term=mp.fprod(s)*detmp;ratio=(mp.acos(base+term)-mp.acos(base-term))/(gg*gg*lead)
    trip_asym.append(float(ratio))
assert abs(trip_asym[-1]-1)<1e-6
# Operational reconstruction from individual angles, pair traces and one oriented triple trace.
N=81;U=np.array([rv(.8) for _ in range(N)]);a=rng.uniform(.05,.4,N);h=[H(x,y) for x,y in zip(a,U)]
c=np.cos(a);s=np.sin(a);pairqueries=0
GG=np.diag([-1.]*3)
for i,j in it.combinations(range(3),2):
    GG[i,j]=GG[j,i]=(ht(h[i]@h[j])-c[i]*c[j])/(s[i]*s[j]);pairqueries+=1
vals,vec=np.linalg.eigh(GG);assert vals[0]<0<vals[1]
R=vec*np.sqrt(abs(vals))
if R[0,0]<0:R[:,0]*=-1
tc=ht(h[0]@h[1]@h[2]);base=c[0]*c[1]*c[2]+sum(c[k]*s[i]*s[j]*GG[i,j] for i,j,k in [(0,1,2),(0,2,1),(1,2,0)])
D=(tc-base)/(s[0]*s[1]*s[2])
if np.linalg.det(R)*D<0:R[:,2]*=-1
Urec=np.zeros_like(U);Urec[:3]=R
for i in range(3,N):
    b=np.array([(ht(h[j]@h[i])-c[j]*c[i])/(s[j]*s[i]) for j in range(3)]);pairqueries+=3
    Urec[i]=eta@np.linalg.solve(R,b)
O=np.linalg.solve(U[:3],Urec[:3]);err=float(np.max(abs(U@O-Urec)));assert err<1e-9 and np.max(abs(O@eta@O.T-eta))<1e-9 and np.linalg.det(O)>0 and O[0,0]>0
hh=[H(x,y) for x,y in zip(a,Urec)]
errw=0.
for _ in range(1000):
    seq=rng.integers(N,size=int(rng.integers(1,10)));P=I.copy();Q=I.copy()
    for i in seq:P=P@h[i];Q=Q@hh[i]
    errw=max(errw,abs(ht(P)-ht(Q)))
assert errw<1e-7
print(json.dumps(dict(exact_generator_product_checks=27,random_group_checks=500,residuals=worst.tolist(),elliptic_pairs=elliptic,hyperbolic_pairs=hyper,small_G_pair_ratios=asym,parallel_two_particle_replay=rows,thresholds=threshold,orientation_counterexample=triple,small_G_triple_split_ratios=trip_asym,operational_Lorentz_reconstruction=dict(count=N,pairqueries=pairqueries,triplequeries=1,single_angles=N,gauge_error=err,lorentz_error=float(np.max(abs(O@eta@O.T-eta))),proper_orientation=float(np.linalg.det(O)),time_orientation=float(O[0,0]),new_word_checks=1000,max_half_trace_error=errw)),indent=2))
