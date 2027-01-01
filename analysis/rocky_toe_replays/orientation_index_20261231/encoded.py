"""An unaddressed logical replacement for slot volume, and a record resource audit."""
import sympy as s
from math import log
from selector import basis,C,code,rep


def test():
    # In the cofactor representation a transposition carries det^3.
    X = -rep([1,0,2])
    Z = s.diag(*[s.Rational((a-b)*(b-c)*(c-a),2) for a,b,c in basis])
    Y = (Z*X-X*Z)/(2*s.I)
    assert code*Y==Y*code and Y**2*code==code
    assert (C-C.T)*code==s.zeros(10)
    B = (-Z+s.sqrt(3)*X)/2
    U = Z*B
    assert U**3*code==code and (U-U.T)*code==s.I*s.sqrt(3)*Y*code
    # The same two Pauli axes on each block give a unique paired minimum.
    even = code[:,basis.index((0,1,2))]*s.sqrt(3)
    frame = even.row_join(X*even)
    assert frame*frame.T==code
    x,y,z = [frame.T*A*frame for A in (X,Y,Z)]
    K = s.kronecker_product
    h = 2*s.eye(4)-K(x,x)-K(z,z)
    assert h.eigenvals()=={0:1,2:2,4:1}
    v = h.nullspace()[0]
    assert (K(y,s.eye(2))+K(s.eye(2),y))*v==s.zeros(4,1)
    return dict(gap=2,logical_trace=int(y.trace()))


def tape():
    # Swap direction is odd. Bit values are even under reversal.
    rows = []
    for eps in [.01,.1,.25,.5]:
        info = log(2)+eps*log(eps)+(1-eps)*log(1-eps)
        kl = 0.
        for bit in (0,1):
            for blank in (0,1):
                p = (.5*eps if blank else .5*(1-eps))
                r = (.5*eps if (bit^blank) else .5*(1-eps))
                kl += p*log(p/r)
        assert abs(kl-.5*(1-2*eps)*log((1-eps)/eps))<1e-12
        rows.append([eps,info,kl])
    return rows

if __name__=='__main__':
    print(test(),tape())
