from pathlib import Path
import sys
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'record_sector_20270101'))
"""Exact polynomial test for a symmetry-breaking split, plus numerical local orientations."""
from sectors import np,C,X,t,group,it,step,json
def pf(M):
    # Fraction-free skew elimination, Python integers
    sign=1;prev=1
    for i in range(0,len(M),2):
        j=next((j for j in range(i+1,len(M)) if M[i,j]),None)
        if j is None:return 0
        if j!=i+1:
            M[[j,i+1]]=M[[i+1,j]]
            M[:,[j,i+1]]=M[:,[i+1,j]]
            sign=-sign
        u=M[i,i+2:];v=M[i+1,i+2:];pivot=M[i,i+1]
        D=M[i+2:,i+2:]
        Y=pivot*D-np.outer(u,v)+np.outer(v,u)
        assert not np.any(Y%prev)
        D[:]=Y//prev
        prev=pivot
    return sign*prev
R={(j,i):abs(next(R for R,P in group if (P==t[j]@t[i]).all())) for i,j in it.product(range(4),repeat=2)}
import sympy as s
def val(m,x,y,z):
    a=np.array([1-x-y,1+x-y,1+2*y])
    b=2-a
    A=C(a).imag.astype(int);B=C(b).imag.astype(int)
    return pf(np.block([[A[j,i]*(t[j]@t[i] if m==5 else R[j,i])*(1 if i*j==0 else z*z)-z*B[j,i]*np.eye(m,dtype=int) for i in range(4)] for j in range(4)]).astype(object))
r,c=s.symbols("r c")
from functools import lru_cache
val=lru_cache(None)(val)
def reconstruct(m):
    V=s.Matrix([[s.Rational(z*z+1,2*z)**j for j in range(m+1)] for z in range(2,m+3)]).inv()
    W=s.Matrix([[i**j for j in range(2*m+1)] for i in range(-m,m+1)]).inv()
    L=[]
    for z in range(2,m+3):
        L.append(W*s.Matrix([[s.Rational(val(m,x,y,z),z**(2*m)) for y in range(-m,m+1)] for x in range(-m,m+1)])*W.T)
    x,y,h=s.symbols('x y h')
    f=s.expand(sum(c**j*x**a*y**b*sum(V[j,i]*L[i][a,b] for i in range(m+1)) for j in range(m+1) for a,b in it.product(range(2*m+1),repeat=2)))
    # m port-zero sites, at most m negative and m positive net powers.
    for z in range(-m-1,-1):
        g=s.Poly(f.subs(c,s.Rational(z*z+1,2*z))*z**(2*m),x,y)
        assert all(g.eval({x:i,y:j})==val(m,i,j,z) for i,j in it.product(range(-m,m+1),repeat=2))
    # divide trivial line
    R=s.Rational(2,3)*(x*x+3*y*y)
    core=s.cancel(f/(6*(1-c+(1+c)*R)))
    assert core.is_polynomial()
    ta=s.factor(core.subs({x:0,y:0}))
    # D3 invariants r=|w|²/3 and h=product(w_i)^2
    labels=[(i,j) for i in range(m) for j in range(1+(m-1-i)//3)]
    ps=s.symbols('p:'+str(len(labels)))
    F=sum(P*R**i*(4*y*y*(x*x-y*y)**2)**j for P,(i,j) in zip(ps,labels))
    sol=list(s.linsolve(s.Poly(F-core,x,y).coeffs(),ps))[0]
    q=s.expand(sum(P*r**i*h**j for P,(i,j) in zip(sol,labels)))
    assert s.expand(q.subs({r:R,h:4*y*y*(x*x-y*y)**2})-core)==0
    w=s.Rational(1,3) if m==5 else -s.Rational(3,4)
    # h<=r^3/2
    B=s.Poly(q.subs(c,w),r,h)
    upper=B.coeff_monomial(1)+sum(max(a,0)*s.Rational(1,50)**(i+3*j)/2**j for (i,j),a in B.terms() if i+j)
    print(m,ta,s.factor(q.subs(c,1)),float(upper),q.subs(c,w))
    assert upper<0
    return dict(poly=str(q),origin=str(ta),witness=str(w),upper=str(upper))
if __name__=='__main__':
    (p/'nodes.json').write_text(json.dumps([reconstruct(m) for m in (5,6)],indent=1)+'\n')
