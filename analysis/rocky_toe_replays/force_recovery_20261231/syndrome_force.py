"""Actual five-qubit KL force comparator and damping/long-range tradeoff."""
import numpy as np,json,itertools as it
from scipy.linalg import eigh
I=np.eye(2);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);p={'I':I,'X':X,'Y':Y,'Z':Z}
def pauli(s):
 a=np.array([[1]])
 for x in s:a=np.kron(a,p[x])
 return a
G=[pauli(a) for a in ['XZZXI','IXZZX','XIXZZ','ZXIXZ']]
P=np.eye(32,dtype=complex)
for g in G:P=P@(np.eye(32)+g)/2
v,U=eigh(P);B=U[:,v>.5];assert B.shape==(32,2)
errs=[np.eye(32)]+[pauli('I'*i+a+'I'*(4-i)) for i in range(5) for a in 'XYZ']
V=np.column_stack([e@B for e in errs]);assert np.linalg.norm(V.conj().T@V-np.eye(32))<1e-12
# Code perfect syndrome factorization, 0 ground + 15 excited syndrome coordinates, each logical dimension 2.
Q=V[:,:2]@V[:,:2].conj().T
a,b=1,13
C1=errs[a]@Q+Q@errs[a];C2=errs[b]@Q+Q@errs[b]
D=np.diag(np.r_[1.,2*np.ones(13),1.])-np.eye(15,k=1)-np.eye(15,k=-1)
D+=.15*np.eye(15)
def physical(D):
 h=np.zeros((16,16));h[1:,1:]=D
 return V@np.kron(h,I)@V.conj().T
results=[]
for kind,D0 in [('flat_penalty',np.eye(15)),('syndrome_chain',D)]:
 inv=np.linalg.inv(D0);h=physical(D0)
 for lam in [.001,.002,.01,.02,.05]:
  energies={}
  for sa,sb in [(1,1),(1,0),(0,1),(0,0),(1,-1)]:
   H=h+lam*(sa*C1+sb*C2);eig=eigh(H,eigvals_only=True);assert abs(eig[1]-eig[0])<1e-11
   energies[sa,sb]=float(eig[0])
  cross=energies[1,1]-energies[1,0]-energies[0,1]+energies[0,0]
  approx=-2*lam*lam*inv[a-1,b-1]
  bare=eigh(h+lam*(errs[a]+errs[b]),eigvals_only=True)
  results.append(dict(model=kind,lam=lam,coherent_cross_binding=cross,leading_cross=approx,actual_local_Pauli_ground_splitting=float(bare[1]-bare[0]),conditional_ground_splitting=float(abs(eigh(h+lam*(C1+C2),eigvals_only=True)[1]-energies[1,1]))))
# Uniform correction bath is a complex mass of the syndrome propagator. Compare actual scale and asymptotics.
rows=[]
for N in [32,64,128]:
 k=2*np.pi*np.arange(N)/N;p=2-2*np.cos(k);L=p[:,None,None]+p[None,:,None]+p[None,None,:]
 for mode in ['none','constant','laplacian','laplacian_squared']:
  gamma={'none':0*L,'constant':.2+0*L,'laplacian':.2*L,'laplacian_squared':.2*L*L}[mode]
  H=L.copy().astype(complex)-.5j*gamma;H[0,0,0]=1
  R=1/H;R[0,0,0]=0
  real=np.fft.ifftn(R.real).real;imag=np.fft.ifftn(R.imag).real
  res=np.max(abs(2*R.imag-gamma*abs(R)**2))
  assert res<1e-9
  i=(1,0,0)
  rows.append(dict(N=N,mode=mode,lowest_k_squared=float(L[i]),relative_loss_over_energy=float(R.imag[i]/R.real[i]),scaled_low_response=float(L[i]*R.real[i]),coherent_green_axial=real[:N//2+1,0,0].tolist(),dissipation_green_axial=imag[:N//2+1,0,0].tolist(),optical_residual=float(res)))
print(json.dumps(dict(kl_basis_residual=float(np.linalg.norm(V.conj().T@V-np.eye(32))),five_qubit=results,continuum_proxy=rows),indent=2))
