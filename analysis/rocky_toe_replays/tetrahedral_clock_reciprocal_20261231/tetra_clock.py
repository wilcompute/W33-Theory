"""Spin-one tetrahedral intertwiner clock from boson hopping and Z4 flux."""
import numpy as np,itertools as it,json
from scipy.sparse import csr_matrix
from scipy.linalg import null_space,eigh,expm
def comp(n,d):
 if d==1:yield(n,);return
 for i in range(n+1):
  for x in comp(n-i,d-1):yield (i,)+x
# n=2 bosons per cell, four cells, fixed total spin-z zero.
states=[tuple(sum(([a,b] for a,b in zip(u,v)),[])) for u in comp(4,4) for v in comp(4,4)]
up=[tuple(sum(([a,b] for a,b in zip(u,v)),[])) for u in comp(5,4) for v in comp(3,4)]
ix={v:i for i,v in enumerate(states)};iy={v:i for i,v in enumerate(up)}
def move(f,g,o):
 if o[g]==0:return None,0
 x=list(o);x[g]-=1;v=np.sqrt(o[g]*(x[f]+1));x[f]+=1;return tuple(x),v
rr=[];cc=[];vv=[]
for k,o in enumerate(states):
 for i in range(4):
  z,v=move(2*i,2*i+1,o)
  if z is not None:rr.append(iy[z]);cc.append(k);vv.append(v)
A=csr_matrix((vv,(rr,cc)),shape=(len(up),len(states)))
Z=null_space(A.toarray());assert Z.shape[1]==105
h=np.array([sum((sum(o[2*i:2*i+2])-2)**2 for i in range(4))/2 for o in states])
H0=Z.T@(h[:,None]*Z);q,B=eigh(H0);P=B[:,abs(q)<1e-8];assert P.shape[1]==3
R=(B[:,q>1e-8]/q[q>1e-8])@B[:,q>1e-8].T
edges=list(it.combinations(range(4),2));D={}
for i,j in edges:
 rr=[];cc=[];vv=[]
 for k,o in enumerate(states):
  for a in range(2):
   z,v=move(2*j+a,2*i+a,o)
   if z is not None:rr.append(ix[z]);cc.append(k);vv.append(v)
 H=csr_matrix((vv,(rr,cc)),shape=(len(states),)*2)
 D[i,j]=Z.T@(H@Z)
# Actual spin metric on fixed n via E†E = n+n²/2+2J_i·J_j.
pair={}
for e,U in D.items():pair[e]=(P.T@U.T@U@P-4*np.eye(3))/2
chi=1j*(pair[(0,1)]@pair[(1,2)]-pair[(1,2)]@pair[(0,1)])
lam=np.linalg.eigvalsh(chi);assert abs(lam[0]+lam[2])<1e-10 and abs(lam[1])<1e-10
# Actual all 64 magnetic sectors at zero electric stiffness, gauge-fixed link phases.
faces=[(1,2,3),(0,3,2),(0,1,3),(0,2,1)]
rows=[]
for config in it.product(range(4),repeat=3):
 phase={(0,i):0 for i in range(1,4)};phase.update(dict(zip([(1,2),(1,3),(2,3)],config)))
 def a(i,j):return phase[(i,j)] if i<j else -phase[(j,i)]
 flux=[(a(i,j)+a(j,k)+a(k,i))%4 for i,j,k in faces]
 V=sum(-1j**phase[e]*D[e]-(-1j)**phase[e]*D[e].T for e in edges)
 Vp=V@P; H2=-Vp.conj().T@R@Vp;H3=Vp.conj().T@R@V@R@Vp
 scalar=np.trace(H2).real/3
 assert np.linalg.norm(H2-scalar*np.eye(3))<1e-9
 # For orientation chosen, spin chirality of all outward faces = -chi_012.
 # H3 = -2 Re(sum e^{iθ} S) and S is -12i chi_face ; expected plus chi times sin.
 f=sum(np.sin(np.pi*np.array(flux)/2));err=np.linalg.norm(H3-24*f*chi)
 if err>1e-8: assert np.linalg.norm(H3+24*f*chi)<1e-8
 eig=np.linalg.eigvalsh(H3)
 # Small exact microscopic spectra, no projected pulse.
 exact={}
 for t in [.005,.01,.02]:
  z=eigh(H0+t*V,eigvals_only=True,subset_by_index=(0,2));approx=scalar*t*t+eig*t**3
  exact[str(t)]={'ground':float(z[0]),'levels':z.tolist(),'max_error':float(max(abs(z-approx)))}
 rows.append(dict(config=config,faces=flux,sum_sin=float(f),H2_scalar=scalar,H3_eigenvalues=eig.tolist(),H3_formula_residual=float(min(err,np.linalg.norm(H3+24*f*chi))),exact=exact))
wins={}
for t in [.005,.01,.02]:
 vals=sorted((z['exact'][str(t)]['ground'],z['faces']) for z in rows)
 wins[str(t)]=dict(faces=[v[1] for v in vals[:2]],degeneracy_gap_to_third=vals[2][0]-vals[0][0],ground_pair_difference=vals[1][0]-vals[0][0])
 assert set(map(tuple,wins[str(t)]['faces']))=={(1,1,1,1),(3,3,3,3)}
# Exact known-site erasure compression for each of four spin-1 faces on bare 3-state code.
# P in original fixed n occupation basis; check each local matrix unit.
F=Z@P; inds=[j for j,o in enumerate(states) if all(sum(o[2*i:2*i+2])==2 for i in range(4))]
f=F[inds,:];occ=[states[i] for i in inds];loc={o:i for i,o in enumerate(occ)};err=0
for i in range(4):
 for a,b in it.product(range(3),repeat=2):
  O=np.zeros((len(inds),len(inds)))
  for j,o in enumerate(occ):
   if o[2*i]!=b:continue
   oo=list(o);oo[2*i]=a;oo[2*i+1]=2-a
   if tuple(oo) in loc:O[loc[tuple(oo)],j]=1
  err=max(err,np.linalg.norm(f.conj().T@O@f-(np.eye(3)/3 if a==b else np.zeros((3,3)))))
assert err<1e-10
# At selected third-order flux, oriented volume spectrum evenly spaced: exact protected pointer rotation.
freq=24*4*lam[-1];e,U=eigh(96*chi);p0=U@np.ones(3)/np.sqrt(3);p1=U@np.exp(-2j*np.pi*np.arange(3)/3)/np.sqrt(3);time=2*np.pi/(3*freq)
phase=np.exp(-1j*e[0]*time);cycle=np.linalg.norm(expm(-1j*96*chi*time)@p0-phase*p1)
assert cycle<1e-10
# Actual Z4 electric shift in the gauge-fixed cycle variables. In the
# bare n=2 sector restoring the tree gauge carries no matter phase.
configs=list(it.product(range(4),repeat=3));ci={c:i for i,c in enumerate(configs)}
G=np.zeros((64,64))
for e in edges:
 delta=np.zeros(3,dtype=int)
 if e[0]==0:
  u=e[1]
  for j,(a,b) in enumerate([(1,2),(1,3),(2,3)]):delta[j]=(a==u)-(b==u)
 else:delta[[(1,2),(1,3),(2,3)].index(e)]=1
 for j,c in enumerate(configs):
  z=ci[tuple((np.array(c)+delta)%4)];G[z,j]+=1;G[j,z]+=1
assert np.max(abs(G-G.T))==0
f=np.array([z['sum_sin'] for z in rows]);i_plus=int(np.argmax(f))
# At fixed spin volume eigenvalue, H3 + electric shifts is a physical
# projected Z4 link operator (units t³/U²); compare actual dynamical mixing.
dynamic=[]
for kappa in [0.,.1,1.,3.,10.]:
 spectra=[];gs=[]
 for eigen in lam:
  W=np.diag(24*f*eigen)-kappa*G
  e,v=eigh(W);gs.append(v[:,0]);spectra.append((e,v))
 # use the selected volume-negative angle sector and its own flux ground.
 e,v=spectra[0];flux=gs[0];local=float(abs(flux[i_plus])**2)
 propagated=[]
 for e,v in spectra:propagated.append(v@(np.exp(-1j*e*time)*(v.T@flux)))
 vec=np.stack(propagated)/np.sqrt(3);rho=vec@vec.conj().T
 target=np.exp(-2j*np.pi*np.arange(3)/3)/np.sqrt(3)
 fid=float(np.vdot(target,rho@target).real)
 energies=[float(z[0][0]) for z in spectra]
 dynamic.append(dict(kappa=kappa,selected_flux_probability=local,one_tick_reduced_clock_fidelity=fid,volume_conditioned_ground_energies=energies,ground_pair_splitting=abs(energies[0]-energies[2])))
assert dynamic[0]['one_tick_reduced_clock_fidelity']>1-1e-12
print(json.dumps(dict(m0_dimension=len(states),singlet_dimension=Z.shape[1],bare_dim=P.shape[1],volume_spectrum=lam.tolist(),all_flux_sectors=rows,selection=wins,erasure_residual=float(err),clock_coefficient=float(freq),clock_period_one_step_in_U2_over_t3=float(time),cycle_residual=float(cycle),electric_dynamics=dynamic),indent=2))
