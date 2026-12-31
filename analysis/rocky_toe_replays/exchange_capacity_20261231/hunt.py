from itertools import product,combinations
import numpy as np
def match(v):
    if not v:yield [];return
    for j in v[1:]:
        for m in match([i for i in v if i not in (v[0],j)]):yield [(v[0],j)]+m
def perms():
    a=[]
    for m in match(list(range(6))):
        p=np.eye(6)
        for i,j in m:p[[i,j]]=p[[j,i]]
        a.append(p)
    return np.array(a)
def hunt():
    P=perms()
    pts={}
    for x in product([0,1,-1,1j,-1j],repeat=6):
        if not any(x) or sum(x) or np.dot(x,x):continue
        z=np.flatnonzero(abs(np.array(x)@P@np.array(x))>1e-7)
        pts[tuple(z)]=x
    print(len(pts),min(map(len,pts)))
    print(next(((pts[a],pts[b]) for a,b in combinations(pts,2) if not set(a)&set(b)),None))
if __name__=='__main__':hunt()
def search(seed):
    from scipy.optimize import least_squares
    from scipy.linalg import helmert
    R=helmert(6)
    M=R@perms()@R.T
    I=np.eye(5)
    A=np.array([np.eye(25)]+[op for x in M for op in (np.kron(x,I),np.kron(I,x),np.kron(x,x))])
    def f(z):
        x,y=z.reshape(2,25)
        return np.r_[x@A@x-y@A@y,2*x@A@y,x@x+y@y-2]
    def jac(z):
        x,y=z.reshape(2,25)
        return 2*np.vstack([np.c_[A@x,-A@y],np.c_[A@y,A@x],z])
    z=least_squares(f,np.random.default_rng(seed).normal(size=50)/5,jac=jac,max_nfev=500,gtol=1e-13)
    return z.cost,np.round([R.T@v.reshape(5,5)@R for v in z.x.reshape(2,25)],13)
if __name__=='__main__':
    for i in range(6):
        c,R=search(i)
        print(i,c)
        if c<1e-16:print(R);break
