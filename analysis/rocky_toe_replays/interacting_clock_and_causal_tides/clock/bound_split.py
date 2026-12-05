"""Outward interval enclosure of the nonzero kicked-vacuum splitting."""
from itertools import product
from mpmath import iv
def main(n):
    iv.dps=32
    delta=iv.mpf(1)/260
    knots=[2-2*iv.cos(iv.pi*k/n) for k in range(n+1)]
    knots[0]=iv.mpf(0); knots[-1]=iv.mpf(4)
    a=b=iv.mpf(0)
    for i,j,k in product(range(n),repeat=3):
        x,y,z=(iv.mpf([knots[t].a,knots[t+1].b]) for t in (i,j,k))
        s=x+y+z; m=1+x**2; W2=m*(s+x**3)
        # Both C integrands are <= m sqrt(S)/(2 sqrt(1-delta^2 W2/4)).
        scale=1-delta**2*W2/4
        if i==j==k==0:
            u=m*iv.sqrt(s)/(2*iv.sqrt(scale)); A=B=iv.mpf([0,u.b])
        else:
            f=1/(2*iv.sqrt(W2*scale)); A=(m*x+y)*f; B=m*(y+z)*f
        a+=A;b+=B
    a/=n**3;b/=n**3
    d=(b-a)/4
    print(n,a,b,d)
    assert d.a>0
if __name__=='__main__':
    main(32)
