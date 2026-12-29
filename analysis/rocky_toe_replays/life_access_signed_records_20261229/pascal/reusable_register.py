"""Symmetry-conserving autonomous pair exchange in 1+2 mode representations."""
import numpy as np
from scipy.linalg import expm
from itertools import product
I=np.eye(3); f=I[:,0]; es=[I[:,1],I[:,2]]
k=np.kron
F=k(f,f); B=sum(k(e,e) for e in es)/np.sqrt(2)
outer=lambda x,y:np.outer(x,y.conj())
P=outer(F,B)+outer(B,F)
T=sum(outer(k(e,f),k(f,e))+outer(k(f,e),k(e,f)) for e in es)
h=P+T
assert np.linalg.matrix_rank(h,tol=1e-10)==6
assert np.linalg.norm(h@h@h-h)<1e-14
HBC=k(I,h)
HAC=k(h,I).reshape([3]*6).transpose(0,2,1,3,5,4).reshape(27,27)
H=HAC+HBC
v0=k(k(f,f),f);v1=sum(k(k(e,f),e)+k(k(f,e),e) for e in es)/2
v2=k(B,f)
V=np.column_stack([v0,v1,v2])
assert np.allclose(V.T@V,np.eye(3))
M=V.T@H@V
assert np.allclose(M,[[0,2**.5,0],[2**.5,0,2**.5],[0,2**.5,0]])
assert np.linalg.norm(H@V-V@M)<1e-14
g=np.pi/2
out=expm(-1j*g*H)@v0
assert np.linalg.norm(out+v2)<1e-14
# Real rotations/reflections on E preserve both transfer and pair creation.
for theta,s in product(np.linspace(0,2*np.pi,33),[-1,1]):
    c,d=np.cos(theta),np.sin(theta)
    R=np.eye(3);R[1:,1:]=np.array([[c,-d],[d,c]])@np.diag([1,s])
    assert np.linalg.norm(h@k(R,R)-k(R,R)@h)<1e-14
    Q=k(k(R,R),R)
    assert np.linalg.norm(H@Q-Q@H)<1e-14
# Spectrum of pair transfer as ratio of independent reduced elements.
for a,b in [(1.,1.),(np.sqrt(2),1.),(2.,.4)]:
    H3=np.sqrt(2)*np.array([[0,a,0],[a,0,b],[0,b,0]])
    peak_t=np.pi/np.sqrt(2*(a*a+b*b))
    p=abs(expm(-1j*peak_t*H3)[2,0])**2
    assert abs(p-4*a*a*b*b/(a*a+b*b)**2)<1e-14
    print("reduced elements",a,b,"max transfer",p)
print("Single law, closed block:",M.tolist())
print("complete transfer, register reset residual",np.linalg.norm(out+v2))
