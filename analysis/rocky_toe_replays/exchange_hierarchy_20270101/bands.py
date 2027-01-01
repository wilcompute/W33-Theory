from nodes import *
T={(j,i):next(U for U,P in group if (P==t[j]@t[i]).all()) for i,j in it.product(range(4),repeat=2)}
E=s.Symbol('E') # squared gap
def spectral(H,m):
    def sample(z,l):
        A=C([0,2,1]).imag.astype(int);B=C([2,0,1]).imag.astype(int)
        L=np.block([[A[j,i]*H[j,i]*(1 if i*j==0 else z*z)-z*l*B[j,i]*np.eye(m,dtype=int) for i in range(4)] for j in range(4)])
        return s.Rational(pf(L.astype(object)),z**(2*m)*l**m)
    pos=list(range(2,m+3));neg=list(range(-m-1,-1))
    def X(z):return s.Rational(z*z+1,2*z)
    V=s.Matrix([[X(z)**i for i in range(m+1)] for z in pos+neg])
    P=s.Matrix([[sample(z,l) for l in pos+neg] for z in pos+neg])
    I=V[:m+1,:].inv()
    D=I*P[:m+1,:m+1]*I.T
    assert V*D*V.T==P
    return s.expand(sum(D[i,j]*c**i*(1-2*E)**j for i,j in it.product(range(m+1),repeat=2)))
def certify(f):
    f=s.factor(f)
    print(f,flush=True)
    best=min((v[0],w) for w in [-1,1] for v,k in s.intervals(f.subs(c,w),eps=s.Rational(1,10**16)))
    a,w=best
    print(float(s.sqrt(a)),w)
    x,y=s.symbols('x y')
    g=s.Poly(f,c,E)
    b=sum(v*(w*(1-x))**i*(1+x)**(g.degree(c)-i)*(a*y)**j*(1+y)**(g.degree(E)-j) for (i,j),v in g.terms())
    assert all(v>0 for v in s.Poly(b,x,y).coeffs())
    # Also check c=-w (x infinity) at E=0
    assert f.subs({c:-w,E:0})>0 and f.subs({c:w,E:0})>0
    assert a>0
    return dict(polynomial=str(f),lower_squared=str(a),upper_squared=str(a+s.Rational(1,10**16)),edge=w)
if __name__=='__main__':
    trivial=10*(1-2*E)-2*c
    out=[certify(trivial)]
    for H,m in [({k:t[k[0]]@t[k[1]] for k in R},5),(R,6),(T,6)]:
        F=spectral(H,m)
        out.append(certify(s.cancel(F/(1 if H is T else trivial))))
    (p/'bands.json').write_text(json.dumps(out,indent=1)+'\n')
