"""Check the local algebra of the phase obstruction. The global step is topological, see Life."""
import numpy as np,json,sympy as s

def check(d):
    D=d+2
    p=s.Symbol('p',positive=True)
    eta=[1]+[-1]*(D-1)
    x,y=s.symbols('x y')
    coefficient=0
    for i in range(D):
        for j in range(D):
            den=1-2*x*y*int(i==j)+eta[i]*eta[j]*x*x*y*y
            k=s.diff(den**(-p),x,2,y,2).subs({x:0,y:0})/4
            coefficient+=eta[i]*eta[j]*k
    rest=s.factor(coefficient-D*p*p)
    assert s.simplify(rest-D*p*(p-d))==0
    # Explicit Cayley transform from spin factor coordinates to the future cone.
    rng=np.random.default_rng(75)
    def delta(v):return v[0]**2-v[1:]@v[1:]
    def transform(v):
        u=np.r_[1.,np.zeros(D-1)]
        return (u-delta(v)*u+2*np.r_[0.,v[1:]])/delta(u-v)
    errors=[]
    for _ in range(80):
        z,w=rng.normal(size=(2,D))*.04
        b,c=transform(z),transform(w)
        e=np.r_[1.,np.zeros(D-1)]
        det=lambda a,b:delta((a+b)/2)
        normalized=det(b,c)/(det(b,e)*det(e,c))
        errors.append(abs(normalized-(1-2*z@w+delta(z)*delta(w))))
    assert max(errors)<1e-12
    return dict(d=d,remaining=str(rest),cayley_error=max(errors))
if __name__=='__main__':print(json.dumps([check(i) for i in (1,2,4,8)],indent=2))
