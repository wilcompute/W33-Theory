import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
rows=[]
for L in [32,64,128]:
 q=2*np.sin(np.pi*np.arange(L)/L);r=q[:,None,None]**2+q[None,:,None]**2+q[None,None,:]**2
 inv=np.zeros_like(r);np.divide(1,r,out=inv,where=r>0);G=np.fft.ifftn(inv).real
 rhs=6*G-sum(np.roll(G,s,axis=j) for j in range(3) for s in [-1,1]);target=np.full(G.shape,-1/L**3);target[0,0,0]+=1
 assert np.max(abs(rhs-target))<1e-12
 vals=[]
 for d in [2,3,4,6,8,12,16]:
  if d+1>=L/2:continue
  a=G[d,0,0]-G[d+1,0,0];b=1/(4*np.pi*d*(d+1))
  vals.append(dict(d=d,attraction_force_proxy=float(a),continuum=float(b),ratio=float(a/b),green=float(G[d,0,0])))
 # A signed point pair has C h = rho and scalar energy -rho G rho /4.
 # Remove self energies of two positive unit sources with uniform compensating background.
 # Cross E = -G(d)/2, attraction energy difference d->d+1 = (G(d)-G(d+1))/2.
 # Solve actual full tensor symbols on small subset, with h in transverse scalar sector.
 rows.append(dict(L=L,laplace_residual=float(np.max(abs(rhs-target))),green_zero=float(G[0,0,0]),mean=float(G.mean()),distances=vals))
rng=np.random.default_rng(12);res=0.;ener=0.
for k in rng.uniform(-np.pi,np.pi,(100,3)):
 q=2*np.sin(k/2);r=q@q;P=np.eye(3)-np.outer(q,q)/r;rho=rng.normal();h=rho/(2*r)*P
 v=h@q;K=r*h-np.outer(q,v)-np.outer(v,q)+np.outer(q,q)*np.trace(h)+np.eye(3)*(q@v-r*np.trace(h))
 res=max(res,abs(r*np.trace(h)-q@h@q-rho))
 ener=max(ener,abs(.5*np.sum(h*K)+rho**2/(4*r)))
print('RESULT '+json.dumps(dict(rows=rows,source_residual=float(res),scalar_energy_residual=float(ener),scope='Periodic neutralized source Poisson kernel and constrained quadratic Fierz-Pauli scalar energy. Supplied source, no equivalence principle or G_N derivation. Zero Fourier source must vanish; not homogeneous cosmology.' )),flush=True)
