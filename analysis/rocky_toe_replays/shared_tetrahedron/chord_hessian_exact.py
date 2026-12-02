"""Exact second action derivative at the regular six-vertex chordal S4."""
from sympy import Matrix, Rational as R, sqrt, acos, pi, eye, ones, simplify, zeros
from itertools import combinations
V=range(6);simp=[tuple(i for i in V if i!=j) for j in V]; hing=list(combinations(V,3))
d=R(12,5)*(ones(6)-eye(6)); p=zeros(6); a=zeros(6)
for i in (0,1,3,4,5):
    p[2,i]=p[i,2]=-2*(sqrt(24)/5 if i==3 else -6/(5*sqrt(24)))
    a[2,i]=a[i,2]=-R(2,5)
def gram(S,T):
    i=S[0];r=S[1:]
    return Matrix([[T[i,j]/2+T[i,k]/2-T[j,k]/2 for k in r] for j in r])
def dd_area(S):
    M,M1,M2=[gram(S,T) for T in (d,p,a)]
    r=(M.inv()*M1).trace();t=(M.inv()*M2-M.inv()*M1*M.inv()*M1).trace()
    A=sqrt(M.det())/2
    return A*r/2,A*(r*r/4+t/2)
N=Matrix([[-1]*4]).col_join(eye(4)); ddvol=0; ddelt={h:0 for h in hing}
for S in simp:
    M,M1,M2=[gram(S,T) for T in (d,p,a)]
    X=M.inv(); W=X*M1
    ddvol+=sqrt(M.det())/24*(W.trace()**2/4+(X*M2-W*W).trace()/2)
    C=N*X*N.T; C1=-N*W*X*N.T
    for h in combinations(S,3):
        i,j=[S.index(v) for v in S if v not in h]
        c1=-C1[i,j]/sqrt(C[i,i]*C[j,j])-R(1,8)*(C1[i,i]/C[i,i]+C1[j,j]/C[j,j])
        ddelt[h]+=4*c1/sqrt(15)
delta=2*pi-3*acos(R(1,4))
part=20*sqrt(3)*R(3,5)*delta
vol=6*sqrt(gram(simp[0],d).det())/24
L=part/(2*vol)
contrib=simplify(sum(delta*dd_area(h)[1]+ddelt[h]*dd_area(h)[0] for h in hing)-L*ddvol)
print("S''(0) =",contrib,"~",contrib.evalf(16))
assert float(contrib)>5
# Since delta>pi/2, the exact expression above is strictly positive.
