"""Reproduce the PG(3,3) two-star geometry and elastic tensor controls."""
from itertools import product
from math import exp, sqrt, tanh, log

def rank(rows):
    basis = {}
    for x in rows:
        while x:
            j = x.bit_length()
            if j not in basis:
                basis[j] = x
                break
            x ^= basis[j]
    return len(basis)

def pg():
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y)) % 3
    def norm(x):
        f = next(a for a in x if a)
        return tuple(f*a % 3 for a in x)
    pts = sorted({norm(x) for x in product(range(3),repeat=4) if any(x)})
    lines = sorted({tuple(sorted((i,j,*(
        pts.index(norm(tuple((a+c*b)%3 for a,b in zip(x,y))))
        for c in (1,2)))))
        for i,x in enumerate(pts) for j,y in enumerate(pts) if i<j})
    assert (len(pts),len(lines)) == (40,130)
    points = [sum(1<<l for l,line in enumerate(lines) if i in line) for i in range(40)]
    planes = [sum(1<<l for l,line in enumerate(lines)
              if all(dot(p,pts[i])==0 for i in line)) for p in pts]
    def supported(R):
        return 78-rank([x & ~R for x in points])-rank([z & ~R for z in planes])
    assert rank(points)==rank(planes)==39
    return points, planes, supported

def fidelity(coeffs, kernel):
    # Walsh coefficients of the square root of the syndrome law.
    n = len(coeffs)
    p = [sum((-1)**((k&x).bit_count()%2)*c for k,c in enumerate(coeffs))/n
         for x in range(n)]
    assert min(p)>=-1e-14 and abs(sum(p)-1)<1e-12
    hat = [sum((-1)**((k&x).bit_count()%2)*sqrt(max(0,px)) for x,px in enumerate(p))/sqrt(n)
           for k in range(n)]
    assert abs(sum(y*y for y in hat)-1)<1e-12
    return sum(hat[k]**2 for k in kernel)

def recover():
    stars, planes, s = pg()
    for i in range(40):
        for j in range(i+1,40):
            R = stars[i]|stars[j]
            A = stars[i]&stars[j]
            assert R.bit_count()==25 and A.bit_count()==1
            outside_A = R ^ A
            B = outside_A & -outside_A
            assert (s(R),s(A|B),s(R^A)) == (3,0,2)
            A2 = (stars[i]^A) & -(stars[i]^A)
            B2 = (R^A2) & -(R^A2)
            assert (s(A2|B2),s(R^A2)) == (0,1)
            # Incident planes are reconstructed from intersections: on a
            # point-star, an incident plane contains four lines, else zero.
            selected = [p for p in planes if bool(p&stars[i]) != bool(p&stars[j])]
            z = 0
            for row in selected:
                z ^= row
            assert len(selected)==18 and z==(R^A)
    print("780 point-star pairs: ranks ABC=3, AB=0, BC=2 (shared A), 1 (exclusive A)")
    for beta in (1.,2.,4.,8.):
        t = tanh(beta/2)
        u = (t+t**39)/(1+t**40)
        v = (t*t+t**38)/(1+t**40)
        z = (t**18+t**22)/(1+t**40)
        coeffs = [1,u,u,v,z,u*z,u*z,v*z]
        native = fidelity(coeffs, [0,3,4,7])
        other = fidelity(coeffs, [0,2])
        baseline = fidelity(coeffs, [0])
        assert native>baseline and other>baseline
        print("beta Delta, shared A, exclusive A, uniform BC:",beta,native,other,baseline)
    assert abs(fidelity([1]*8, [0,3,4,7])-.5)<1e-14
    assert abs(fidelity([1]*8, [0,2])-.25)<1e-14
    assert abs(fidelity([1]*8, [0])-.125)<1e-14
    for t in (0.,.2,.6,1.):
        s = sqrt(1-t*t)
        assert abs(fidelity([1,t,t,t*t], [0,3])-(1+s*s)/2)<1e-14
        assert abs(fidelity([1,t,t,t*t], [0])-((1+s)/2)**2)<1e-14

def tensor(k, cT2, end, steps):
    def fun(n, h, q):
        dust, rad = .3*exp(-3*n),.175*exp(-4*n)
        e2 = .525+dust+rad
        friction = 3-(3*dust+4*rad)/(2*e2)
        omega2 = (k*k*exp(-2*n)+8*cT2*rad)/e2
        return q,-friction*q-omega2*h
    dt,h,q = end/steps,1.,0.
    for i in range(steps):
        n = i*dt
        a,b = fun(n,h,q)
        c,d = fun(n+dt/2,h+dt*a/2,q+dt*b/2)
        e,f = fun(n+dt/2,h+dt*c/2,q+dt*d/2)
        g,j = fun(n+dt,h+dt*e,q+dt*f)
        h += dt*(a+2*c+2*e+g)/6
        q += dt*(b+2*d+2*f+j)/6
    return h,q

if __name__=="__main__":
    recover()
    print("e-fold upper bound for shear-free control:",log(4.5)/3)
    for k in (0,.5,1.,2.,4.):
        y = [tensor(k,x,1.,2000) for x in (0.,.25)]
        z = [tensor(k,x,1.,4000) for x in (0.,.25)]
        assert max(abs(a-b) for p,q in zip(y,z) for a,b in zip(p,q))<1e-10
        print("k/H0, fluid (h,h'), solid (h,h'):",k,*z)
    assert abs(tensor(0,.25,1.,2000)[0]-.9654274768)<1e-10
