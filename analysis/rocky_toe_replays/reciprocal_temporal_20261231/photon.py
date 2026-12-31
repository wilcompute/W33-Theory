#!/usr/bin/env python3
"""Exact-coboundary theta Fourier current expansion and its high-width controls."""
import numpy as np, itertools as it, math,json
from fractions import Fraction

def cube():
    V=list(it.product(range(2),repeat=3));edges=[]
    for x in V:
        for a in range(3):
            if x[a]==0:
                y=list(x);y[a]=1;edges.append((x,tuple(y)))
    C=[]
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3
        for side in range(2):
            x=[0]*3;x[a]=side;p=[tuple(x)]
            x[u]=1;p.append(tuple(x));x[v]=1;p.append(tuple(x));x[u]=0;p.append(tuple(x));p.append(p[0])
            row=np.zeros(len(edges),dtype=int)
            for x,y in zip(p,p[1:]):
                if (x,y) in edges:row[edges.index((x,y))]+=1
                else:row[edges.index((y,x))]-=1
            C.append(row*(2*side-1))
    C=np.array(C);assert np.all(C.sum(0)==0);return C
C=cube();G=C[:5]@C[:5].T;J=np.linalg.solve(G,C[:5])
# min eig G >.5 implies r<=32 enclosed by |n|<=8 
assert np.linalg.eigvalsh(G)[0]>.5
n=np.indices((17,)*5,dtype=np.int16).reshape(5,-1).T-8
curr=n@C[:5];r=np.sum(curr**2,axis=1);keep=r<=32
n,curr,r=n[keep],curr[keep],r[keep]
assert set(r%2)=={0}
assert sum(r==4)==12
assert set(map(tuple,curr[r==4]))==set(map(tuple,np.vstack([C,-C])))
count={int(i):int(np.sum(r==i)) for i in sorted(set(r))}
lam,V=np.linalg.eigh(C.T@C);f=V[:,np.argmin(abs(lam-4))];g=C@f
rng=np.random.default_rng(97);b=rng.uniform(-np.pi,np.pi,size=(100,5));A=b@J
cb=np.cos(A@C.T)
lead=-2*(cb*g[None,:])@C
tests=[]
for z in [.2,.1,.05,.025,.0125]:
    phase=b@n.T;weights=z**r
    cos=np.cos(phase);sin=np.sin(phase)
    q=cos@weights;assert q.min()>0
    dq=-(sin*weights)@curr
    cf=curr@f
    Hf=-(cos*(weights*cf))@curr
    hf=Hf/q[:,None]-dq*(dq@f/q**2)[:,None]
    ratio=float(np.max(np.linalg.norm(hf-z**4*lead,axis=1))/z**6)
    # Check analytic Hessian against q derived from exact lift posterior once z broad enough.
    # Direct real-lattice sum: sigma=sqrt(-2 log z), radius 3 and 4 on four points.
    sigma=math.sqrt(-2*math.log(z));errs=[]
    for R in [3,4,6]:
        shifts=np.array(list(it.product(range(-R,R+1),repeat=5)))@J*2*np.pi
        xx=A[:2,None,:]+shifts[None,:,:]
        h=-np.sum(xx**2,axis=2)/(2*sigma*sigma);h-=h.max(1,keepdims=True)
        pp=np.exp(h);pp/=pp.sum(1,keepdims=True)
        m=np.einsum('ab,abi->ai',pp,xx);v=xx-m[:,None,:]
        covf=np.einsum('ab,abi,ab->ai',pp,v,v@f)
        h_post=(covf/sigma**2-f)/sigma**2
        errs.append(float(abs(h_post-hf[:2]).max()))
    tests.append(dict(z=z,sigma=sigma,leading_tail_over_z6=ratio,posterior_vs_fourier=errs))
# Product gauge-averaged wrapped links provide independent check of leading plaquette corrector.
# For oriented plaquettes p,q, exact E cos values from current dot products.
def plane_loop_grid(L,a,ii):
    # momentum x, polarization y. Fourier g has only xy plaquettes and |g|²=lambda.
    k=2*np.pi/L;d=4*np.sin(k/2)**2
    c=np.exp(-2*a);off=np.exp(-4*a)*np.cosh(a);diag=(1+np.exp(-8*a))/2
    opt=c*c*d/(off*d+4*(diag-off))
    return dict(L=L,a=a,gain=float(opt),gain_over_lambda=float(opt/d))
control=[plane_loop_grid(L,a,0) for a in [.1,.3,1,2] for L in [8,16,32,64,256,1024]]
# KP explicit conservative activities count bound from connected support walks and integer labels.
z0=1/(146*math.exp(3))
assert abs(73*math.exp(3)*z0-.5)<1e-15
# exact shortest plaquette Gram from independent Haar; check on small periodic cube.
def hollow(L):
    verts=list(it.product(range(L),repeat=3));N=len(verts);idx={x:i for i,x in enumerate(verts)}
    def step(x,a):
        y=list(x);y[a]=(y[a]+1)%L;return tuple(y)
    C=np.zeros((3*N,3*N),dtype=int);p=0
    for x in verts:
        for i,j in [(0,1),(0,2),(1,2)]:
            C[p,idx[x]*3+i]=1;C[p,idx[step(x,i)]*3+j]=1
            C[p,idx[step(x,j)]*3+i]=-1;C[p,idx[x]*3+j]=-1;p+=1
    f=np.zeros(3*N,dtype=complex)
    for x in verts:f[3*idx[x]+1]=np.exp(2j*np.pi*x[0]/L)/np.sqrt(N)
    g=C@f;lam=float(np.vdot(g,g).real)
    # cos distinct character orthogonality. Sum grad norm² expectation.
    gram=float(np.sum((C*C).sum(axis=1)*abs(g)**2)/2)
    assert abs(gram-2*lam)<1e-12
    assert np.max(abs((C.T@g)-lam*f))<1e-12
    m=max(np.count_nonzero(np.any(C[C[:,e]!=0]!=0,axis=0)) for e in range(C.shape[1]))
    return dict(L=L,lambda_=lam,haar_gram=gram,local_support=int(m))
if __name__=='__main__':
    out=dict(cube_current_count=count,tests=tests,kp_z0=z0,kp_sigma0=math.sqrt(-2*math.log(z0)),
             haar_controls=[hollow(L) for L in [4,6,8]],product_controls=control)
    print(json.dumps(out,indent=2))
