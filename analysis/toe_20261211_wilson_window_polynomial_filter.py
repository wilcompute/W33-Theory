"""Bonus: finite-range polynomial approximations to a selected Wilson
quasienergy window, exactly annihilating flat bands. Nonunitary filters,
not an exact local spectral projector or physical measurement circuit."""
import numpy as np
from math import comb
from toe_20261211_fcc_qubitized_wilson_walk import model,alpha,lam
# d <= 149/120, projected p norm <=sqrt(6)/2*dmax.
Emax=np.sqrt(6*(149/120)**2/4+(lam*8/(2*np.sqrt(6)))**2)
q=(Emax/alpha)**2;assert q<.25
print('rigorous E bound',Emax,'cos² bound',q,'window halfwidth',np.arcsin(np.sqrt(q)))
for k in [np.zeros(3),np.array([.2,.3,.5]),np.array([1.,2.,3.])]:
 H,W,S=model(k,True);n=len(W);I=np.eye(n,dtype=complex)
 C=(W+W.conj().T)/2;D=(W-W.conj().T)/(2j)
 assert np.allclose(C@D,D@C) and np.allclose(C@C+D@D,I)
 # Choose positive sine window around +pi/2, with flat bands at 0/pi.
 e,V=np.linalg.eigh(D);P=V[:,e>.5]@V[:,e>.5].conj().T
 assert np.linalg.matrix_rank(P,tol=1e-7)==4
 for m in [1,2,4,8]:
  C2=C@C;power=I.copy();T=I.copy()
  for j in range(1,m+1):
   power=power@C2;T+=comb(2*j,j)/4**j*power
  A=I-power;F=(A+D@T)/2
  err=np.linalg.norm(F-P,2)
  bound=(q**m+q**(m+1)/(1-q))/2
  assert err<=bound+1e-10
  # Flat eigenvectors: C²=I, D=0; F vanishes exactly.
  print('k',k,'degree',2*m+1,'window filter error',err,'uniform bound',bound)
print('PASS local polynomial filter with exponential error/range tradeoff; exact selection not established')
