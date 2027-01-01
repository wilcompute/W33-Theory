"""Autonomous crossed-exchange coupling of two four-spin relational clocks.
Local positive spin penalties and physical pair swaps (energy in J=1).
"""
import itertools,math,json,numpy as np
from scipy.linalg import eigh
from holonomy_clock import logical,swap,X,Y,Z,I
Q,logic=logical();P=np.kron(Q,Q);d=256;full=np.eye(d)
A=np.array(logic['S12']);B=np.array(logic['S23'])
def operators():
 # A and B spin Casimir S^2= (3n/4)I+(1/2) sum sigma_i.sigma_j
 # = sum internal SWAPs for n=4.
 H0=sum(swap(8,i,j) for b in [range(0,4),range(4,8)] for i,j in itertools.combinations(b,2))
 assert np.max(abs(H0@P))<1e-12
 V={(i,j):swap(8,i,4+j)-full/2 for i,j in itertools.product(range(4),repeat=2)}
 # P V P=0; intermediate both spin-one j=1 excitations, energy 4.
 for vv in V.values():
  assert np.max(abs(P.T@vv@P))<1e-12
  assert np.max(abs(H0@(vv@P)-4*vv@P))<1e-12
 return H0,V
def main():
 H0,V=operators();pairs=list(V);mat=[V[e]@P for e in pairs]
 T=np.empty((16,16,4,4))
 for i,v in enumerate(mat):
  for j,w in enumerate(mat):T[i,j]=-v.T@w/4
 def eff(gs):
  return np.einsum('i,j,ijab->ab',gs,gs,T)
 # Search signed matching patterns (at most four links). On each pair of distinct endpoints
 # compare actual projected effective term to the rotational-singlet derivation.
 identity_residual=0.
 for a,(i,j) in enumerate(pairs):
  for b,(k,l) in enumerate(pairs):
   AA=np.eye(2) if i==k else (2*Q.T@swap(4,i,k)@Q-np.eye(2))/3
   BB=np.eye(2) if j==l else (2*Q.T@swap(4,j,l)@Q-np.eye(2))/3
   expected=-(3/16)*np.kron(AA,BB)
   identity_residual=max(identity_residual,float(np.max(abs(T[a,b]-expected))))
 assert identity_residual<1e-12
 # Clock resonance H_C+H_S has 2D zero band for equal positive rates.
 Hsum=np.kron(A,I)+np.kron(I,A)
 best=None;tested=0
 for supp in itertools.combinations(range(16),4):
  if len(set(pairs[i][0]for i in supp))!=4 or len(set(pairs[i][1]for i in supp))!=4:continue
  for signs in itertools.product([-1,1],repeat=3):
   gs=np.zeros(16);gs[list(supp)]=[1,*signs]
   H=eff(gs);ev,w=np.linalg.eigh(H)
   if ev[1]-ev[0]<1e-10:continue
   v=w[:,0];con=2*abs(np.linalg.det(v.reshape(2,2)));stat=np.linalg.norm(Hsum@v)
   score=(con-2*stat,ev[1]-ev[0]);tested+=1
   if best is None or score[0]>best[0][0]+1e-10 or abs(score[0]-best[0][0])<=1e-10 and score[1]>best[0][1]+1e-10:best=(score,gs,H,ev,v,con,stat)
 score,gs,H,ev,v,con,stat=best
 # all-plus diagonal comparator exactly selects maximal entanglement:
 gd=np.array([int(i==j)for i,j in pairs]);Hd=eff(gd);ed,wd=np.linalg.eigh(Hd)
 w=wd[:,0];cd=float(2*abs(np.linalg.det(w.reshape(2,2))))
 assert abs(cd-1)<1e-12
 Hdif=np.kron(A,I)-np.kron(I,A)
 statd=float(np.linalg.norm(Hdif@w));assert statd<1e-12
 # exact finite Hamiltonian eigenspectrum and leakage, first state approaching chosen comparator.
 vv=sum(g*V[p]for g,p in zip(gd,pairs));sims=[]
 for g in [.1,.05,.025,.0125]:
  M=H0+g*vv;ev,WW=eigh(M,subset_by_index=[0,4]);w0=WW[:,0];c=P.T@w0;weight=np.linalg.norm(c)**2;c/=math.sqrt(weight)
  sims.append(dict(g=g,scaled_eigenvalues=(ev[:4]/g**2).tolist(),
      spectral_error=float(np.max(abs(ev[:4]/g**2-ed))),leakage=float(1-weight),
      logical_ground_concurrence=float(2*abs(np.linalg.det(c.reshape(2,2)))),
      relative_clock_stationarity=float(np.linalg.norm(Hdif@c))))
 assert sims[-1]['spectral_error']<sims[0]['spectral_error']
 # Add a signed logical rate selector. In Bell basis Phi+ unchanged; Psi block mixes.
 # Hd+Omega(A_L⊗I−I⊗A_L) ground is Phi+ iff |Omega|<1/√2.
 rates=[]
 full_diff=swap(8,0,1)-swap(8,4,5)
 for om in [0.,.25,.5,.7,.72,1.]:
  ev,W=np.linalg.eigh(Hd+om*Hdif)
  overlap=float(abs(np.vdot(w,W[:,0]))**2)
  expected=min(-2.,(-1-math.sqrt(1+16*om*om))/2)
  assert abs(ev[0]-expected)<1e-12
  assert (overlap>1-1e-10) if om<1/math.sqrt(2) else (overlap<1e-10)
  g=.0125; e,Wf=eigh(H0+g*vv+om*g*g*full_diff,subset_by_index=[0,0])
  c=P.T@Wf[:,0];weight=np.linalg.norm(c)**2;c/=math.sqrt(weight)
  rates.append(dict(relative_rate=om,effective_ground=float(ev[0]),effective_bell_overlap=overlap,
      finite_projected_bell_overlap=float(abs(np.vdot(w,c))**2),finite_leakage=float(1-weight)))

 return dict(single_bridge_first_order_zero=True,identity_residual=identity_residual,tested_unique_matchings=tested,
             best_equal_sign_rate_candidate=dict(bridges=[(pairs[i],int(g))for i,g in enumerate(gs)if g],
                effective=H.tolist(),concurrence=float(con),equal_rate_stationary_residual=float(stat)),
             all_diagonal_bridges=dict(effective=Hd.tolist(),spectrum=ed.tolist(),ground_concurrence=cd,
                 opposite_generator_stationary_residual=statd,sims=sims,critical_rate=1/math.sqrt(2),rates=rates))
if __name__=='__main__':print(json.dumps(main(),indent=2))
