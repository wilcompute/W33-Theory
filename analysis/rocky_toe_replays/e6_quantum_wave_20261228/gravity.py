"""Run with python gravity.py > gravity.json. Requires NumPy and SymPy."""
import itertools as it
import json
import numpy as np
import sympy as s
from scipy.integrate import quad


def weights():
    a = s.Matrix([[s.sqrt(3),0],[-s.sqrt(3)/2,s.Rational(3,2)],
                  [-s.sqrt(3)/2,-s.Rational(3,2)]])
    return s.Matrix([row for j in range(3) for x in a.tolist() for y in a.tolist()
                     for v in [x+[-z for z in y]+[0,0]]
                     for row in [v[-2*j:]+v[:-2*j]]])


def moments(W):
    X = s.symbols('x:6')
    q = sum(t*t for t in X)
    v = W*s.Matrix(X)
    for n,c in enumerate([1,0,q,0,9*q**2/4]):
        assert s.expand(sum(z**n for z in v)/27-c)==0
    # All degrees through four agree with the sphere. Fifth need not agree.
    ranks=[]
    for d in range(1,7):
        M=s.Matrix([[r[i]*r[j]-int(i==j) for i,j in
                     it.combinations_with_replacement(range(d),2)] for r in W.tolist()])
        ranks.append(M.rank())
    assert ranks==[1,3,6,10,15,20]
    return ranks


def wave(K, angle, u):
    # Coordinates (z,t,x,y), u=(z-t)/sqrt(2). Fixed frequency one.
    c,sn=np.cos(angle),np.sin(angle)
    R=np.array([[c,-sn],[sn,c]])
    h=R@np.diag([-np.sin(u)**2,np.sinh(u)**2])@R.T
    dh=R@np.diag([-np.sin(2*u),np.sinh(2*u)])@R.T
    def lift(h):
        H=np.zeros((4,4))
        H[2:,2:]=h
        T=(2*H+np.trace(H)*np.eye(4))/3
        return ((K@T*K).sum(1)-np.trace(T))/27
    p=1/27+lift(h)
    dp=lift(dh)
    assert min(p)>0 and abs(sum(p)-1)<1e-12 and np.linalg.norm(p@K)<1e-12
    D=np.array([1.,-1.,0.,0.])/np.sqrt(2)
    # Independent calculation from horizontal projection of state derivatives.
    psi=np.sqrt(p)*np.exp(1j*K@np.array([np.sqrt(2)*u,0,.31,.27]))
    J=psi[:,None]*(1j*K+np.outer(dp/(2*p),D))
    Q=J.conj().T@(np.eye(27)-np.outer(psi,psi.conj()))@J
    F=float(sum(dp**2/p)/4)
    g=np.diag([1.,-1.,1.,1.])+F*np.outer(D,D)
    g[2:,2:]+=h
    assert np.max(abs(Q-(g+np.diag([0.,2.,0.,0.]))))<1e-12
    assert np.count_nonzero(np.linalg.eigvalsh(g)<0)==1
    return F,float(min(p))


def ricci():
    # Keep the unknown longitudinal Fisher term symbolic.
    u,v,x,y=s.symbols('u v x y')
    X=[u,v,x,y]
    F=s.Function('F')(u)
    g=s.diag(0,0,s.cos(u)**2,s.cosh(u)**2)
    g[0,0]=F
    g[0,1]=g[1,0]=-1
    inv=g.inv()
    I=range(4)
    G={(a,b,c):sum(inv[a,d]*(g[d,b].diff(X[c])+g[d,c].diff(X[b])
                      -g[b,c].diff(X[d]))/2 for d in I) for a,b,c in it.product(I,repeat=3)}
    def curvature(a,b,c,d):
        return s.simplify(G[a,d,b].diff(X[c])-G[a,c,b].diff(X[d])+
                          sum(G[a,c,e]*G[e,d,b]-G[a,d,e]*G[e,c,b] for e in I))
    assert all(s.simplify(sum(curvature(a,b,a,d) for a in I))==0
               for b,d in it.product(I,repeat=2))
    tide=[curvature(a,0,a,0) for a in (2,3)]
    assert tide==[1,-1]
    return list(map(int,tide))


def symbol(k):
    eta=s.diag(1,-1,1,1)
    p=s.Matrix(k)
    h=s.zeros(4)
    t=s.symbols('h:10')
    for j,(a,b) in enumerate(it.combinations_with_replacement(range(4),2)):
        h[a,b]=h[b,a]=t[j]
    n=(p.T*eta*p)[0]
    v=h*eta*p
    tr=s.trace(eta*h)
    E=n*h-p*v.T-v*p.T+tr*p*p.T+eta*((p.T*eta*v)[0]-n*tr)
    L=s.Matrix(list(E)).jacobian(t)
    assert (E*eta*p).applyfunc(s.expand)==s.zeros(4,1)
    return 10-L.rank()-4


def induced():
    # Scalar heat trace on two unit spheres. Remove the flat term.
    out=[]
    l=np.arange(500)
    for t in [.02,.005,.001,.0002]:
        Z=sum((2*l+1)*np.exp(-t*l*(l+1)))**2
        coeff=(t*t*Z-1)/t
        out.append([t,float(coeff)])
    assert abs(out[-1][1]-4/6)<.0001
    return out


if __name__=='__main__':
    W=weights()
    K=np.asarray(W[:,:4],float)
    samples=[]
    for a in [0.,np.pi/4,.21]:
        pairs=[wave(K,a,u) for u in np.linspace(-.5,.5,151)]
        shift=quad(lambda u:wave(K,a,u)[0]/2,-.5,.5)[0]
        samples.append(dict(angle=float(a),minimum=min(y for x,y in pairs),
                            max_F=max(x for x,y in pairs),shift=shift))
    modes=[symbol(k) for k in ([0,1,0,1],[0,2,0,1],[0,1,0,0])]
    assert modes==[2,0,0]
    print(json.dumps(dict(ranks=moments(W),tidal=ricci(),waves=samples,
                          Einstein_symbol_null_timelike_spacelike=modes,
                          scalar_heat_R_over_6=induced()),indent=2))
