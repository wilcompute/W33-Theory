"""Rational background/exponent checks and independent driven FLRW integration."""
from fractions import Fraction as Q
from math import exp
from scipy.integrate import solve_ivp
cnt=0
for d in range(2,16):
    for n in range(2*d):
        U,V=n*n,d*d
        if 2*U>=3*V: continue
        for A in (2*V+4*U,-3*V+2*U):
            assert A*A+(V-6*U)*A-2*(3*V-2*U)*(V+2*U)==0
        beta=Q(n,d); x=-2*beta; Om=1-x*x/6; Hp=-Q(3,2)-beta*beta
        assert (3+Hp)*x==-3*beta*Om
        assert -3+beta*x==2*Hp
        cnt+=1
print(cnt,"rational coupling checks")
b=Q(1,2); rm=-Q(3,2)+b*b; rp=1+2*b*b
fr=Q(1,2)-3*b*b; st=-Q(3,2)*(1-2*b*b/3)*(1+2*b*b)
sol=solve_ivp(lambda N,p:(p[1],-float(fr)*p[1]-float(st)*p[0]),(0.,4.),(0.,1.),rtol=1e-12,atol=1e-14,dense_output=True)
for N in (0,.25,1,2,4):
    expected=(exp(rp*N)-exp(rm*N))/float(rp-rm)
    got=sol.sol(N)[0]
    assert abs(expected-got)<2e-10*(1+abs(expected))
    print("N",N,"G",expected,"numerical",got)
print("beta .5, Omega 5/6; exact exponents",rp,rm,"fifth force relative to Newton",2*b*b)
