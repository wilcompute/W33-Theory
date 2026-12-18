"""Grid exchange, shell Green function, homogeneous path gravity and force diagnostics."""
import json
from pathlib import Path
import numpy as np
import sympy as s
from scipy.optimize import brentq
from scipy.linalg import expm

def read(name):return json.loads(Path(__file__).with_name(name).read_text())

def run():
    code=read('toe_20261217_holocycle.json')['stats']['phase_gate']
    masks=code['triads']
    def phase(v):return sum((u&v)==u for u in code['monomials'])%2
    A=np.array([[phase(x^y) for x in masks.values()] for y in masks.values()])
    g=read('toe_20261217_cubic_oscillator.json')['grids']
    C=read('toe_20261217_triad_fibers.json')['triad_to_grid']
    B=np.array([[len(set(h)&set(g[C[i][0]]))%2 for h in g] for i in masks])
    I=np.eye(40,dtype=int)
    L=12*I-A
    assert np.array_equal(B@B.T,6*L-48*I+12)
    H=np.block([[np.zeros_like(A),B],[B.T,np.zeros((120,120))]])
    eigen,count=np.unique(np.round(np.linalg.eigvalsh(H)**2,7),return_counts=True)
    assert list(eigen)==[0,12,48,432] and list(count)==[80,48,30,2]
    t=np.pi/(2*np.sqrt(12))
    amp=expm(-1j*t*H)[:40,:40]
    assert np.allclose(amp,-(L@(L-10*I))/96-np.ones_like(A)/40)
    assert np.allclose(np.sum(abs(amp)**2,axis=0),.4)
    Q=s.Matrix([[12,-12,0],[-1,10,-9],[0,-4,4]])
    N=s.diag(1,12,27)
    K=N*Q
    for a,b in zip(I,A):
        S=np.stack([a,b,1-a-b],axis=1)
        assert np.array_equal(L@S,S@np.array(Q,int))
        assert np.array_equal(S.T@S,np.array(N,int))
    z=s.symbols('z')
    G=s.apart((z*N+K).inv()[0,0],z)
    assert s.simplify(40*G-1/z-24/(z+10)-15/(z+16))==0
    # Pair potential, lapses and flat FRW with dot(a_i)/l_i common.
    r,p,u,y,D=s.symbols('r p u y D',positive=True)
    l=s.symbols('l:3',positive=True)
    def edge(i,a,b):
        k=s.diag(1-l[i+1]/l[i],*([1-b/a]*3))
        return s.cancel(l[i]*a**3*(s.trace(k)**2-s.trace(k*k))/2)
    V=12*edge(0,1,r)+108*edge(1,r,p)
    assert s.hessian(V,l)==s.zeros(3)
    E=s.Matrix([n*a*y+V.diff(j)-d for n,a,j,d in zip([1,12,27],[1,r,p],l,[D,0,0])])
    Y=12*r*r*(1-u)/u
    F=r-1+r**3*(1-u)*(4/u+9*(2-u))
    density=Y+36*(1-r)*(2-r)
    assert (E.subs({y:Y,p:r*u,D:density})-s.Matrix([0,36*F,0])).applyfunc(s.factor)==s.zeros(3,1)
    def du(expr):return expr.diff(u)-expr.diff(r)*F.diff(u)/F.diff(r)
    slope=s.factor(du(Y)/du(density))
    assert slope.subs({u:1,r:1})==s.Rational(1,40)
    fn=s.lambdify((u,r),[Y,density,slope,r-3*density*du(r)/du(density),
                        r*u-3*density*du(r*u)/du(density)],'numpy')
    rows=[]
    for U in np.geomspace(1,1e-9,181):
        R=brentq(lambda x:x-1+x**3*(1-U)*(4/U+9*(2-U)),0,1,xtol=1e-15)
        vals=fn(U,R)
        rows.append([U,R,*vals])
    assert np.min(np.array(rows)[:,4:])>0 and min(np.diff(np.array(rows)[:,3]))>0
    # Four equally spaced samples after subtracting the Newtonian term.
    # Multiplication by separation strips the point potential's 1/r.
    results=[]
    for x in [.1,.25,.5,1,2,3]:
        a,b=np.exp(-x*np.array([1,4/np.sqrt(10)]))
        m=32*a**np.arange(1,5)+20*b**np.arange(1,5)
        d=m[0]*m[2]-m[1]**2
        assert np.isclose(d,640*a*b*(a-b)**2)
        roots=np.sort(np.roots([1,-(m[0]*m[3]-m[1]*m[2])/d,(m[1]*m[3]-m[2]**2)/d]))
        assert np.allclose(roots,[b,a])
        weights=np.linalg.solve([roots,roots**2],m[:2])
        assert np.allclose(weights,[20,32])
        results.append(dict(step=x,samples=m.tolist(),fractional_curvature=d/m[1]**2,
                            log_ratio=np.log(roots[0])/np.log(roots[1]),weights=weights.tolist()))
    return dict(spectrum_squared=dict(zip(map(str,eigen),map(int,count))),site_survival=.4,
                green=str(G),constraints=list(map(str,E)),columns=['u','r','y','density','dy_dD','l1','l2'],
                cosmology=rows,point_test=results)
if __name__=='__main__':
    data=run()
    print(data['cosmology'][::60],data['point_test'][3])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
