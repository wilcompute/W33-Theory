"""Moving simplicial mixed-bracket replay; standard-library only."""
from math import cos, pi, sin
from fractions import Fraction as F

P=2*pi
def v(x): return sin(P*x)+.1*sin(2*P*x)
def N(x): return .7+.3*sin(P*x+.4)
def Np(x): return .3*P*cos(P*x+.4)
nodes=(-.8611363115940526,-.3399810435848563,.3399810435848563,.8611363115940526)
weights=(.3478548451374539,.6521451548625461,.6521451548625461,.3478548451374539)

def replay(n):
    X=[i/n+.18*sin(P*i/n)/P for i in range(n+1)]
    q=[.4+sin(P*x+.61) for x in X]
    V=list(map(v,X))
    L=[(X[i+1]-x)*(1+.25*cos(P*(X[i+1]+x)/2)) for i,x in enumerate(X[:-1])]
    def integ(f,Y=X):
        total=0.
        for i in range(n):
            h=Y[i+1]-Y[i]
            for z,w in zip(nodes,weights):
                s=(z+1)/2
                x=Y[i]+s*h
                g=1+((1-s)*q[i]+s*q[i+1])**2
                total += .5*w*g*f(x,i,s,h)
        return total
    vh=lambda i,s:(1-s)*V[i]+s*V[i+1]
    bracket=integ(lambda x,i,s,h:L[i]*Np(x)*vh(i,s))
    continuum=integ(lambda x,i,s,h:L[i]*Np(x)*v(x))
    anomaly=integ(lambda x,i,s,h:N(x)*(V[i+1]-V[i]))
    bad_pred=integ(lambda x,i,s,h:h*Np(x)*vh(i,s))
    d=1e-5
    def fd(op):
        return (op([x+d*w for x,w in zip(X,V)])-op([x-d*w for x,w in zip(X,V)]))/(2*d)
    cov_fd=fd(lambda Y:integ(lambda x,i,s,h:L[i]*N(x),Y))
    bad_fd=fd(lambda Y:integ(lambda x,i,s,h:h*N(x),Y))
    assert abs(cov_fd-bracket)<1e-7 and abs(bad_fd-bad_pred-anomaly)<1e-7
    return n,abs(bracket-continuum),anomaly,abs(cov_fd-bracket),abs(bad_fd-bad_pred-anomaly)

# For the tent witness, candidate endpoint values (1,0,-1) give the
# minimizer: at fixed center the unconstrained end errors equal minus
# half the corresponding center errors. Completing the remaining square
# in the center value yields center=0.
def integrated_square(a,b,h): return h*(a*a+a*b+b*b)/3
assert integrated_square(F(-1),F(2),F(1,2))+integrated_square(F(-2),F(1),F(1,2)) == 1

# Directional derivatives of the DG Hamiltonian: unequal proper lengths.
delta=F(1,1000000)
A,B=F(2),F(3)
right=(B+A*delta/(1+delta)-B)/delta
left=(B/(1+delta)-B)/(-delta)
assert right == A/(1+delta) and left == B/(1+delta)
assert abs(right-left)>F(9,10)

rows=list(map(replay,(8,16,32,64,128,256)))
assert abs(rows[-1][2])>.05 and abs(rows[-2][1]/rows[-1][1]-4)<.01
print("cells, smooth-smearing mismatch, density anomaly, FD cov. residual, FD noncov. residual")
for row in rows: print(*row)
print("tent best L2 error=1; DG slope limits differ:", A,B)
