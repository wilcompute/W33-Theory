import numpy as np,json,itertools as it
from scipy.linalg import eigh,polar
from sympy.physics.wigner import wigner_6j
import sympy as sy
# Actual spin-one tensor operators.
Splus=np.sqrt(2)*np.array([[0,1,0],[0,0,1],[0,0,0]],float)
sx=(Splus+Splus.T)/2;syy=(Splus-Splus.T)/(2j);sz=np.diag([1.,0.,-1.]);ops=[sx,syy,sz]
def spin(site,O):
 A=np.array([[1.]])
 for i in range(4):A=np.kron(A,O if i==site else np.eye(3))
 return A
S=[[spin(i,o) for o in ops] for i in range(4)]
T=sum((sum(S[i][a] for i in range(4))@sum(S[i][a] for i in range(4)) for a in range(3)))
e,u=eigh(T.real);P=u[:,abs(e)<1e-9];assert P.shape==(81,3)
Dfull=sum(S[0][a]@S[1][a] for a in range(3));Bfull=sum(S[1][a]@S[2][a] for a in range(3))
d,U=eigh((P.T@Dfull@P).real);P=P@U;print("d",d,file=__import__("sys").stderr);assert np.max(abs(d-[-2,-1,1]))<1e-10
D=np.diag(d);B=(P.T@Bfull@P).real
# recoupling sign gauge: 6j definition in parallel paper
F=sy.Matrix(3,3,lambda i,j:sy.sqrt((2*i+1)*(2*j+1))*wigner_6j(1,1,i,1,1,j))
Ds=sy.diag(-2,-1,1);Bs=sy.simplify(F*Ds*F.T)
target=np.array(Bs).astype(float)
for s in it.product([-1,1],repeat=3):
 X=np.diag(s)
 if np.linalg.norm(X@B@X-target)<1e-10:break
else:raise AssertionError((B,target))
P=P@X;B=X@B@X
A=1j*(D@B-B@D)
# Actual scalar spin chirality identity.
eps=lambda i,j,k: 0 if len({i,j,k})<3 else (1 if (i,j,k) in [(0,1,2),(1,2,0),(2,0,1)] else -1)
chi=sum(eps(i,j,k)*S[0][i]@S[1][j]@S[2][k] for i,j,k in it.product(range(3),repeat=3))
assert np.linalg.norm(P.T@chi@P-A)<1e-12 and np.linalg.norm(np.linalg.eigvalsh(A)-[-np.sqrt(3),0,np.sqrt(3)])<1e-12
# Real microscopic selector parent on actual tetrahedral singlet: local ground overlaps under clock mixing.
from scipy.linalg import polar
Xclock=np.roll(np.eye(3),-1,axis=0);Zbias=np.diag([2.,-1.,-1.])
g0=h0=1.;Delta=100.;g=g0*np.sqrt(Delta/2);h=h0*np.sqrt(Delta/2)
psi=[];energies=[];blocks=[]
for k in range(3):
 w=np.exp(2j*np.pi*k/3);m=np.vstack([g*B+h*w*D,g*B-h*w.conjugate()*D])
 HH=np.block([[B,m.conj().T],[m,Delta*np.eye(6)]])
 E,U=eigh(HH)
 v=U[:,0];v*=np.exp(-1j*np.angle(v[np.argmax(abs(v))]))
 psi.append(v);energies.append(float(E[0]));blocks.append(HH)
# fix exact conjugate phase from real parent
psi[2]=psi[1].conj();psi[0]=psi[0].real
assert np.linalg.norm(blocks[2]@psi[2]-energies[2]*psi[2])<1e-10
Fclock=np.column_stack([np.exp(2j*np.pi*k*np.arange(3)/3)/np.sqrt(3) for k in range(3)])
# X shifts down so eigenphase +, real Zbias has offdiag Fourier entries 1.
assert np.linalg.norm(Fclock.conj().T@Xclock@Fclock-np.diag(np.exp(2j*np.pi*np.arange(3)/3)))<1e-12
Zf=Fclock.conj().T@Zbias@Fclock
T=np.array([[Zf[i,j]*np.vdot(psi[i],psi[j]) for j in range(3)] for i in range(3)])
phase=float(np.angle(T[0,1]*T[1,2]*T[2,0]))
# local exact clock-mixing matrix in Fourier basis; check real physical equivalent via transformed basis.
HH=np.zeros((27,27),complex);WP=np.zeros((27,3),complex)
for k in range(3):HH[9*k:9*(k+1),9*k:9*(k+1)]=blocks[k];WP[9*k:9*(k+1),k]=psi[k]
Tfull=np.kron(Zf,np.eye(9))
assert np.linalg.norm(WP.conj().T@Tfull@WP-T)<1e-12
assert np.max(abs((np.kron(Fclock,np.eye(9))@HH@np.kron(Fclock,np.eye(9)).conj().T).imag))<1e-12
local=[]
for eps0 in [.0001,.001,.01,.1]:
 E,U=eigh(HH+eps0*Tfull)
 # lowest three may be contaminated by singlet excited states only if local gaps close; here verify overlap.
 p=WP.conj().T@U[:,:3];rot,_=polar(p);He=rot@np.diag(E[:3])@rot.conj().T
 target=np.diag(energies)+eps0*T
 local.append(dict(epsilon=eps0,exact_E=E[:3].tolist(),low_projection=float(np.linalg.norm(p)**2/3),effective_error=float(np.linalg.norm(He-target)),error_over_eps2=float(np.linalg.norm(He-target)/eps0**2)))
# Full physical spin-selector vector and flat spin protection. Actual matched spin exchange history tensors.
W=np.kron(np.eye(3),P)
pp=[W@v for v in psi]
# local scalar pair and rank-three spin correlations; retain all actual vertices/components
C2=[];C3=[]
for v in pp:
 Sops=[[np.kron(np.eye(3),S[i][a]) for a in range(3)] for i in range(3)]
 vv=[[op@v for op in row] for row in Sops]
 c2=np.zeros((3,3,3,3),complex); c3=np.zeros((3,3,3,3,3,3),complex)
 for i,j,a,b in it.product(range(3),repeat=4):c2[i,j,a,b]=np.vdot(vv[i][a],vv[j][b])
 for i,j,k,a,b,c in it.product(range(3),repeat=6):c3[i,j,k,a,b,c]=np.vdot(vv[i][a],Sops[j][b]@vv[k][c])
 C2.append(c2);C3.append(c3)
assert max(np.max(abs(x.imag)) for x in C2)<1e-12
E2=np.real([[-np.sum(C2[i]*C2[j])/2 for j in range(3)] for i in range(3)])
E3=np.real([[np.sum(C3[i]*C3[j])/4 for j in range(3)] for i in range(3)])
assert abs(E2[1,1]-E2[1,2])<1e-11 and E3[1,1]>E3[1,2]
# Complete connected triangle loop at third order for flattened selected ground states, spin-rotation invariance.
loop=np.zeros((3,3,3))
for A0,B0,C0 in it.product(range(3),repeat=3):
 z=0j
 for i,j,k,a,b,c in it.product(range(3),repeat=6):
  z+=C2[A0][i,k,a,c]*C2[B0][i,j,a,b]*C2[C0][j,k,b,c]
 loop[A0,B0,C0]=(6*z/4).real
assert abs(loop[1,1,1]-loop[1,2,1])<1e-11
# Three clock cells, all 27 orientation sectors; pair and triangle diagonal terms and actual T projection.
states=list(it.product(range(3),repeat=3));orient=np.array([sum([0,1,-1][k] for k in s) for s in states])
T3=sum(np.kron(np.kron(T if j==0 else np.eye(3),T if j==1 else np.eye(3)),T if j==2 else np.eye(3)) for j in range(3))
edges=[(0,1),(1,2),(2,0)]
controls=[]
for J in [.05,.1,.2]:
 Ds=10.;pair2=J*J/Ds;pair3=J**3/Ds**2
 diag0=np.array([sum(energies[k] for k in s)+sum(pair2*E2[s[a],s[b]]+pair3*E3[s[a],s[b]] for a,b in edges)+pair3*loop[s] for s in states])
 diag0-=min(diag0)
 # Pair Ising coupling inside oriented ± sector. delta split per bond positive.
 ising=pair3*(E3[1,1]-E3[1,2])/2
 assert ising>0
 for ratio in [0.,.05,.2,1.,5.,20.]:
  eps=ratio*ising
  Hnet=np.diag(diag0)+eps*T3
  E,U=eigh(Hnet);v=U[:,0];prob=abs(v)**2
  pzero=sum(prob[i] for i,s in enumerate(states) if 0 in s)
  # zero-field orientation sign expectation for unique ground; at eps=0 arbitrary chosen degenerate ground.
  gs=int(sum(abs(E-E[0])<1e-10))
  if eps>0 and gs==1: print("orient",J,ratio,E[1]-E[0],prob@orient,file=__import__("sys").stderr);assert abs(prob@orient)<1e-5
  controls.append(dict(J=J,Delta_s=Ds,ising=float(ising),epsilon=eps,ratio=ratio,ground_degeneracy=gs,gap=float(E[1]-E[0]),energy_levels=E[:10].tolist(),mean_orientation=float(prob@orient),orientation_variance=float(prob@(orient**2)-(prob@orient)**2),zero_sector_probability=float(pzero),ground_probability_six_frustrated=float(sum(prob[i] for i,s in enumerate(states) if 0 not in s and len(set(s))==2))))
# Orientation-only 6-state ring at small tunneling: derive splitting by exact adjacency.
low=[s for s in states if 0 not in s and len(set(s))==2]
ids=[states.index(s) for s in low];six=T3[np.ix_(ids,ids)]
six_ev=np.linalg.eigvalsh(six)
# Non-equilibrium orientation witness, exact 27D real parent vs low ground-only graph.
# Initially time-reversal-even k=0 ground (not a stationary state after the real bias is switched on).
transient=[]
for eps0 in [.001,.01,.05,.1]:
 EE,V=eigh((np.block([[blocks[0],np.zeros((9,9)),np.zeros((9,9))],[np.zeros((9,9)),blocks[1],np.zeros((9,9))],[np.zeros((9,9)),np.zeros((9,9)),blocks[2]]])+eps0*Tfull))
 Et,Ut=eigh(np.diag(energies)+eps0*T)
 times=np.linspace(0,1000,2001)
 exact=V@(np.exp(-1j*(EE[:,None]-EE[0])*times[None,:])*(V.conj().T@WP[:,0])[:,None])
 eff=Ut@(np.exp(-1j*(Et[:,None]-Et[0])*times[None,:])*Ut[0,:].conj()[:,None])
 raw=np.sum(abs(exact[9:18,:])**2,axis=0)-np.sum(abs(exact[18:27,:])**2,axis=0)
 pr=WP.conj().T@exact
 filtered=abs(pr[1,:])**2-abs(pr[2,:])**2
 lowdiff=abs(eff[1,:])**2-abs(eff[2,:])**2
 transient.append(dict(eps=eps0,max_abs_raw_orientation=float(max(abs(raw))),max_abs_filtered_orientation=float(max(abs(filtered))),max_abs_projected_orientation=float(max(abs(lowdiff))),min_low_probability=float(min(np.sum(abs(pr)**2,axis=0)))))
print(json.dumps(dict(transient=transient,local_energies=energies,clock_bias_projected=[[[float(z.real),float(z.imag)] for z in row] for row in T],bargmann_phase=phase,local_bias_tests=local,E2=E2.tolist(),E3=E3.tolist(),triangle_loop=loop.tolist(),six_state_tunneling_eigenvalues=six_ev.tolist(),controls=controls,scope='real clock bias and flat-protected three-cell orientation network, projected weak-coupling effective model; no physical CKM or anomaly cancellation'),indent=2))
