"""Dual geometry from Gram-only comparisons and postselected Clifford holonomy."""
import json,itertools
import numpy as np
from scipy.spatial import ConvexHull
from numpy.linalg import norm
I2=np.eye(2,dtype=complex); I=np.eye(4,dtype=complex)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]).astype(complex)
G=np.array([np.kron(X,I2),np.kron(Y,I2),np.kron(Z,X),np.kron(Z,Y)])
def cliff(x):return np.einsum('i,ijk->jk',x,G)
def P(x):return (I+cliff(x))/2
def p(a,b):return (1+a@b)/2
def rot(a,b):return (I+cliff(b)@cliff(a))/np.sqrt(2*(1+a@b))
def loop(xs,ids):
    W=P(xs[ids[0]]);prob=1.
    for a,b in zip(ids[:-1],ids[1:]):
        chance=p(xs[a],xs[b]);W=P(xs[b])@W/np.sqrt(chance);prob*=chance
    return W,prob
rng=np.random.default_rng(33157)
def triangle_form(g,i,j,k):
    c,d,e=g[i,j],g[j,k],g[k,i]
    return (1+c+d+e)/np.sqrt(2*(1+c)*(1+d)*(1+e))
def comm_form(g):
    den=2*np.prod([1+g[i,j] for i,j in [(0,1),(1,2),(2,0),(0,1),(1,3),(3,0)]])
    return np.linalg.det(g)*(1-g[0,1]**2)/den
max_triangle=max_comm=max_edge=max_iso=max_prob=0.
checked=0;rank3=0
for trial in range(2000):
    x=rng.normal(size=(4,4))
    if trial%4==0:x[:,-1]=0
    x/=norm(x,axis=1)[:,None];g=x@x.T
    if min(g[0,1],g[1,2],g[2,0],g[1,3],g[3,0])<-.999:continue
    checked+=1;rank3+=int(trial%4==0)
    A,pa=loop(x,[0,1,2,0]);B,pb=loop(x,[0,1,3,0]);P0=P(x[0])
    rho0=P0/2
    for a,b in [(0,1),(1,2),(2,0),(1,3),(3,0)]:
        U=rot(x[a],x[b]);W=P(x[b])@P(x[a])/np.sqrt(p(x[a],x[b]))
        max_edge=max(max_edge,norm(U@P(x[a])-W))
        max_iso=max(max_iso,norm(W.conj().T@W-P(x[a])))
    for W,pred in [(A,triangle_form(g,0,1,2)),(B,triangle_form(g,0,1,3))]:
        max_triangle=max(max_triangle,abs(np.trace(W)/2-pred))
    actual=1-np.trace(A@B@A.conj().T@B.conj().T)/2
    max_comm=max(max_comm,abs(actual-comm_form(g)))
    unnorm=P(x[0])@P(x[2])@P(x[1])@P0
    max_prob=max(max_prob,abs(np.trace(unnorm@rho0@unnorm.conj().T)-pa))
assert max(max_triangle,max_comm,max_edge,max_iso,max_prob)<1e-10
out={'random_trials':2000,'checked_trials':checked,'rank3_trials':rank3,'triangle_residual':max_triangle,'commutator_residual':max_comm,'edge_rotor_residual':max_edge,'isometry_residual':max_iso,'success_residual':max_prob}
# Coordinate triangles give exact spin holonomy with half-trace .5 for the commutator.
x=np.eye(4);A,pA=loop(x,[0,1,2,0]);B,pB=loop(x,[0,1,3,0])
W=A@B@A.conj().T@B.conj().T
assert abs(np.trace(W)/2-.5)<1e-15
out['orthogonal_triangles']={'triangle_success':pA,'commutator_half_trace':float((np.trace(W)/2).real),'equal_order_interference_plus_probability':float((1+np.trace(W).real/2)/2)}
# Arbitrary logical rotations from spherical triangles and exact Zeno subdivision.
tests=[]
for theta in [.1,.5,1.,2.5,-.7]:
    x=np.array([np.eye(4)[0],np.eye(4)[1],np.cos(theta)*np.eye(4)[1]+np.sin(theta)*np.eye(4)[2]])
    A,pA=loop(x,[0,1,2,0])
    base=P(x[0]);B=G[2]@G[1]
    ideal=(np.cos(theta/2)*I+np.sin(theta/2)*B)@base
    assert norm(A-ideal)<1e-13
    row={'theta':theta,'triangle_success':pA,'refined':[]}
    for n in [1,4,16,64]:
        points=[x[0]]
        for i,j in [(0,1),(1,2),(2,0)]:
            l=np.arccos(np.clip(x[i]@x[j],-1,1))
            for k in range(1,n+1):
                t=k/n;points.append((np.sin((1-t)*l)*x[i]+np.sin(t*l)*x[j])/np.sin(l))
        points=np.array(points);W,pW=loop(points,list(range(len(points))))
        pred=(np.cos(np.pi/(4*n))**4*np.cos(abs(theta)/(2*n))**2)**n
        assert abs(pW-pred)<1e-12 and norm(W-A)<1e-12
        row['refined'].append({'subdivisions':n,'success':pW})
    tests.append(row)
out['geodesic_subdivision']=tests
# Only input here is Gram. No coordinate factorization to identify dual vertices and volumes.
def dual(g):
    n=len(g);comb=np.array(list(itertools.combinations(range(n),4)));blocks=g[comb[:,:,None],comb[:,None,:]]
    good=np.linalg.det(blocks)>1e-10
    comb=comb[good];blocks=blocks[good]
    coef=np.linalg.solve(blocks,np.ones((len(blocks),4,1)))[...,0]
    support=np.einsum('fij,fi->fj',g[comb],coef)
    good=support.max(axis=1)<1+1e-8
    F=comb[good];coef=coef[good]
    Yc=np.zeros((len(F),n))
    for k,f in enumerate(F):Yc[k,f]=coef[k]
    dualGram=Yc@g@Yc.T
    ridges={}
    for k,f in enumerate(F):
        for ij in itertools.combinations(f,2):ridges.setdefault(tuple(ij),[]).append(k)
    areas=np.zeros_like(g);vols=np.zeros(n)
    for (i,j),ids in ridges.items():
        z=Yc[ids].mean(0)
        for a,b in itertools.combinations(ids,2):
            if len(set(F[a])&set(F[b]))!=3:continue
            D=np.array([Yc[a]-z,Yc[b]-z])
            areas[i,j]+=np.sqrt(max(0,np.linalg.det(D@g@D.T)))/2
            for k in (i,j):
                Q=np.array([Yc[a]-z,Yc[b]-z,np.eye(n)[k]-z])
                vols[k]+=np.sqrt(max(0,np.linalg.det(Q@g@Q.T)))/6
        areas[j,i]=areas[i,j]
    return F,Yc,dualGram,areas,vols
def control(x):
    n=len(x);g=x@x.T;F,Yc,dualGram,A,V=dual(g)
    H=ConvexHull(x); assert H.equations[:,-1].max()<0
    assert {tuple(sorted(f)) for f in H.simplices}=={tuple(f) for f in F}
    yy=Yc@x
    raw=np.linalg.solve(x[F],np.ones((len(F),4,1)))[...,0]
    assert norm(raw-yy)<1e-9
    volumes=[]
    for i in range(n):
        vs=raw[np.any(F==i,axis=1)]
        B=np.linalg.svd(vs-vs.mean(0),full_matrices=False)[2][:3].T
        volumes.append(ConvexHull(vs@B).volume)
    volumes=np.array(volumes)
    primalVol=sum(np.sqrt(np.linalg.det(g[f[:,None],f[None,:]]))/24 for f in F)
    reldual=abs(V.sum()/4-ConvexHull(raw).volume)/ConvexHull(raw).volume
    relprimal=abs(primalVol-H.volume)/H.volume
    mask=(A>0);balance=np.zeros_like(g); balance[mask]=A[mask]*(1-g[mask])/np.sqrt(1-g[mask]**2)
    volerr=np.max(abs(balance.sum(1)/3-V)/V)
    err=np.max(abs(volumes-V)/V)
    assert max(reldual,relprimal,volerr,err)<1e-9
    return {'points':n,'dual_vertices':len(F),'ridges':int(mask.sum()/2),'primal_volume':primalVol,'dual_volume':V.sum()/4,'dual_volume_relative_error':reldual,'primal_volume_relative_error':relprimal,'cell_volume_relative_error':err,'ridge_pyramid_relative_error':volerr}
tests=[control(np.vstack([np.eye(4),-np.eye(4)]))]
for n in [12,24,40]:
    # Ensure origin interior with the eight coordinate directions plus random unit vectors.
    xx=rng.normal(size=(n-8,4));xx/=norm(xx,axis=1)[:,None]
    tests.append(control(np.vstack([np.eye(4),-np.eye(4),xx])))
out['gram_only_geometry']=tests
print(json.dumps(out,indent=2))
