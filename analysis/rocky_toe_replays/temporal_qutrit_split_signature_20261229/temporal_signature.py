"""Single-qutrit temporal PDM, H27 covariance, Klein-to-stress isometry."""
import numpy as np
from itertools import product, combinations, permutations
from collections import Counter
from fractions import Fraction
import json
d=3; w=np.exp(2j*np.pi/3); I=np.eye(3,dtype=complex)
X=np.roll(I,1,axis=0);Z=np.diag([1,w,w*w]);S=np.array([[int(i==l and j==k) for k,l in product(range(d),repeat=2)] for i,j in product(range(d),repeat=2)])
W=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a,b in product(range(3),repeat=2)]
Rs=[np.kron(I,u)@S@np.kron(I,u.conj().T)/3 for u in W]
# temporal identity = SWAP/3; sequential Hermitian correlations yield its expectation.
assert np.allclose(np.linalg.eigvalsh(Rs[0]),[-1/3]*3+[1/3]*6)
off=[3*i+j for i,j in product(range(3),repeat=2) if i!=j]; diag=[0,4,8]
assert np.allclose(np.linalg.eigvalsh(Rs[0][np.ix_(off,off)]),[-1/3]*3+[1/3]*3)
def corr(A,B,gamma): # E(A) = gamma elementwise times A, sequential maximally mixed
    return np.trace(B@(gamma*A)).real/3
gamma=np.array([[1,.6+.2j,.2-.3j],[.6-.2j,1,.3+.1j],[.2+.3j,.3-.1j,1]],complex)
assert min(np.linalg.eigvalsh(gamma))>0
# For a Schur channel Choi partial transpose R, general Hermitian observables produce Tr((A⊗B)R).
J=np.zeros((9,9),complex);R=np.zeros((9,9),complex)
for i,j in product(range(3),repeat=2):
    J[3*i+i,3*j+j]=gamma[i,j]/3
# transpose input: J[i,i;j,j] -> R[j,i;i,j]
R=J.reshape(3,3,3,3).transpose(2,1,0,3).reshape(9,9)
eigs=np.linalg.eigvalsh(R[np.ix_(off,off)])
vals=sorted([e for i,j in combinations(range(3),2) for e in [-abs(gamma[i,j])/3,abs(gamma[i,j])/3]])
assert np.allclose(eigs,vals)
# Direct sequential observables for each offdiag +/- mode (real projection and rotated orientation)
obs=[]
for i,j in combinations(range(3),2):
    ei,ej=I[:,i],I[:,j];Pi=np.outer(ei,ei);Pj=np.outer(ej,ej);A=np.outer(ei,ej);AA=A+A.T;BB=-1j*(A-A.T)
    # Correlation convention: channel E acts first on A in corr(A,B); R expectation Tr(A⊗B R).
    for a,b in product([Pi,Pj,AA,BB],repeat=2): assert abs(corr(a,b,gamma)-np.trace(np.kron(a,b)@R).real)<1e-12
    re=corr(AA,AA,gamma)*1.5;im=-corr(AA,BB,gamma)*1.5
    assert abs(abs(re+1j*im)-abs(gamma[i,j]))<1e-12
    obs.append([i,j,abs(gamma[i,j])/3])
# H27: simultaneous X and Z preserve every Weyl mixture R, relative coordinate block exactly.
XX=np.kron(X,X);ZZ=np.kron(Z,Z)
for r in Rs:
    assert np.linalg.norm(r@XX-XX@r)<1e-12 and np.linalg.norm(r@ZZ-ZZ@r)<1e-12
# Eisenstein integer arithmetic and exact inertia for 511 equal-subset Pauli channels.
zero=(0,0);one=(1,0);poww=[(1,0),(0,1),(-1,-1)]
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
def esum(x):return reduce_sum(x)
def reduce_sum(xs):
    s=zero
    for v in xs:s=add(s,v)
    return s
def determinant(A):
    s=zero
    for p in permutations(range(3)):
        z=one
        for i in range(3):z=mul(z,A[i][p[i]])
        if sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2:z=neg(z)
        s=add(s,z)
    return s
counts=Counter();by_size={};examples={};affine_tests=Counter()
for mask in range(1,512):
    labels=[(a,b) for k,(a,b) in enumerate(product(range(3),repeat=2)) if mask>>k&1];m=len(labels)
    A=[[zero for j in range(3)] for i in range(3)]
    for a,b in labels:
        for i in range(3):
            j=(-i)%3; ip=(j-a)%3; A[ip][i]=add(A[ip][i],poww[(b*(i-j+a))%3])
    tr=esum(A[i][i] for i in range(3))
    e2=esum(add(mul(A[i][i],A[j][j]),neg(mul(A[i][j],A[j][i]))) for i,j in combinations(range(3),2)); det=determinant(A)
    assert tr==(m,0) and e2[1]==det[1]==0
    if det[0]<0: sig=(6,3,0)
    elif det[0]>0:
        assert e2[0]>0;sig=(9,0,0)
    elif e2[0]<0:sig=(3,3,3)
    elif e2[0]>0:sig=(6,0,3)
    else:sig=(3,0,6)
    T=sum(Rs[3*a+b] for a,b in labels)/m
    ev=np.linalg.eigvalsh(T);ss=(sum(ev>1e-9),sum(ev<-1e-9),sum(abs(ev)<=1e-9))
    assert sig==ss
    key='/'.join(map(str,sig));counts[key]+=1;by_size.setdefault(str(m),Counter())[key]+=1;examples.setdefault(key,labels)
    def has_line(z):
        return any(((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))%3==0 for a,b,c in combinations(z,3))
    complement=[z for z in product(range(3),repeat=2) if z not in labels]
    if m==3:
        assert (key=='3/0/6')==has_line(labels);affine_tests['triples']+=1
    if m==5:
        assert (key=='6/3/0')==has_line(complement);affine_tests['complement_four']+=1
    if m==6:
        assert (key=='6/0/3')==has_line(complement);affine_tests['complement_three']+=1
# Pairing of (3,3) is a real isometry, not equality of physical operators.
# N(r,s,jx,jy,p,q)=r²/2+r*s−2(jx²+jy²)+2(p²+q²).
# Temporal offdiagonal coordinates pair (x0,y0),(x1,y1),(x2,y2) with N=2sum x_i y_i.
def tmap(x):
    r,s,j,k,p,q=x
    return np.array([r,r/4+s/2,p+j,p-j,q+k,q-k])
def grav(x):
    r,s,j,k,p,q=x
    return r*r/2+r*s-2*(j*j+k*k)+2*(p*p+q*q)
def pf(x):
    r,s,j,k,p,q=x
    u=r;v=r/4+s/2;M=np.array([[j+p,-k+q],[k+q,j-p]])
    return 2*(u*v-np.linalg.det(M))
def rot(a):
    return np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
rng=np.random.default_rng(2026)
err=[];eqerr=[]
for _ in range(512):
    x=rng.normal(size=6);y=tmap(x);err.append([abs(grav(x)-2*(y[::2]@y[1::2])),abs(grav(x)-pf(x))])
    r,s,j,k,p,q=x; theta=rng.uniform(-np.pi,np.pi);M=np.array([[j+p,-k+q],[k+q,j-p]])
    Y=rot(3*theta/2)@M@rot(theta/2).T
    j2,k2=rot(theta)@np.array([j,k]);p2,q2=rot(2*theta)@np.array([p,q])
    eqerr.append(np.linalg.norm(Y-np.array([[j2+p2,-k2+q2],[k2+q2,j2-p2]])))
assert np.max(err)<1e-11 and max(eqerr)<1e-11
# The raw input-output symplectic form has opposite signs. Its projective Lagrangian lines give
# 40 distinct Klein null coordinates, exactly the s=0 null slice in the finite analogue.
def canon(v):
    t=tuple(int(x)%3 for x in v);z=next((a for a in t if a),0);return tuple(a*z%3 for a in t) # inv(z)=z
V=sorted(set(canon(y) for y in product(range(3),repeat=4) if any(y)))
pairs=[(0,1),(2,3),(0,2),(0,3),(1,2),(1,3)]
planes=set();lag=set()
for x,y in combinations(V,2):
    pl=canon([x[i]*y[j]-x[j]*y[i] for i,j in pairs])
    planes.add(pl)
    u,v,a,b,c,e=pl
    assert (u*v-a*e+b*c)%3==0
    if (u-v)%3==0:lag.add(pl)
assert len(planes)==130 and len(lag)==40
def inverse6(pl):
    u,v,a,b,c,e=pl
    return canon([u,(2*v-u*2)%3,(2*(a+e))%3,(2*(c-b))%3,(2*(a-e))%3,(2*(b+c))%3])
# s=2v−u/2 ≡2v−2u, and q=2*(uv−det M)
mapped={inverse6(pl) for pl in lag}
allnull={canon(x) for x in product(range(3),repeat=6) if any(x) and x[1]==0 and (2*x[0]**2+x[0]*x[1]-2*(x[2]**2+x[3]**2)+2*(x[4]**2+x[5]**2))%3==0}
assert mapped==allnull
out=dict(identity_pdm_signature=[6,3,0],chosen_offdiagonal_signature=[3,3,0],dephasing_pair_eigenmagnitudes=obs,pauli_equal_subset_count=511,exact_inertias=dict(counts),affine_incidence_checks=dict(affine_tests),by_size=by_size,examples=examples,stress_temporal_and_pfaffian_max_residual=float(np.max(err)),little_group_intertwiner_max_residual=float(max(eqerr)),klein_points=len(planes),lagrangian_points=len(lag),finite_stress_null_slice=len(allnull))
print(json.dumps(out,indent=2))
# A single photon in three modes admits U(3) by passive interferometers;
# two photons in two modes admit only the spin-1 image of passive U(2).
# Compare this restriction with the 216 projective qutrit Cliffords.
def projective_key(U):
    z=next(x for x in U.ravel() if abs(x)>1e-8)
    V=U/(z/abs(z))
    return tuple(np.round(np.stack([V.real,V.imag],axis=-1),9).ravel())
F=np.array([[w**(i*j)/np.sqrt(3) for j in range(3)] for i in range(3)])
P=np.diag([1,w,w])
gens=[X,Z,F,P]
cl={projective_key(I):I};todo=[I]
for U in todo:
    for g in gens:
        V=g@U;k=projective_key(V)
        if k not in cl:cl[k]=V;todo.append(V)
assert len(cl)==216,len(cl)
C=np.array([[0,0,1],[0,-1,0],[1,0,0]],complex)
def spin1_error(U):
    A=U.T@C@U; phase=np.vdot(C,A)/np.vdot(C,C)
    return np.linalg.norm(A-phase*C)
allowed=[u for u in todo if spin1_error(u)<1e-8]
print(json.dumps({'two_photon_two_mode_passive_Cliffords':len(allowed),'projective_qutrit_Cliffords':len(todo),'errors_X_Z_F_P':[float(spin1_error(u)) for u in gens]},indent=2))
