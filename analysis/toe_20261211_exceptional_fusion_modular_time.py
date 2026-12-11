#!/usr/bin/env python3
"""Exceptional fusion-category controls and operational modular-clock tests.
Known level-one categories, not a derivation of anyon data from Albert cubic.
Reference: https://arxiv.org/abs/1901.09043 (G2/F4 Fibonacci E8 embedding).
Numerical coherence checks with 1e-12 tolerance; fusion rules exact.
"""
import numpy as np,itertools as it
from scipy.linalg import expm
phi=(1+np.sqrt(5))/2
F0=np.array([[1/phi,1/np.sqrt(phi)],[1/np.sqrt(phi),-1/phi]])
def fus(a,b):return [b] if a==0 else [a] if b==0 else [0,1]
def lab(t):return t if isinstance(t,int) else t[0]
def states(shape,leaves):
    if isinstance(shape,int):return [leaves[shape]]
    return [(c,a,b) for a in states(shape[0],leaves) for b in states(shape[1],leaves)
            for c in fus(lab(a),lab(b))]
def local(a,b,c,d,e,f):return F0[f,e] if a==b==c==d==1 else 1.
def rotate(t,path):
    if path:
        for v,z in rotate(t[path[0]],path[1:]):
            p=list(t);p[path[0]]=v;yield tuple(p),z
    else:
        d,(e,a,b),c=t
        for f in fus(lab(b),lab(c)):
            if d in fus(lab(a),f):yield (d,a,(f,b,c)),local(lab(a),lab(b),lab(c),d,e,f)
def mat(s,t,path,leaves,out):
    a=[x for x in states(s,leaves) if lab(x)==out]
    b=[x for x in states(t,leaves) if lab(x)==out]
    m=np.zeros((len(b),len(a)))
    for j,x in enumerate(a):
        for y,z in rotate(x,path):m[b.index(y),j]=z
    return m
def channels(a,b,c,d,side):
    return [e for e in (fus(a,b) if side==0 else fus(b,c))
            if d in (fus(e,c) if side==0 else fus(a,e))]
def FM(a,b,c,d):
    return np.array([[local(a,b,c,d,e,f) for e in channels(a,b,c,d,0)]
                     for f in channels(a,b,c,d,1)])
def R(a,b,c,s):
    return np.exp(s*1j*np.pi*(-4 if c==0 else 3)/5) if a==b==1 else 1
def fusion():
    A=(((0,1),2),3);B=((0,1),(2,3));C=(0,(1,(2,3)))
    D=((0,(1,2)),3);E=(0,((1,2),3))
    err=0;count=0
    for l in it.product([0,1],repeat=4):
        for o in [0,1]:
            m=mat(B,C,(),l,o)@mat(A,B,(),l,o)
            n=mat(E,C,(2,),l,o)@mat(D,E,(),l,o)@mat(A,D,(1,),l,o)
            if m.size:err=max(err,np.max(abs(m-n)));count+=1
    assert count==27 and err<1e-12
    print('Fibonacci pentagon',count,err)
    err=0;count=0
    for a,b,c,d in it.product([0,1],repeat=4):
        e=channels(a,b,c,d,0)
        if not e:continue
        for s in [-1,1]:
            direct=np.diag([R(x,c,d,s) for x in e])
            f=channels(a,b,c,d,1);g=channels(a,c,b,d,0)
            path=FM(c,a,b,d)@np.diag([R(a,c,x,s) for x in g])@FM(a,c,b,d).T
            path=path@np.diag([R(b,c,x,s) for x in f])@FM(a,b,c,d)
            err=max(err,np.max(abs(direct-path)));count+=1
    assert count==24 and err<1e-12
    print('Fibonacci block-braid hexagon, both signs',count,err)
    # A=1+(tau,tau) in Fib x reverse(Fib): multiplication to 1 and (tau,tau)
    # with unit channels normalized; associativity on total (tau,tau) reduces
    # to the F tensor F invariant vector (1,0,0,1), on total 1 to scalar 1.
    Fdouble=np.kron(F0,F0);m=np.array([1.,0,0,1])
    assert np.allclose(Fdouble@m,m)
    for c in [0,1]:assert abs(R(1,1,c,1)*R(1,1,c,-1)-1)<1e-12
    print('diagonal algebra multiplication vector',Fdouble@m,'dimension',1+phi**2)
    # E6 level-one pointed Z3 category: F=1, bicharacter R, nondegenerate S.
    R3=lambda a,b:np.exp(4j*np.pi*a*b/3)
    for a,b,c in it.product(range(3),repeat=3):
        assert abs(R3(a,(b+c)%3)-R3(a,b)*R3(a,c))<1e-12
        assert abs(R3((a+b)%3,c)-R3(a,c)*R3(b,c))<1e-12
    S=np.array([[R3(a,b)**2 for b in range(3)] for a in range(3)])/np.sqrt(3)
    assert np.allclose(S@S.conj().T,np.eye(3))
    print('E6 modular singular values',np.linalg.svd(S)[1])
X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);I=np.eye(2)
def rho(K):
    a=expm(-K);return a/np.trace(a)
def qfi(s,K):
    p,U=np.linalg.eigh(s);h=U.conj().T@K@U
    return sum(2*(p[i]-p[j])**2/(p[i]+p[j])*abs(h[i,j])**2
               for i in range(len(p)) for j in range(len(p)) if p[i]+p[j]>1e-12)
def clock():
    # rho's own modular orbit is stationary, while external probes can tick.
    # Same local marginals for arbitrary g; modular propagation and QFI differ.
    for g in [.1,.7,2]:
        K=g*np.kron(Z,Z);r=rho(K)
        assert np.allclose(r.reshape(2,2,2,2).trace(axis1=1,axis2=3),I/2)
        assert np.allclose(r.reshape(2,2,2,2).trace(axis1=0,axis2=2),I/2)
        assert qfi(r,K)<1e-12
        p=np.array([1,1,0,0])/np.sqrt(2);s=np.outer(p,p)
        assert abs(qfi(s,K)-4*g*g)<1e-12
        t=.19;U=expm(1j*t*K);A=U@np.kron(X,I)@U.conj().T
        C=A@np.kron(I,X)-np.kron(I,X)@A
        assert abs(np.linalg.norm(C,2)-2*abs(np.sin(2*g*t)))<1e-12
        print('clock g,QFI,commutator',g,qfi(s,K),np.linalg.norm(C,2))
    # Commuting ZZ chain: terms not touching site 2 cancel identically,
    # support stays within its closed one-neighborhood for all modular times.
    n=5
    def op(d):
        a=np.ones((1,1))
        for i in range(n):a=np.kron(a,d.get(i,I))
        return a
    K=sum(op({i:Z,i+1:Z}) for i in range(n-1))
    A0=op({2:X});U=expm(.43j*K);A=U@A0@U.conj().T
    for j in [0,4]:assert np.linalg.norm(A@op({j:X})-op({j:X})@A)<1e-12
    assert np.linalg.norm(A@op({1:X})-op({1:X})@A)>1
    print('commuting chain: no propagation beyond immediate neighbors')
if __name__=='__main__':
    fusion();clock();print('PASS fusion and modular time controls')
