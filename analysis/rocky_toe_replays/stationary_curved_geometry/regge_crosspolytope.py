"""Closed Euclidean 4D Regge stationary cross-polytope; exact full Hessian rank."""
from itertools import product, combinations
from fractions import Fraction as Q
from math import acos, pi, sqrt
import numpy as np
from sympy import Matrix, Rational as R, eye, ones, zeros

cells=[tuple(2*i+s for i,s in enumerate(sig)) for sig in product(range(2),repeat=5)]
edges=sorted({uv for c in cells for uv in combinations(c,2)})
hinges=sorted({uv for c in cells for uv in combinations(c,3)})
idx={e:i for i,e in enumerate(edges)}
n=len(edges);assert (n,len(hinges),len(cells))==(40,80,32)
le=list(combinations(range(5),2))
N=Matrix([[-1]*4]).col_join(eye(4))
M=(eye(4)+ones(4))/2; X=M.inv(); Ng=N*X*N.T
grad=[]
for i,j in le:
    U=zeros(5);U[i,j]=U[j,i]=1
    grad.append(Matrix(4,4,lambda a,b:(U[0,a+1]+U[0,b+1]-U[a+1,b+1])/2))
L=[X*g for g in grad];T=[u.trace() for u in L];Nc=[-N*b*X*N.T for b in L]
av=R(15,16) # Lambda * V0 * sqrt(3)/delta
A=zeros(n);B=zeros(n)
for h in hinges:
    E=[idx[e] for e in combinations(h,2)]
    for e,f in product(E,repeat=2):A[e,f]+= -R(1,3) if e==f else R(1,6)
for c in cells:
    E=[idx[e] for e in combinations(c,2)]
    for i,j in product(range(10),repeat=2):
        A[E[i],E[j]]-=av*(T[i]*T[j]/4-(L[i]*L[j]).trace()/2)
    for tri in combinations(range(5),3):
        h=tuple(c[k] for k in tri)
        i,j=[x for x in range(5) if x not in tri]
        assert -Ng[i,j]/sqrt(float(Ng[i,i]*Ng[j,j]))==.25
        # derivative of cos(theta) as off-diagonal normal Gram entry; sqrt is rational at this point.
        normal_denom=Ng[i,i]
        for f,P in enumerate(Nc):
            D=-P[i,j]/normal_denom-R(1,8)*(P[i,i]/Ng[i,i]+P[j,j]/Ng[j,j])
            for e in combinations(h,2):B[idx[e],E[f]]+=D
assert A==A.T and B==B.T
def rank_mod(mat,p):
    C=[[int(z.p)*pow(int(z.q),-1,p)%p for z in row] for row in mat.tolist()]
    k=0
    for j in range(n):
        u=next((i for i in range(k,n) if C[i][j]),None)
        if u is None:continue
        C[u],C[k]=C[k],C[u];b=pow(C[k][j],-1,p);C[k]=[v*b%p for v in C[k]]
        for i in range(k+1,n):
            if C[i][j]:h=C[i][j];C[i]=[(a-h*b)%p for a,b in zip(C[i],C[k])]
        k+=1
    return k
rank=rank_mod(A+B,101)
assert rank==40
# H=(delta sqrt(15) A+B)/sqrt(45).  delta is nonzero transcendental because
# exp(i delta)=(1/4-i sqrt(15)/4)^4 is algebraic. det(x A+B) not identically zero by rank above.
delta=2*pi-4*acos(.25);lam=30*sqrt(3/5)*delta
An=np.array(A).astype(float);Bn=np.array(B).astype(float);H=(An*delta*sqrt(15)+Bn)/sqrt(45)
eigs=np.linalg.eigvalsh(H)
print('cells hinges edges',len(cells),len(hinges),n,'deficit',delta,'stationary Lambda',lam)
print('rank certificate of A+B over F101',rank,'Hessian min |eigenvalue|',min(abs(eigs)))
d={}
for e in eigs:d[round(e,12)]=d.get(round(e,12),0)+1
print('spectrum (value:multiplicity)',d)
assert A*B==B*A
joint=[]
for a,m,basis in A.eigenvects():
    V=Matrix.hstack(*basis)
    # select independent rows to read B restricted to the exact A eigenspace.
    selected=list(V.T.rref()[1])
    Mj=V[selected,:].inv()*(B*V)[selected,:]
    assert B*V==V*Mj
    for b,k in Mj.eigenvals().items():joint.append((a,b,k))
assert sum(k for a,b,k in joint)==40 and all(a!=0 or b!=0 for a,b,k in joint)
assert sorted(round((float(a)*delta*sqrt(15)+float(b))/sqrt(45),11) for a,b,k in joint for _ in range(k)) == sorted(round(v,11) for v in eigs)
print("exact joint coefficients (A eigenvalue, B eigenvalue, multiplicity):",joint)
def grad_action(s):
    G=np.zeros(n);eps=dict.fromkeys(hinges,2*pi)
    for c in cells:
        Es=[idx[u] for u in combinations(c,2)]
        Mx=sum(float(s[e])*np.array(g).astype(float) for e,g in zip(Es,grad))
        W=np.linalg.inv(Mx);Qm=np.array(N).astype(float);P=Qm@W@Qm.T
        vv=sqrt(np.linalg.det(Mx))/24
        for j,e in enumerate(Es):G[e]-=lam*vv*np.trace(W@np.array(grad[j]).astype(float))/2
        for tri in combinations(range(5),3):
            i,j=[k for k in range(5) if k not in tri]
            eps[tuple(c[k] for k in tri)]-=acos(-P[i,j]/sqrt(P[i,i]*P[j,j]))
    for h in hinges:
        Es=list(map(idx.__getitem__,combinations(h,2)));a,b,c=s[Es]
        F=2*(a*b+a*c+b*c)-a*a-b*b-c*c
        for e,val in zip(Es,(a,b,c)):
            G[e]+=eps[h]*(a+b+c-2*val)/(4*sqrt(F))
    return G
one=np.ones(n);r=np.random.default_rng(415).normal(size=n)
d0=np.max(abs(grad_action(one)));assert d0<1e-13
for step in (1e-4,1e-5,1e-6):
    fd=(grad_action(one+step*r)-grad_action(one-step*r))/(2*step)
    err=max(abs(fd-H@r)); print('gradient check',d0,'FD step',step,'Hessian err',err);assert err<1e-6
