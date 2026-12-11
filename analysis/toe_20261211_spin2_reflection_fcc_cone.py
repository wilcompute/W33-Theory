#!/usr/bin/env python3
"""D4 local linearized gauge symbols, reflection obstruction and FCC spatial cone.
Supplied linearized gauge law, not intrinsic Regge derivation. D4 centered
symbol has doublers, forward curvature squared has fourth derivatives.
Positive spatial weights, continuous time, no interacting speed universality.
"""
import numpy as np,itertools as it
from fractions import Fraction as F
from math import prod,factorial,sqrt
I=np.eye(4);B=np.array([[1,0,0,0],[-1,1,0,0],[0,-1,1,1],[0,0,-1,1]])
pairs=list(it.combinations(range(4),2));sym=[(i,j) for i in range(4) for j in range(i,4)]
H=[]
for i,j in sym:
 h=np.outer(I[i],I[j]);H.append(h if i==j else (h+h.T)/sqrt(2))
H=np.array(H)
def gravity(q,metric):
 v=metric@q;s=q@v
 def E(h):
  w=h@v;tr=np.sum(metric*h)
  return s*h-np.outer(q,w)-np.outer(w,q)+np.outer(q,q)*tr+metric*(v@w-s*tr)
 G=np.array([np.outer(q,u)+np.outer(u,q) for u in I])
 assert max(np.linalg.norm(E(h)) for h in G)<1e-10
 M=np.array([[np.sum(a*E(h)) for h in H] for a in H]);return M
for k in [[.2,.3,.7,1.2],[.1,.5,.1,.8],[1,2,3,4]]:
 c=np.cos(k);q=np.sin(k)*(sum(c)-c)/3;M=gravity(q,I);s=q@q
 assert np.allclose(np.linalg.eigvalsh(M)/s,[-2,0,0,0,0,1,1,1,1,1])
print('Euclidean FP eigenvalues / q^2: -2, 0 x4, 1 x5')
eta=np.diag([-1,1,1,1]);q=np.array([sqrt(14),1,2,3]);M=gravity(q,eta)
assert np.linalg.matrix_rank(M,tol=1e-9)==4
print('Lorentzian null symbol rank 4, kernel 6, physical quotient 2')
def curl(q,h):
 return np.array([q[i]*q[k]*h[j,l]-q[i]*q[l]*h[j,k]-q[j]*q[k]*h[i,l]+q[j]*q[l]*h[i,k] for i,j in pairs for k,l in pairs])
for theta in [[.2,.3,.7,1.2],[np.pi,0,0,0],[np.pi,np.pi,np.pi,np.pi]]:
 q=np.linalg.solve(B.T,np.exp(1j*np.array(theta))-1)
 for u in I:assert np.linalg.norm(curl(q,np.outer(q,u)+np.outer(u,q)))<1e-10
 assert np.linalg.matrix_rank(np.array([curl(q,h) for h in H]),tol=1e-9)==6
print('forward double curl rank 6 at tested modes including centered-difference doublers')
# D4 two-shell temporal-axis reflection test with unit mass.
# K(t,0,0,0)=x-x^2/60, x=2(1-cos t).
rlo=(60-sqrt(3840))/2;rhi=(60+sqrt(3840))/2
A=2-rlo;D=rhi-2
lpos=(A-sqrt(A*A-4))/2;lneg=-(D-sqrt(D*D-4))/2
coef=60/(rhi-rlo)
def C(n):return coef*(lpos**abs(n)/sqrt(A*A-4)+lneg**abs(n)/sqrt(D*D-4))
N=np.array([[C(i+j+1) for j in range(2)] for i in range(2)])
v=np.array([lpos,-1]);val=v@N@v
assert val<0 and np.linalg.eigvalsh(N)[0]<0
w=np.linspace(-np.pi,np.pi,16384,endpoint=False);x=2*(1-np.cos(w))
assert max(abs(C(n)-np.mean(np.cos(n*w)/(1+x-x*x/60))) for n in range(4))<1e-12
print('D4 link reflection: transfer factors',lpos,lneg,'test norm',val,'matrix eigs',np.linalg.eigvalsh(N))
# D3 FCC spatial shells: positive 256:40:1 per directed bond.
I3=np.eye(3,dtype=int);R=[s*I3[i]+t*I3[j] for i,j in it.combinations(range(3),2) for s,t in it.product([-1,1],repeat=2)]
A3=[2*s*v for v in I3 for s in [-1,1]];D3=[np.array(v)*2 for v in it.product([-1,1],repeat=3)]
shell=R+A3+D3;weights=[256]*12+[40]*6+[1]*8
assert all(sum(v)%2==0 for v in shell)
def df(n):return prod(range(n,0,-2))
def raw(p):return sum(w*prod(int(x)**(2*n) for x,n in zip(v,p)) for w,v in zip(weights,shell))
for k in range(1,4):
 for p in it.product(range(k+1),repeat=3):
  if sum(p)==k:assert F(raw(p),raw((k,0,0)))==F(prod(df(2*n-1) for n in p),df(2*k-1))
coeff=[F((-1)**(k+1)*raw((k,0,0)),factorial(2*k)) for k in range(1,4)];assert [x/coeff[0] for x in coeff]==[1,F(-3,25),F(2,225)]
print('FCC spatial stencil coefficients',coeff,[x/coeff[0] for x in coeff])
r=np.array(shell);w=np.array(weights)/float(coeff[0])
assert np.allclose(np.einsum('i,ij,ik->jk',w,r,r),2*np.eye(3))
k=np.array(list(it.product(np.linspace(-np.pi,np.pi,49,endpoint=False),repeat=3)));p=k@r.T
K=(1-np.cos(p))@w;dK=(np.sin(p)*w)@r;good=K>1e-12
speeds=np.linalg.norm(dK[good],axis=1)/(2*np.sqrt(K[good]));assert max(speeds)<=1+1e-12
print('max sampled group speed',max(speeds),'analytic bound 1')
# Cauchy-Schwarz gives |n.grad K|^2 <= (sum w (n.r)^2)*(sum w sin^2)
# <= 2*2K, hence |grad sqrt K| <= 1.
# D(k) on one oriented representative of each bond pair; H=[[0,D*],[D,0]].
for k in [[.1,.2,.3],[.2,.3,1.2],[0,0,0]]:
 ids=[j for j,v in enumerate(r) if tuple(v)>tuple(-v)];d=np.sqrt(w[ids])*(np.exp(1j*r[ids]@k)-1);H0=np.zeros((14,14),complex);H0[1:,0]=d;H0[0,1:]=d.conj();K0=(1-np.cos(r@k))@w
 assert np.allclose(np.linalg.eigvalsh(H0),[-np.sqrt(K0)]+[0]*12+[np.sqrt(K0)])
print('local incidence quantum walk: 2 dispersive bands, 12 flat bands; scalar wave shares dispersion')
