from native import *
import sympy as s
r=s.Symbol('r')
def solve(h):
    # rational coordinates for covectors conjugate to the triangular basis
    v=s.Matrix([[1,0],[0,1],[-1,1]])
    d=v.col_join(-v)
    M=s.eye(7).row_join(s.zeros(7,2))
    for x in h:
        i,j=divmod(int(x),7)
        u=M[j,:]-M[i,:]
        u[:,7:]+=d[list(ports).index(j-i),:]
        for t in range(9):
            M[i,t]=s.expand(M[i,t]+r*u[t])
            M[j,t]=s.expand(M[j,t]-r*u[t])
    A=s.eye(7)-M[:,:7]+s.ones(7)/7
    b=(A.inv(method='DM')*M[:,7:]).applyfunc(s.cancel)
    D=s.zeros(2)
    for x in h:
        i,j=divmod(int(x),7)
        z=(b[j,:]-b[i,:]+d[list(ports).index(j-i),:]).applyfunc(s.cancel)
        b[i,:]+=r*z
        b[j,:]-=r*z
        D+=z.T*z
    V=s.Matrix([[1,0],[s.Rational(1,2),s.sqrt(3)/2]])
    return (r*(1-r)/7*V.T*D*V).applyfunc(s.factor)
if __name__=='__main__':
    for m in [(0,1,3),(0,1,2)]:
        D=solve(rounds(m)[0])
        print(D, D.subs(r,s.Rational(1,2)),s.factor(D.det()),flush=True)
