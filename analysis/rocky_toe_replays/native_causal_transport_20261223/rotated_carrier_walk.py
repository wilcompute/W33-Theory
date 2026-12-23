"""Supplied six-direction coin connecting actual winding carrier directions."""
import numpy as np,json,math
# shortest period vector w=(-2,1), rotate by R60.
w=(-2,1);dirs=[]
for _ in range(6):dirs.append(w);w=(w[0]-w[1],w[0])
assert w==dirs[0]
C=np.ones((6,6))/3-np.eye(6);Rev=np.roll(np.eye(6),3,axis=0)
checks=0;err=0;unit=0;flat=[]
for i in range(31):
 for j in range(31):
  # use reciprocal coordinates of two period basis vectors w0,w1
  u,v=np.array([i,j])*2*np.pi/31
  mat=np.array([dirs[0],dirs[1]],float)
  k=np.linalg.solve(mat,np.array([u,v]))
  phases=np.exp(1j*np.array(dirs)@k);S=np.diag(phases)@Rev;U=S@C
  unit=max(unit,float(np.max(np.abs(U.conj().T@U-np.eye(6)))))
  z=np.linalg.eigvals(U);c=np.mean(phases).real;om=math.acos(max(-1,min(1,c)))
  # flat spectrum two +1, two -1 and conjugate nontrivial pair
  tgt=np.array([1,1,-1,-1,np.exp(1j*om),np.exp(-1j*om)])
  # robust assignment by brute force permutation
  from itertools import permutations
  e=min(max(abs(z[a]-tgt[b]) for a,b in enumerate(p)) for p in permutations(range(6)))
  err=max(err,float(e));checks+=1
assert err<1e-7 and unit<1e-12
print(json.dumps({'direction_vectors':dirs,'momentum_checks':checks,'max_spectral_residual':err,'unitarity_residual':unit,'IR_speed_per_dependency_layer':math.sqrt(7/2)/15,'flat_branches':4,'acoustic_quasiphase_branches':2,'scope':'supplied Grover reflection and reversal orientation control; does not derive physical photon.'},indent=2))
