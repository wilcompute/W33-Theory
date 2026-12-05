"""Metric structure function from finite normal-lapse loops on triangular meshes."""
import json
import numpy as np
from scipy.sparse import coo_matrix

ETA=np.array([-1.,1.,1.])

def mesh(L):
    # Nonequally spaced chart and alternating diagonals, with no abstract
    # rectangular central-difference formula used in the reconstruction.
    f=np.linspace(0,1,L+1)
    u=f+.08*np.sin(2*np.pi*f)
    v=f-.06*np.sin(2*np.pi*f)
    P=np.array([(x,y) for x in u for y in v])
    triangles=[]
    for i in range(L):
        for j in range(L):
            a=i*(L+1)+j;b=a+L+1;c=a+1;d=b+1
            triangles.extend([(a,b,d),(a,d,c)] if (i+j)%2 else [(a,b,c),(b,d,c)])
    n=len(P);w=np.zeros(n);I=[];J=[];V=[]
    for tri in triangles:
        p=P[list(tri)]
        A=np.c_[np.ones(3),p]
        area=np.linalg.det(A)/2
        assert area>0
        grad=np.linalg.inv(A)[1:,:]
        for i in tri:
            w[i]+=area
            for j,k in enumerate(tri):
                I.append(i);J.append(k);V.append(area*grad[:,j])
    V=np.array(V)/w[I,None]
    D=[coo_matrix((V[:,a],(I,J)),shape=(n,n)).tocsr() for a in range(2)]
    for a in range(2):
        assert np.max(np.abs(D[a]@P-np.eye(2)[a]))<1e-11
        assert np.max(np.abs(D[a]@np.ones(n)))<1e-11
    return P,D,np.asarray(triangles),max(w)/min(w)

def normal(X,D):
    E=np.stack([d@X for d in D],axis=1)
    g=(E*ETA)@E.transpose(0,2,1)
    assert np.min(np.linalg.eigvalsh(g))>0
    # Ordinary cross product gives a covector; raise with Minkowski metric.
    n=np.cross(E[:,0,:],E[:,1,:])*ETA
    n*=np.where(n[:,0]<0,-1,1)[:,None]
    n/=np.sqrt(-np.sum(n*n*ETA,axis=1))[:,None]
    return E,g,n

def predictions(X,D,N,M):
    E,g,n=normal(X,D)
    # Finite-stencil overlap corrected gradient:
    # c_ia = sum_j D_a[i,j](N_i M_j-M_i N_j)(-n_i dot n_j).
    def grad(F):
        return np.stack([-np.sum(n*ETA*(d@(F[:,None]*n)),axis=1) for d in D],axis=1)
    c=N[:,None]*grad(M)-M[:,None]*grad(N)
    c0=np.stack([N*(d@M)-M*(d@N) for d in D],axis=1)
    lift=lambda c:np.einsum('nai,na->ni',E,c)
    solve=lambda G,b:np.linalg.solve(G,b[...,None])[...,0]
    return lift(solve(g,c)),lift(solve(g,c0)),lift(c0),n

def midpoint(X,F,dt,D):
    f=lambda Y:F[:,None]*normal(Y,D)[2]
    Y=X+dt*f(X)
    for _ in range(100):
        Z=X+dt*f((X+Y)/2)
        if np.max(np.abs(Y-Z))<4e-15:return Z
        Y=Z
    raise ArithmeticError("Implicit midpoint failed to converge")

def loop(X,N,M,e,D):
    for F,dt in ((M,e),(N,e),(M,-e),(N,-e)):
        X=midpoint(X,F,dt,D)
    return X

def isometry_case(P,D,N,M):
    flat=np.c_[np.zeros(len(P)),P]
    stretched=np.c_[np.zeros(len(P)),2*P[:,0],P[:,1]/2]
    B,plain,blind,n=predictions(flat,D,N,M)
    H,plain2,blind2,n2=predictions(stretched,D,N,M)
    assert np.max(np.abs(n-n2))<1e-14 and np.max(np.abs(H-plain2))<1e-12
    assert np.max(np.abs(B-blind))<1e-12
    assert np.max(np.abs(B[:,1]/2-H[:,1]))<1e-12
    assert np.max(np.abs(2*B[:,2]-H[:,2]))<1e-12
    Ez=loop(loop(stretched,N,M,.0004,D),N,M,-.0004,D)
    rate=(Ez-stretched)/(2*.0004**2)
    assert np.max(np.abs(rate-H))<.003
    return dict(normal_difference=float(np.max(np.abs(n-n2))),
                wrong_metric_blind_inf=float(np.max(np.abs(H-blind2))),
                finite_loop_inf=float(np.max(np.abs(H-rate))))

def metric_from_two_loops(P,D,X,e=.0008):
    # Read tangential chart displacement using known frame E and subtract
    # the small normal component at finite e. Overlap matrix C needs the
    # normals, while the inverse metric candidate comes from the loop data.
    E,g,n=normal(X,D)
    one=np.ones(len(P))
    betas=[]; C=[]; C0=[]
    for a in range(2):
        M=P[:,a]
        Y=loop(loop(X,one,M,e,D),one,M,-e,D)
        drift=(Y-X)/(2*e**2)
        chart=np.concatenate((E,n[:,None,:]),axis=1).transpose(0,2,1)
        betas.append(np.linalg.solve(chart,drift[...,None])[:,:2,0])
        C.append(np.stack([-np.sum(n*ETA*
                              ((d@(M[:,None]*n))-M[:,None]*(d@n)),axis=1)
                            for d in D],axis=1))
        C0.append(np.stack([d@M for d in D],axis=1))
    C=np.stack(C,axis=2); C0=np.stack(C0,axis=2); V=np.stack(betas,axis=2)
    assert np.max(np.abs(C0-np.eye(2)))<1e-11
    target=np.linalg.inv(g); arrived=V@np.linalg.inv(C)
    er=float(np.max(np.abs(arrived-target))); omit=float(np.max(np.abs(V-target)))
    assert np.min(np.abs(np.linalg.det(C)))>.1 and er<.001
    return dict(finite_metric_error=er, ignoring_normal_overlap_error=omit,
                local_min_det_overlap_matrix=float(np.min(np.linalg.det(C))))

def field(P):
    u,v=P.T
    N=.9+.26*u-.17*v+.33*u*v
    M=1.1-.3*u+.31*v+.21*u*u-.22*v*v
    # Non-affine embedding in all three ambient coordinates.
    X=np.c_[.09*np.sin(2*np.pi*u)*np.cos(np.pi*v)+.17*u*v,
            1.4*u+.2*v+.05*u*v, .68*v-.08*u+.03*v*v]
    return X,N,M

def continuum(P,N,M):
    u,v=P.T
    EU=np.stack([.18*np.pi*np.cos(2*np.pi*u)*np.cos(np.pi*v)+.17*v,
                 1.4+.05*v,-.08*np.ones_like(u)],axis=1)
    EV=np.stack([-.09*np.pi*np.sin(2*np.pi*u)*np.sin(np.pi*v)+.17*u,
                 .2+.05*u,.68+.06*v],axis=1)
    E=np.stack([EU,EV],axis=1)
    g=(E*ETA)@E.transpose(0,2,1)
    dN=np.stack([.26+.33*v,-.17+.33*u],axis=1)
    dM=np.stack([-.3+.42*u,.31-.44*v],axis=1)
    c=N[:,None]*dM-M[:,None]*dN
    return np.einsum('nai,na->ni',E,np.linalg.solve(g,c[...,None])[...,0])

def test(L):
    P,D,F,area_ratio=mesh(L)
    X,N,M=field(P)
    B,metric,blind,n=predictions(X,D,N,M)
    edges=X[F[:,1:]]-X[F[:,:1]]
    g_faces=(edges*ETA)@edges.transpose(0,2,1)
    assert np.min(np.linalg.eigvalsh(g_faces))>0
    C=continuum(P,N,M); interior=np.all((P>.15)&(P<.85),axis=1)
    continuum_error=float(np.max(np.abs(B[interior]-C[interior])))
    assert np.max(np.abs(np.sum(B*n*ETA,axis=1)))<1e-12
    back=midpoint(midpoint(X,N,.001,D),N,-.001,D)
    assert np.max(np.abs(back-X))<1e-13
    norm=lambda Z:float(np.max(np.abs(Z)))
    trace=[]
    for e in (.0064,.0032,.0016,.0008):
        Y=loop(X,N,M,e,D)
        U=loop(Y,N,M,-e,D)
        d=(Y-X)/e**2
        sym=(U-X)/(2*e**2)
        trace.append(dict(step=e,one_loop_error=norm(d-B),paired_loop_error=norm(sym-B),
                          paired_normal_error=norm(np.sum(sym*n*ETA,axis=1))))
    if L<=12:
        assert trace[-1]['paired_loop_error']<trace[-2]['paired_loop_error']*.32
    assert trace[-1]['paired_loop_error']<.05*norm(B-blind)
    return dict(L=L,vertices=len(P),triangles=len(F),interior_continuum_error=continuum_error,patch_area_ratio=float(area_ratio),
                metric_blind_error=norm(B-blind),overlap_omitting_error=norm(metric-B),
                reversibility_error=norm(back-X),trace=trace)

if __name__=='__main__':
    P,D,_,_=mesh(8)
    X,N,M=field(P)
    result=dict(meshes=[test(L) for L in (6,12,24)],
                same_normals_anisotropic_flat_case=isometry_case(P,D,N,M),
                inverse_metric_loop_control=metric_from_two_loops(P,D,X))
    print(json.dumps(result,indent=2))
