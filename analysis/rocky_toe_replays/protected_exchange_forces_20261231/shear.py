"""Tetrahedral native five-shear metric, projective spin lift and Berry response."""
import itertools as it, json, numpy as np
from scipy.linalg import expm
from scipy.sparse import csr_matrix, eye, kron, diags
from scipy.sparse.linalg import eigsh
I=np.eye(2); X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1])
G=np.array([np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y),np.kron(Z,Z)])
Id=np.eye(4); edges=list(it.combinations(range(4),2))
e=np.eye(6); d=[]; s=[]
while len(d)<3:
    i=next(i for i in range(6) if all(abs(z[i])<.1 for z in d))
    j=edges.index(tuple(sorted(set(range(4))-set(edges[i]))))
    d.append((e[i]-e[j])/np.sqrt(2));s.append((e[i]+e[j])/np.sqrt(2))
Q=np.array(d+[(s[0]-s[1])/np.sqrt(2),(s[0]+s[1]-2*s[2])/np.sqrt(6)]).T
Ks=np.diag([4,4,4,6,6]); S=np.diag(np.sqrt(np.diag(Ks)))
A=np.array([[int(len(set(a)&set(b))==1) for b in edges] for a in edges])
assert np.max(abs(Q.T@(4*np.eye(6)-A)@Q-Ks))<1e-12
def gamma(v):return np.einsum('a,aij->ij',v,G)
def edgeperm(p):
    O=np.zeros((6,6))
    for j,a in enumerate(edges):O[edges.index(tuple(sorted(p[i] for i in a))),j]=1
    return Q.T@O@Q
generators=[]; err=0.
for j in range(3):
    p=list(range(4));p[j],p[j+1]=p[j+1],p[j]
    O=edgeperm(p); ev,V=np.linalg.eigh(O)
    u,v=V[:,0],V[:,1];L=gamma(u)@gamma(v)
    assert sum(ev<0)==2
    err=max(err,np.max(abs(L@L+Id)),np.max(abs(L@G@L.conj().T-np.array([gamma(O[:,k]) for k in range(5)]))))
    generators.append(L)
def key(M):
    M=np.round(M,10); return tuple((int(round(z.real*1e9)),int(round(z.imag*1e9))) for z in M.flat)
group={key(Id):Id}; queue=[Id]
while queue:
    L=queue.pop()
    for R in generators:
        N=L@R;k=key(N)
        if k not in group:group[k]=N;queue.append(N)
        assert len(group)<=48
assert len(group)==48 and np.max(abs(generators[0]@generators[2]+generators[2]@generators[0]))<1e-12
image={key(np.array([[np.trace(G[i]@L@G[j]@L.conj().T).real/4 for j in range(5)] for i in range(5)])) for L in group.values()}
assert len(image)==24
rng=np.random.default_rng(31694)
metric_error=0.; curvature_error=0.; finite_err=0.; chern_err=0.; min_curv=10.; max_curv=0.
def energy(x):return -np.linalg.norm(S@x)
def geom(x):
    y=S@x;r=np.linalg.norm(y);n=y/r; P=(Id-gamma(n))/2
    dn=(np.eye(5)-np.outer(n,n))@S/r
    dP=-np.array([gamma(dn[:,i]) for i in range(5)])/2
    g=np.array([[np.trace(P@a@b).real/2 for b in dP] for a in dP])
    F=np.array([[1j*P@(a@b-b@a)@P for b in dP] for a in dP])
    return r,n,P,dn,g,F
for _ in range(160):
    x=rng.normal(size=5); r,n,P,dn,g,F=geom(x)
    H=(Ks-S@np.outer(n,n)@S)/r
    metric_error=max(metric_error,np.max(abs(4*r*g-H)))
    # Energy Hessian finite difference against metric
    v=rng.normal(size=5);v/=np.linalg.norm(v); h=2e-4
    finite_err=max(finite_err,abs((energy(x+h*v)-2*energy(x)+energy(x-h*v))/h**2+v@H@v))
    for i,j in it.combinations(range(5),2):
        lam=np.linalg.eigvalsh(F[i,j]); norm=max(abs(lam))
        curvature_error=max(curvature_error,abs(norm-2*np.sqrt(max(g[i,i]*g[j,j]-g[i,j]**2,0))))
        assert abs(np.trace(F[i,j]))<1e-11
    # compute oriented Chern density scalar on unit y-sphere using arbitrary tangent frame
    B=np.linalg.qr(np.column_stack([n,rng.normal(size=(5,4))]))[0][:,1:]
    if np.linalg.det(np.column_stack([n,B]))<0:B[:,0]*=-1
    DP=-np.array([gamma(B[:,k]) for k in range(4)])/2
    tr=sum(((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4)))*np.trace(P@DP[p[0]]@DP[p[1]]@DP[p[2]]@DP[p[3]]) for p in it.permutations(range(4)))
    chern_err=max(chern_err,abs(abs(tr)-3.))
    min_curv=min(min_curv,tr.real);max_curv=max(max_curv,tr.real)
# Holonomy in rank-two ground space via polar Kato overlap around two great small circles, same base.
n0=np.array([0.,0,0,0,1.])
def frame(n):
    _,v=np.linalg.eigh(gamma(n));return v[:,:2]
def hol(i,j,steps):
    # meridian from north to theta then loop latitude then back; all in coordinate 3-plane.
    theta=.9; nodes=[]
    for z in np.linspace(0,theta,steps//4+1):
        n=np.cos(z)*n0;n[i]=np.sin(z);nodes.append(n)
    for phi in np.linspace(0,2*np.pi,steps+1)[1:]:
        n=np.cos(theta)*n0;n[i]=np.sin(theta)*np.cos(phi);n[j]=np.sin(theta)*np.sin(phi);nodes.append(n)
    for z in np.linspace(theta,0,steps//4+1)[1:]:
        n=np.cos(z)*n0;n[i]=np.sin(z);nodes.append(n)
    frames=[frame(n) for n in nodes];U=np.eye(2,dtype=complex)
    for V,W in zip(frames[1:],frames[:-1]):
        a,_,b=np.linalg.svd(V.conj().T@W);U=a@b@U
    return frames[0].conj().T@frames[-1]@U
hols=[]
for nstep in [64,128,256]:
    U,V=hol(0,1,nstep),hol(0,2,nstep)
    hols.append(dict(steps=nstep,trace=float(np.trace(U).real),commutator_norm=float(np.linalg.norm(U@V-V@U))))
# matched elastic quadratic yields exact ellipsoid of minima, gap and Hessian radial.
elastic=[]
for kappa in [.3,1,2.5]:
    for _ in range(20):
        u=rng.normal(size=5);u/=np.linalg.norm(u);x=np.linalg.solve(S,u/kappa)
        r,n,P,dn,g,F=geom(x);value=kappa*x@Ks@x/2-r
        assert abs(value+1/(2*kappa))<1e-12
        H=kappa*Ks-4*r*g
        eig=np.linalg.eigvalsh(H)
        assert np.max(abs(eig[:4]))<1e-11 and eig[-1]>0
    elastic.append(dict(kappa=kappa,radius=1/kappa,gap=2/kappa,energy=-1/(2*kappa)))
assert metric_error<1e-11 and curvature_error<1e-11 and chern_err<1e-11 and finite_err<1e-6
# Fully quantized five-coordinate comparator: symmetric total occupation cutoff.
vibronic=[]
for N in [3,5,7]:
    states=[a for a in it.product(range(N+1),repeat=5) if sum(a)<=N]
    lookup={a:i for i,a in enumerate(states)}; dim=len(states)
    C=[]
    for j in range(5):
        row=[];col=[];data=[]
        for k,a in enumerate(states):
            if a[j]:
                b=list(a);b[j]-=1;row.append(lookup[tuple(b)]);col.append(k);data.append(np.sqrt(a[j]))
        V=csr_matrix((data,(row,col)),shape=(dim,dim));C.append(V+V.T)
    for coupling in [.3,.8,1.4]:
        H=kron(diags([float(sum(a)) for a in states]),eye(4),format='csr')
        for j in range(5):H=H+coupling*kron(C[j],csr_matrix(G[j]),format='csr')
        ev=np.sort(eigsh(H,k=16,ncv=72,which='SA',v0=np.random.default_rng(42).normal(size=dim*4),tol=1e-11,return_eigenvectors=False))
        # symmetry guarantees multiplet, use robust numeric tolerance and distinguish first higher energy
        assert ev[3]-ev[0]<1e-8 and ev[4]-ev[0]>1e-4
        vibronic.append(dict(N=N,dimension=4*dim,coupling=coupling,ground=float(ev[0]),ground_spread=float(ev[3]-ev[0]),gap=float(ev[4]-ev[0])))
out=dict(spin_lift_order=len(group),vector_image_order=len(image),generator_residual=err,disjoint_lifts_anticommute=True,shape_tests=160,
metric_stiffness_residual=metric_error,finite_difference_residual=finite_err,curvature_area_residual=curvature_error,
chern_density_range=[min_curv,max_curv],chern_density_residual=chern_err,second_chern_magnitude=1,holonomy=hols,matched_elastic_shells=elastic,quantized_vibronic=vibronic)
print(json.dumps(out,indent=2))
