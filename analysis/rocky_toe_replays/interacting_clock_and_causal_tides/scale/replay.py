import sympy as S
x,e=S.symbols('x e')
f=(x-1)*(x-2)*(x-3)+e*x
for i in (1,2,3):
    a,b=S.Rational(4*i-1,4),S.Rational(4*i+1,4)
    for l in [-S.Rational(1,20),S.Rational(1,20)]:
        assert f.subs({x:a,e:l})*f.subs({x:b,e:l})<0
    print(i,S.simplify((-S.diff(f,e)/S.diff(f,x)).subs({x:i,e:0})))
print('p2 derivative', S.diff(36-2*(11+e),e))
for k in range(1,6):
    t=S.symbols('t')
    assert S.integrate(t**(k+1)*(1-t)**(k+1),(t,0,1))/k==S.factorial(k+1)**2/(k*S.factorial(2*k+3))
