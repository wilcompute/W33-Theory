"""Extract both action terms from two independent displacement probes and verify the three-probe volume."""
from chart import *
from itertools import product
def test():
    # Local conformal metric g=e^(2 f) I. Stay inside sampler chart by continuity.
    # f(0)=0 and fixed b,r. Change the mixing fraction to realize G(x)=exp(-2 f) I.
    q,y0,y1=rates(np.zeros(5))
    r=.25;m=6+2*r;y=(y0+y1)/2
    S=(8*(1-r)*y/3+r)/m
    w=np.r_[(1-r)*y*q,np.full(4,r/4),(1-r)*(1-y)]
    X=np.vstack([d,a,[0,0,0]])/np.sqrt(m*S)
    assert np.allclose((X.T*w)@X,np.eye(3))
    # Coordinate and orientation sign choices drop out of the infinitesimal contractions.
    tri=np.array(list(product(range(len(X)),repeat=3)))
    vol=np.sum(w[tri].prod(1)*np.linalg.det(X[tri])**2)
    assert np.isclose(vol,6)
    Q=np.array([[.11,.12,-.23],[.12,-.6,.09],[-.23,.09,.24]])
    L=X@Q@X.T
    K=np.sum(w[:,None]*w*(L**2-L.diagonal()[:,None]*L.diagonal()))
    assert np.isclose(K,np.trace(Q@Q)-np.trace(Q)**2)
    # trace of a centered holonomy. Transport a vector along a square using RK4.
    h=np.array([.12,-.08,.1])
    A=np.array([[.09,.02,.03],[.02,-.11,.01],[.03,.01,.2]])
    exact=-4*np.trace(A)-2*h@h
    def loop(u,v,e):
        x=-e*(u+v)/2
        z=v.copy()
        for t in [e*u,e*v,-e*u,-e*v]:
            def step(p,z):
                F=h@p+p@A@p/2
                activation=3*(m*S*np.exp(-2*F)-r)/(8*(1-r))
                assert y0<activation<y1
                l=h+A@p
                return -(t@l)*z-(z@l)*t+(z@t)*l
            k=step(x,z);l=step(x+t/2,z+k/2);o=step(x+t/2,z+l/2);p=step(x+t,z+o)
            z=z+(k+2*l+2*o+p)/6
            x=x+t
        return u@(v-z)/e**2
    rows=[]
    for e in [.08,.04,.02,.01]:
        approx=sum(w[i]*w[j]*(loop(u,v,e)+loop(u,v,-e))/2 for i,u in enumerate(X) for j,v in enumerate(X))
        rows.append([e,approx,approx-exact])
    assert abs(rows[-1][2])<1e-4
    return dict(triple=vol,kinetic=K,exact_R=exact,holonomy=rows)
if __name__=='__main__':print(test())
