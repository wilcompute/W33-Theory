"""Shared-speed spinor/spin-one tetrahedral walk and operational Ramsey clock."""
import json,pathlib,itertools
import numpy as np
from scipy.linalg import eig
I=np.eye(2)
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
E=np.array([(I+np.einsum('i,ijk->jk',v,sig))/4 for v in n])
# choose each row as square-root of the rank-one effect
V=np.array([np.linalg.eigh(e)[1][:,-1].conj()/np.sqrt(2) for e in E])
assert np.linalg.norm(V.conj().T@V-I)<1e-12
P=(V@V.conj().T)
C2=2*P-np.eye(4)
C0=np.ones((4,4))/2-np.eye(4)
sym=np.array([[1,0,0],[0,1/np.sqrt(2),0],[0,1/np.sqrt(2),0],[0,0,1]])
sing=np.array([0,1,-1,0])/np.sqrt(2)
V3=np.kron(V,I)@sym
s=np.kron(V,I)@sing
C3=2*V3@V3.conj().T-np.eye(8)
S=np.array([sym.conj().T@(np.kron(x,I)+np.kron(I,x))@sym/2 for x in sig])
for i in range(4):
    assert np.linalg.norm(V3[2*i:2*i+2].conj().T@V3[2*i:2*i+2]-(np.eye(3)+np.einsum('i,ijk->jk',n[i],S))/4)<1e-12
assert np.linalg.norm(C3-np.kron(C2,I)@(np.eye(8)-2*np.outer(s,s.conj())))<1e-12
def walks(k):
    shift=np.diag(np.exp(-1j*n@k))
    return shift@C2,np.kron(shift,I)@C3,shift@C0
def selected(k,sign):
    U,W,_=walks(k)
    a,B=eig(U)
    phases=-np.angle(a)
    ix=min((i for i in range(4) if sign*phases[i]>0),key=lambda i:abs(phases[i]))
    x=B[:,ix];x/=np.linalg.norm(x)
    y=V.conj().T@x
    assert np.linalg.norm(y)>0.5
    y/=np.linalg.norm(y)
    z=np.kron(x,y)
    return a[ix],x,z,float(phases[ix])
rng=np.random.default_rng(13178)
max_unit=0;max_poly=0;max_embed=0;max_closed=0;constraint_ranks=[];constraint_comm=0
for k in rng.uniform(-np.pi,np.pi,(100,3)):
    U,W,B=walks(k)
    max_unit=max(max_unit,*[np.linalg.norm(A.conj().T@A-np.eye(len(A))) for A in [U,W,B]])
    # characteristic polynomial factorization includes every eigenvalue, pole cases by continuity
    poly=np.polynomial.polynomial.polymul(np.poly(U)[::-1],np.poly(B)[::-1])[::-1]
    max_poly=max(max_poly,np.linalg.norm(np.poly(W)-poly))
    closed=np.array([1,0,-2/3*np.cos(2*k/np.sqrt(3)).sum(),0,1])
    max_closed=max(max_closed,np.linalg.norm(np.poly(U)-closed))
    W2=W@W
    constraint=W2@W2+closed[2]*W2+np.eye(8)
    constraint_ranks.append(int(np.linalg.matrix_rank(constraint,tol=1e-9)))
    constraint_comm=max(constraint_comm,np.linalg.norm(constraint@W-W@constraint))
    e,X=eig(U)
    for l,x in zip(e,X.T):
        y=V.conj().T@x
        if np.linalg.norm(y)>1e-8:
            y/=np.linalg.norm(y);z=np.kron(x,y)
            max_embed=max(max_embed,np.linalg.norm(W@z-l*z))
assert max(max_unit,max_poly,max_embed,max_closed,constraint_comm)<1e-10
assert constraint_ranks==[4]*100
# Berry triangulation of unit sphere, oriented outward. Refine octahedron 3 times.
vertices=[np.eye(3)[i]*s for i in range(3) for s in (1,-1)]
tri=[]
for a,b,c in itertools.product([0,1],[2,3],[4,5]):
    if np.linalg.det(np.array([vertices[a],vertices[b],vertices[c]]))<0:b,c=c,b
    tri.append((a,b,c))
for _ in range(3):
    mid={};new=[]
    def add(i,j):
        key=tuple(sorted([i,j]))
        if key not in mid:
            v=vertices[i]+vertices[j];mid[key]=len(vertices);vertices.append(v/np.linalg.norm(v))
        return mid[key]
    for a,b,c in tri:
        u,v,w=add(a,b),add(b,c),add(c,a)
        new += [(a,u,w),(u,b,v),(w,v,c),(u,v,w)]
    tri=new
def chern(states):
    flux=[]
    for a,b,c in tri:
        flux.append(np.angle(np.vdot(states[a],states[b])*np.vdot(states[b],states[c])*np.vdot(states[c],states[a])))
    return sum(flux)/(2*np.pi),max(map(abs,flux))
charges=[]
for sign in [-1,1]:
    f=[selected(.08*np.array(k),sign) for k in vertices]
    bc1,flux1=chern([x[1] for x in f]);bc2,flux2=chern([x[2] for x in f])
    assert abs(abs(bc1)-1)<1e-10 and abs(bc2-2*bc1)<1e-10
    charges.append(dict(branch=sign,spinor_charge=bc1,spinone_charge=bc2,max_triangle_flux_spinor=flux1,max_triangle_flux_spinone=flux2))
# Match finite-resolution speeds and test Ramsey reading by actual repeated physical walks.
errs=[];drifts=[];max_ramsey=0
angles=rng.normal(size=(40,3));angles/=np.linalg.norm(angles,axis=1)[:,None]
for rad in [.16,.08,.04,.02]:
    r=[];d=[]
    for k in rad*angles:
        lp,xp,zp,tp=selected(k,1);lm,xm,zm,tm=selected(k,-1)
        r.append(abs((tp-tm)/(2*rad)-1/3))
        d.append(abs((tp+tm)/2))
    errs.append(dict(radius=rad,max_speed_error=max(r),max_common_drift=max(d)))
for k in .25*angles[:8]:
    U,W,_=walks(k)
    lp,xp,zp,tp=selected(k,1);lm,xm,zm,tm=selected(k,-1)
    x=(xp+xm)/np.sqrt(2);z=(zp+zm)/np.sqrt(2)
    for count in [1,2,3,9,37,85]:
        a=abs(np.vdot(x,np.linalg.matrix_power(U,count)@x))**2
        b=abs(np.vdot(z,np.linalg.matrix_power(W,count)@z))**2
        target=(1+np.cos(count*(tp-tm)))/2
        max_ramsey=max(max_ramsey,abs(a-target),abs(b-target),abs(a-b))
assert max_ramsey<1e-11
# bare cone/calibration controls: positivity eigenvalues for spinor and spin1 at candidate v.
positivity=[]
for speed in [0,1/6,1/3,.34,.5,1]:
    vals=[np.linalg.eigvalsh((np.eye(len(A[0]))+3*speed*np.einsum('i,ijk->jk',n[0],A))/4)[0] for A in [sig,S]]
    assert min(vals)>=-1e-12 if speed<=1/3 else max(vals)<0
    ranks=[sum(np.sum(np.linalg.eigvalsh((np.eye(len(A[0]))+3*speed*np.einsum('i,ijk->jk',d,A))/4)>1e-10) for d in n) for A in [sig,S]] if speed<=1/3 else None
    if speed<1/3:assert ranks==[8,12]
    if speed==1/3:assert ranks==[4,8]
    positivity.append(dict(speed=speed,min_effect_eigenvalues=list(map(float,vals)),minimum_dilation_dimension=list(map(int,ranks)) if ranks is not None else None))
result=dict(status='PASS',max_unitarity=max_unit,max_polynomial_factorization=max_poly,max_exact_lift=max_embed,max_closed_dispersion_residual=max_closed,conserved_local_constraint_rank_histogram={str(r):constraint_ranks.count(r) for r in set(constraint_ranks)},constraint_commutator_residual=constraint_comm,random_k_cases=100,triangle_count=len(tri),sphere_vertices=len(vertices),charges=charges,velocity_convergence=errs,max_ramsey_residual=max_ramsey,ramsey_cases=48,positivity=positivity)
print(json.dumps(result,indent=2));pathlib.Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
