"""Null-reflection foam: exact clock weights, async common walks, cone obstruction."""
import itertools as it, json,pathlib
import numpy as np
from scipy.linalg import eigh
from scipy.spatial import ConvexHull
G=np.eye(4,dtype=int)-np.ones((4,4),int)
R=[]
for i in range(4):
    a=np.eye(4,dtype=int);a[:,i]=1;a[i,i]=-1
    assert np.array_equal(a.T@G@a,G);R.append(a)
assert all(np.array_equal(np.linalg.matrix_power(a@b,3),np.eye(4)) for a,b in it.combinations(R,2))
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3)
seen={tuple(np.eye(4,dtype=int).flatten())};front=[np.eye(4,dtype=int)];rays=set();rows=[]
frames=[]
for radius in range(7):
    for a in front:
        assert np.array_equal(a.T@G@a,G)
        h=np.sum(a,axis=0);assert min(h)>0
        assert np.all(np.einsum('ij,ij->j',a,G@a)==0)
        rays.update(tuple(a[:,j]) for j in range(4));frames.append(a)
    v=np.array(sorted(rays))
    hs=np.sum(v,axis=1)
    xyz=v@n
    d=xyz/hs[:,None]
    assert np.max(abs(np.linalg.norm(d,axis=1)-1))<1e-12
    hull=ConvexHull(d);inradius=min(-hull.equations[:,3]/np.linalg.norm(hull.equations[:,:3],axis=1))
    rows.append(dict(radius=radius,frames=len(seen),rays=len(v),height_max=int(max(hs)),max_frame_gamma=float(max(np.sum(a)/4 for a in frames)),inradius=float(inradius)))
    if radius==6:break
    nxt=[]
    for a in front:
        for b in R:
            c=a@b;k=tuple(c.flatten())
            if k not in seen:seen.add(k);nxt.append(c)
    front=nxt
assert rows[1]['rays']==8 and abs(rows[1]['inradius']-1/np.sqrt(3))<1e-12
# exact unbounded clock cost on a parabolic reflection subgroup
P=np.linalg.matrix_power(R[0]@R[1]@R[2],2)
N=P-np.eye(4,dtype=int)
assert np.array_equal(N@N@N,np.zeros((4,4),int))
assert np.array_equal(np.sum(N,axis=0),[6,9,12,0])
assert np.array_equal(np.sum(N@N,axis=0),[18,18,18,0])
ptest=[]
for m in [1,2,3,5,10,100,1000]:
    h=np.sum(np.linalg.matrix_power(P,m),axis=0)
    assert np.array_equal(h,[9*m*m-3*m+1,9*m*m+1,9*m*m+3*m+1,1])
    ptest.append(dict(m=m,heights=h.tolist()))
# quantum effects and same-spectrum async walks
I=np.eye(2);sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def naimark(d,spin):
    if spin==.5:
        E=np.array([(I+np.einsum('i,ijk->jk',v,sig))*1/len(d) for v in d])
    else:
        S=np.array([sym.T@(np.kron(x,I)+np.kron(I,x))@sym/2 for x in sig])
        E=[]
        for v in d:
            a=np.einsum('i,ijk->jk',v,S)
            _,U=eigh(a);u=U[:,-1]
            E.append(3/len(d)*np.outer(u,u.conj()))
        E=np.array(E)
    k=len(E[0]);V=np.array([eigh(e)[1][:,-1].conj()*np.sqrt(eigh(e)[0][-1]) for e in E])
    assert np.linalg.norm(V.conj().T@V-np.eye(k))<1e-12
    return E,V
E,V=naimark(n,.5);C=2*V@V.conj().T-np.eye(4)
sym=np.array([[1,0,0],[0,1/np.sqrt(2),0],[0,1/np.sqrt(2),0],[0,0,1]])
V3=np.kron(V,I)@sym;C3=2*V3@V3.conj().T-np.eye(8)
C0=np.ones((4,4))/2-np.eye(4)
def asyncwalk(h,x,k,C,r):
    s=[(i,t,u) for i,hi in enumerate(h) for t in range(hi) for u in range(r)]
    idx={v:a for a,v in enumerate(s)};D=np.eye(len(s),dtype=complex);M=np.zeros_like(D)
    initial=[idx[i,0,u] for i in range(4) for u in range(r)]
    D[np.ix_(initial,initial)]=C
    for c,(i,t,u) in enumerate(s):
        M[idx[i,(t+1)%h[i],u],c]=np.exp(-1j*x[i]@k/h[i])
    return M@D
rng=np.random.default_rng(13179)
asyncrows=[]
for a in [np.eye(4,dtype=int),R[0],R[0]@R[1],R[0]@R[1]@R[2]]:
    h=np.sum(a,axis=0);x=a.T@n
    maxpoly=0;maxunit=0
    for k in rng.uniform(-1,1,(12,3)):
        U=asyncwalk(h,x,k,C,1);W=asyncwalk(h,x,k,C3,2);S0=asyncwalk(h,x,k,C0,1)
        maxunit=max(maxunit,*(np.linalg.norm(y.conj().T@y-np.eye(len(y))) for y in [U,W,S0]))
        poly=np.convolve(np.poly(U),np.poly(S0))
        maxpoly=max(maxpoly,np.linalg.norm(np.poly(W)-poly))
    rates=[];err=[]
    for k in [.04,.02,.01,.005]:
        U=asyncwalk(h,x,k*n[0],C,1)
        z=-np.angle(np.linalg.eigvals(U))
        measured=sorted(z[np.argsort(abs(z))[:2]]/k)
        time=np.einsum('i,iab->ab',h,E)
        space=np.einsum('i,iab->ab',x@n[0],E)
        target=eigh(space,time,eigvals_only=True)
        err.append(float(max(abs(measured-target))))
        rates=target.tolist()
    assert maxunit<1e-11 and maxpoly<1e-7 and err[-1]<1e-4
    asyncrows.append(dict(heights=h.tolist(),spinor_dim=int(sum(h)),spinone_dim=int(2*sum(h)),poly_residual=maxpoly,unitary_residual=maxunit,velocities_along_old_ray=rates,slope_errors=err))
assert np.max(abs(np.array(asyncrows[1]['velocities_along_old_ray'])-[-7/9,-1/3]))<1e-12
# rank-one coherent POVMs on radius-one set: cube 3-design, independent maximal slopes
cube=np.vstack([n,-n]);Ec,Vc=naimark(cube,.5);Ef,Vf=naimark(cube,1)
Sgen=np.array([sym.T@(np.kron(x,I)+np.kron(I,x))@sym/2 for x in sig])
cube_res=[]
for eff,gen,v in [(Ec,sig,1/3),(Ef,Sgen,1/2)]:
    residual=np.linalg.norm(np.einsum('ij,iab->jab',cube,eff)-v*gen)
    assert residual<1e-12
    cube_res.append(float(residual))
cube_walk=[]
for v,Vi,dgen in [(1/3,Vc,2),(1/2,Vf,3)]:
    coin=2*Vi@Vi.conj().T-np.eye(8)
    err=[]
    for r in [.08,.04,.02,.01]:
        errors=[]
        for k in rng.normal(size=(20,3)):
            k=k/np.linalg.norm(k)*r
            U=np.diag(np.exp(-1j*cube@k))@coin
            assert np.linalg.norm(U.conj().T@U-np.eye(8))<1e-12
            theta=-np.angle(np.linalg.eigvals(U));low=sorted(theta[np.argsort(abs(theta))[:dgen]])
            target=np.linspace(-v*r,v*r,dgen)
            errors.append(max(abs(low-target))/r)
        err.append(float(max(errors)))
    assert err[-1]<1e-4
    cube_walk.append(dict(speed=v,slope_errors=err))
out=dict(status='PASS',reflection_gamma=1.25,relative_boost=.6,balls=rows,parabolic_heights=ptest,async_walk=asyncrows,cube_effect_residuals=cube_res,cube_walk=cube_walk)
print(json.dumps(out,indent=2));pathlib.Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
