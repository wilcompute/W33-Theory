"""Isospectral gapped Peierls cells: independent electric/magnetic response.
Standalone numerical verification of exact dimer and pi-ring formulas.
"""
import json
import numpy as np
from scipy.linalg import block_diag
from numpy.linalg import eigh
rng=np.random.default_rng(13147)
def cell(kind, E,t,phases=None):
 if kind=='dimer':
  X=np.array([[0.,0.],[1.,0.]])
  edges=[(0,1)];m=np.sqrt(E*E-t*t);signs=[1]
 else:
  X=np.array([[0.,0.],[1.,0.],[1.,1.],[0.,1.]])
  edges=[(0,1),(1,2),(2,3),(3,0)];m=np.sqrt(E*E-2*t*t);signs=[1,1,1,-1]
 n=len(X); H=np.diag(m*(-1.)**np.arange(n)).astype(complex)
 J=np.zeros((len(edges),n,n),complex)
 if phases is None:phases=np.zeros(len(edges))
 for e,(a,b) in enumerate(edges):
  z=-t*signs[e]*np.exp(1j*phases[e]);H[a,b]=z;H[b,a]=z.conjugate()
  J[e,a,b]=1j*z;J[e,b,a]=-1j*z.conjugate()
 G=np.zeros((len(edges),n))
 for e,(a,b) in enumerate(edges):G[e,a]=-1;G[e,b]=1
 return H,J,G,X
def response(kind,E,t):
 H,J,G,X=cell(kind,E,t);es,V=eigh(H);n=len(H);assert np.max(abs(H@H-E*E*np.eye(n)))<1e-12
 P=V[:,:n//2];Q=V[:,n//2:]
 M=np.array([Q.conj().T@j@P for j in J])
 A=2*np.einsum('aij,bij->ab',M.conj(),M).real
 # Electric pure-vector kernel and static magnetic Hessian computed separately.
 chi=A/(2*E)**3
 uniform=G@X
 eps=uniform.T@chi@uniform
 ref=t*t/(4*E**3) if kind=='dimer' else t*t/(2*E**3)
 assert abs(eps[0,0]-ref)<1e-13
 if kind=='ring':assert np.max(abs(eps-np.eye(2)*ref))<1e-13
 diam=np.zeros(len(J))
 for e,j in enumerate(J):
  ij=np.argwhere(abs(j)>0);K=np.zeros_like(H)
  for a,b in ij:K[a,b]=-H[a,b]
  diam[e]=np.trace(P.conj().T@K@P).real
 static=np.diag(diam)-A/(2*E)
 kb=0 if kind=='dimer' else t**4/(2*E**3)
 expect=np.ones(static.shape)*kb
 assert np.max(abs(static-expect))<1e-12
 assert np.max(abs(static@G))<1e-12
 # Gauge covariance and energy Hessian at nonzero link backgrounds
 max_cov=0;max_fd=0;max_ward=0
 for _ in range(16):
  p=rng.uniform(-.8,.8,len(J));theta=rng.uniform(-np.pi,np.pi,n);h=cell(kind,E,t,p)[0];h2=cell(kind,E,t,p+G@theta)[0];U=np.diag(np.exp(-1j*theta))
  max_cov=max(max_cov,np.max(abs(h2-U@h@U.conj().T)))
  v=rng.normal(size=len(J));v/=np.linalg.norm(v);delta=1e-3
  z=lambda d:eigh(cell(kind,E,t,d*v)[0])[0][:n//2].sum()
  fd=(z(delta)+z(-delta)-2*z(0))/delta**2
  max_fd=max(max_fd,abs(fd-v@static@v))
  # Dynamic vector pure-gauge kernel equals density response times omega^2.
  f=rng.normal(size=n);ome=rng.uniform(.01,2)*E;W=np.diag(f)
  density=2*np.sum(abs(Q.conj().T@W@P)**2)*(2*E)/((2*E)**2+ome**2)
  full=static+A/(2*E)*ome**2/((2*E)**2+ome**2)
  gv=G@f
  max_ward=max(max_ward,abs(gv@full@gv-ome**2*density))
  dynamic=uniform.T@full@uniform
  goal=eps*ome**2/(1+ome**2/(4*E*E))
  assert np.max(abs(dynamic-goal))<1e-10
 assert max_cov<1e-12 and max_fd<4e-5 and max_ward<1e-10
 return dict(kind=kind,E=E,t=t,energy=es.tolist(),vacuum=float(es[:n//2].sum()),electric=eps.tolist(),magnetic=kb,covariance_residual=float(max_cov),hessian_residual=float(max_fd),ward_residual=float(max_ward))
def main():
 rows=[response(k,E,t) for k in ('dimer','ring') for E,t in [(3,.4),(3,1.2),(6,2.0),(5,3.0)]]
 E=6.;iso=[]
 # One dimer per direction and one ring per coordinate plane, fixed all spectra.
 for u in [2.,2.25,3.,4.,4.5,5.]:
  tr=np.sqrt(u);td=np.sqrt(2*u*(u-2))
  rr=response('ring',E,tr);dd=response('dimer',E,td) if td else dict(electric=[[0]],energy=[-E,E],vacuum=-E)
  chi=2*rr['electric'][0][0]+dd['electric'][0][0];kb=rr['magnetic']
  assert abs(chi-kb)<1e-12
  spectra=np.sort(3*rr['energy']+3*dd['energy'])
  assert np.max(abs(abs(spectra)-E))<1e-12
  iso.append(dict(t_ring=tr,t_dimer=td,Delta_ring=np.sqrt(E*E-2*u),Delta_dimer=np.sqrt(E*E-td*td),electric=chi,magnetic=kb,speed=np.sqrt(kb/chi),inverse_alpha_shift=4*np.pi*chi,spectrum=spectra.tolist(),vacuum=3*rr['vacuum']+3*dd['vacuum']))
 assert max(x['inverse_alpha_shift'] for x in iso)/min(x['inverse_alpha_shift'] for x in iso)>6
 print(json.dumps(dict(pair_tests=rows,uniform_iso_spectral_family=iso,notes='Fixed filled bands and bare low-energy matter Hamiltonian; added blocks do not propagate. Gauge field dynamical screening not simulated.'),indent=2))
if __name__=='__main__':main()
