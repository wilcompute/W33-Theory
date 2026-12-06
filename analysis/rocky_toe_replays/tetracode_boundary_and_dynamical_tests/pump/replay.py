import numpy as np
from math import pi
X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]); I=np.eye(4); I2=np.eye(2)
ax,ay,az=[np.kron(Z,s) for s in (X,Y,Z)]
b=np.kron(X,I2); Gam=np.kron(Y,I2); th=.12
def rot(H,t): return np.cos(t)*I+1j*np.sin(t)*H
N=16; Nx=8
P=(I-1j*az@b)/2
def mat(a,p):return np.cos(p)[...,None,None]*b-np.sin(p)[...,None,None]*a
def fac(m,p): return rot(mat(m,p),th/2)
def onsite(sign):
 z=np.arange(N)
 m=np.where(z<N//2,-.5,.5)
 d=np.minimum(z+.5,N-z-.5); f=abs(z-N/2+.5)
 M=.24*(-np.exp(-d*d/6)+sign*np.exp(-f*f/6))
 R=np.array([rot(Gam,-th*mm/2)@rot(b,-th*(mi+3)/2) for mi,mm in zip(m,M)])
 RR=np.array([rot(b,-th*(mi+3)/2)@rot(Gam,-th*mm/2) for mi,mm in zip(m,M)])
 return R,RR
def cycle(sign,steps,Ny,sgn):
 R,RR=onsite(sign)
 qx=2*pi/Nx*(np.arange(Nx)-Nx//2)
 qy=2*pi/Ny*(np.arange(Ny)+.125-Ny//2)
 def A(h,x):return fac(h,x)
 B=A(ay,qy)[None,:,None]
 Bp=1j*np.sin(th/2)*mat(ay,qy+pi/2)[None,:,None]
 jy=1j*B.conj().swapaxes(-1,-2)@Bp
 def zrot(F):
  F=np.roll(P@F,-1,axis=2)+(I-P)@F
  F=rot(b,th)@F
  return np.roll(P@F,1,axis=2)+(I-P)@F
 def fast(F,AA,charge=False):
  F=AA@(RR@F)
  c=np.empty(0)
  if charge:c=np.real(np.einsum('...ao,...ao->...',F.conj(),jy@F))
  F=zrot(B@F)
  if charge:c+=np.real(np.einsum('...ao,...ao->...',F.conj(),jy@F))
  return R@(AA@(B@F)),c
 Q=np.broadcast_to(np.eye(4*N).reshape(N,4,4*N),(Nx,Ny,N,4,4*N)).copy()
 H=fast(Q,A(ax,qx)[:,None,None])[0].reshape(Nx,Ny,4*N,4*N)
 K=(H.conj().swapaxes(-1,-2)-H)/(2j*th)
 es,vs=np.linalg.eigh(K)
 gap=np.min(abs(es)); assert gap>.12
 F=vs[...,:2*N].reshape(Nx,Ny,N,4,2*N)
 F0=F.copy()
 j0=fast(F,A(ax,qx)[:,None,None],True)[1].sum(axis=(0,1))/Ny
 Q=np.zeros(N)
 for i in range(steps):
  t=(i+.5)/steps
  ramp=t-np.sin(2*pi*t)/(2*pi)
  F,c=fast(F,A(ax,qx+sgn*2*pi/Nx*ramp)[:,None,None],True)
  Q+=c.sum(axis=(0,1))/Ny-j0
 if steps==0:
  def overlap(A,B):
   O=A.conj().swapaxes(-1,-2)@B
   return np.linalg.slogdet(O)[0],np.linalg.svd(O,compute_uv=False).min()
  f=F.reshape(Nx,Ny,4*N,2*N)
  u,ox=overlap(f,np.roll(f,-1,axis=0))
  v,oy=overlap(f,np.roll(f,-1,axis=1))
  ph=np.angle(u*np.roll(v,-1,axis=0)*np.roll(u.conj(),-1,axis=1)*v.conj())
  val=ph.sum()/(2*pi)
  print('Chern',sign,val,max(abs(ph).ravel()),min(ox,oy),flush=True)
  assert abs(val-(sign+1)/2)<1e-10
  return
 target=np.roll(F0,-sgn,axis=0).reshape(Nx,Ny,4*N,2*N)
 U=target.conj().swapaxes(-1,-2)@F.reshape(Nx,Ny,4*N,2*N)
 loss=np.max(np.maximum(0,1-np.sum(abs(U)**2,axis=(-1,-2))/(2*N)))
 print(sign,steps,Ny,sgn,gap,Q.sum(),Q[4:12].sum(),loss,flush=True)
 return Q

if __name__=='__main__':
 Nx=20
 for s in (-1,1): cycle(s,0,20,1)
 Nx=8
 for T,Ny in [(192,12),(512,20),(1024,28)]:
  for s in (-1,1):
   A=cycle(s,T,Ny,1); B=cycle(s,T,Ny,-1)
   R=(A-B)/2
   print('odd',s,T,Ny,R.sum(),R[4:12].sum(),flush=True)

