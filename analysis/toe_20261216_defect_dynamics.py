"""Exact Einstein-Maxwell tests in geometrized units, no gravitational fit."""
import sympy as s,json
from pathlib import Path
from itertools import product
r=range(4)
def check(coords,g,F,at=None):
    assert F==-F.T
    inv=s.diag(*(1/g[i,i] for i in r)) if at else g.inv()
    def d(h,i):return s.diff(h,coords[i])
    def simp(h):return h if at else s.factor(h)
    def ev(h):return s.factor(h.subs(at)) if at else simp(h)
    G=[[[simp(sum(inv[a,j]*(d(g[b,j],c)+d(g[c,j],b)-d(g[b,c],j)) for j in r)/2)
         for c in r] for b in r] for a in r]
    R=s.zeros(4)
    for b,c in product(r,repeat=2):
        R[b,c]=ev(sum(d(G[a][b][c],a)-d(G[a][b][a],c)+sum(
            G[a][k][a]*G[k][b][c]-G[a][k][c]*G[k][b][a] for k in r) for a in r))
    Fu=(inv*F*inv).applyfunc(simp)
    T=(2*F*inv*F.T-g*s.trace(F.T*Fu)/2).applyfunc(simp)
    assert (R-T.applyfunc(ev)).applyfunc(s.factor)==s.zeros(4)
    assert ev(s.trace(inv*T))==0
    for j in r:
        assert ev(sum(d(Fu[a,j],a)+sum(G[a][a][b]*Fu[b,j]+G[j][a][b]*Fu[a,b] for b in r) for a in r))==0
        assert ev(sum(inv[a,b]*(d(T[b,j],a)-sum(G[k][a][b]*T[k,j]+G[k][a][j]*T[b,k] for k in r))
                      for a,b in product(r,repeat=2)))==0
    for i,j,k in product(r,repeat=3):
        assert ev(d(F[j,k],i)+d(F[k,i],j)+d(F[i,j],k))==0
    return R

def run():
    t,x,y,z=s.symbols('t x y z')
    h=s.Symbol('U',positive=True)
    p,q,w,a,b,c,d,f=s.symbols('p q w a b c d f')
    M=s.Matrix([[a,b,c],[b,d,f],[c,f,-a-d]])
    v=s.Matrix([x,y,z])
    u=h+p*x+q*y+w*z+(v.T*M*v)[0]/2
    g=s.diag(-1/u**2,u**2,u**2,u**2)
    F=s.zeros(4)
    for j in range(1,4):
        F[j,0]=s.diff(1/u,v[j-1])
        F[0,j]=-F[j,0]
    R=check((t,x,y,z),g,F,{x:0,y:0,z:0})
    assert s.simplify(R[0,0]-(p*p+q*q+w*w)/h**6)==0
    # Jet of equal centres at +/-1, strength 1/8 evaluated at (0,1,0).
    point={h:1+s.sqrt(2)/8,p:0,q:-s.sqrt(2)/16,w:0}
    val=s.simplify(R[0,0].subs(point))
    assert val>0
    u,v=s.symbols('u v')
    E,B,A,C=[s.Function(k)(u) for k in ['E','B','A','C']]
    H=-(E**2+B**2)*(x*x+y*y)+A*(x*x-y*y)+2*C*x*y
    g=s.diag(0,0,1,1)
    g[0,0]=H
    g[1,0]=g[0,1]=-1
    F=s.zeros(4)
    F[0,2]=E
    F[0,3]=B
    F=F-F.T
    Rw=check((u,v,x,y),g,F)
    assert s.simplify(Rw[0,0]-2*(E**2+B**2))==0
    return dict(static_ricci=str(R),two_centre_Rtt=float(val),wave_ricci=str(Rw),
                maxwell_divergence=0,stress_divergence=0,bianchi_F=0)
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
