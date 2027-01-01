"""Actual native chord gaps with one shared three-dimensional transport symbol.
No extra port or record factors. Conditional Hamiltonian/controlled construction.
"""
import numpy as np,itertools as it
from pathlib import Path
import json
from sectors import C,step,reps,key,dims,t
from native_words import HP,CS,DS,MATCH
HERE=Path(__file__).resolve().parent
# Real skew left quaternion units J_j corresponding to C_j=iJ_j.
J=[c.imag for c in CS]
R=[]
for j in range(3):
 r=np.zeros((4,4))
 r[:,0]=-np.eye(4)[:,j+1]
 for i in range(3):r[:,i+1]=J[i]@np.eye(4)[:,j+1]
 assert np.array_equal(r.T,-r)and np.array_equal(r@r,-np.eye(4))
 assert all(np.array_equal(r@a,a@r)for a in J)
 R.append(r)
ALPHA=[DS[0],1j*CS[2]@DS[1],1j*CS[1]@DS[2]]
BETA=CS[1]
G=ALPHA+[BETA]
assert all(np.max(abs(a@b+b@a-2*np.eye(4)*int(i==j)))<1e-12 for i,a in enumerate(G)for j,b in enumerate(G) )
for i in (1,2):
 V=(np.eye(4)+1j*CS[3-i])/np.sqrt(2)
 assert np.max(abs(V@DS[i]@V.conj().T-ALPHA[i]))<1e-12
 # V is a standard quaternionic gate, reachable simultaneously by native control.
 assert all(np.max(abs(V.imag))<1e-12 and np.max(abs(V@r-r@V))<1e-12 for r in R)

def components(i,a,b):
 d=dims[i]
 Hs=[HP[j+1]for j in range(3)]
 Ah=[reps[key(t[0]@t[MATCH[j][0]]@Hs[j])][i]for j in range(3)]
 Bh=[reps[key(Hs[j])][i]for j in range(3)]
 A=sum(x*np.kron(c,h)for x,c,h in zip(a,CS,Ah))
 B=sum(x*np.kron(c,h)for x,c,h in zip(b,CS,Bh))
 D=(A-B)/2
 assert np.max(abs(D.real))<1e-12
 assert np.max(abs(A@A-np.eye(4*d)))<1e-12 and np.max(abs(B@B-np.eye(4*d)))<1e-12
 assert np.max(abs(D@D-(2*np.eye(4*d)-A@B-B@A)/4))<1e-12
 chord=np.sort(np.linalg.svd(np.eye(4*d)-step(i,a,b,np.zeros(3)),compute_uv=False)/2)
 return D.imag,((A+B)/2).imag,chord

def quaternion_normal(K,d):
 # Choose real orthonormal right-quaternionic frames compatible with K action.
 # Per singular-value cluster K v = g R_y v at v; R_y commutes K and
 # K R_y is symmetric involution times g on nonzero block.
 rr=[np.kron(r,np.eye(d))for r in R]
 left,sv,_=np.linalg.svd(K)
 idx=np.argsort(sv);sv=sv[idx];left=left[:,idx]
 groups=[];start=0
 for j in range(1,4*d+1):
  if j==4*d or abs(sv[j]-sv[start])>1e-9:
   groups.append((float(np.mean(sv[start:j])),left[:,start:j]));start=j
 result=np.zeros_like(K);m=[];used=[]
 for g,U in groups:
  assert U.shape[1]%4==0
  P=U@U.T
  for _ in range(U.shape[1]//4):
   # Enforce K v = g R_y v using spectral projection. For zero block
   # choose any real vector orthogonal to previous right-quaternion frames.
   if g>1e-10:
    Q=(P-K@rr[1]@P/g)/2
   else:
    Q=P;g=0.
   if used:
    F=np.array(used).T;Q=Q-F@(F.T@Q)
   # stable pick: largest-norm deterministic coordinate column
   v=Q[:,int(np.argmax(np.linalg.norm(Q,axis=0)))];v/=np.linalg.norm(v)
   # K and the right action commute, and selected v fixes the sign of g.
   assert np.linalg.norm(K@v-g*rr[1]@v)<1e-8
   fs=[v]+[-r@v for r in rr]
   for j,f in enumerate(fs):result[:,j*d+len(m)]=f
   used.extend(fs);m.append(g)
 m=np.array(m)
 assert np.max(abs(result.T@result-np.eye(4*d)))<1e-8
 assert max(np.max(abs(result@r-r@result))for r in rr)<1e-8
 expected=np.kron(BETA.imag,np.diag(m))
 assert np.max(abs(result.T@K@result-expected))<1e-8
 return result,m

def ham(p,alpha,beta,mass):
 # The Wilson correction is the square of the nearest-neighbor scalar
 # difference for each axis. This removes extra quadratic mass-velocity
 # terms, unlike the ordinary first-difference Wilson mass.
 return mass+sum(np.sin(pj)*a+(1-np.cos(pj))**2*beta for pj,a in zip(p,alpha))

def model(a,b,i,rng):
 d=dims[i];K,L,ch=components(i,a,b)
 U,m=quaternion_normal(K,d)
 assert np.max(abs(ch-np.repeat(m,4)))<1e-8
 alpha=[U@np.kron(a,np.eye(d))@U.T for a in ALPHA]
 beta=U@np.kron(BETA,np.eye(d))@U.T
 mass=1j*K
 errs=[];worderrs=[]
 for p in [np.zeros(3),np.array([np.pi,0,0]),np.pi*np.ones(3)]+[rng.uniform(-np.pi,np.pi,3)for _ in range(16)]:
  H=ham(p,alpha,beta,mass)
  # Reconstruct H from conditional pure shifts and onsite mass, without
  # an independent spatial Hamiltonian: T_i=cos p I-i sin p alpha_i.
  Th=[np.cos(z)*np.eye(4*d)-1j*np.sin(z)*g for z,g in zip(p,alpha)]
  I=np.eye(4*d)
  W=[I-(T+T.conj().T)/2 for T in Th]
  Hword=mass+sum((T.conj().T-T)/(2j)+beta@w@w for T,w in zip(Th,W))
  err=float(np.max(abs(H-Hword)));worderrs.append(err);assert err<1e-7
  expected=np.sort(np.repeat(np.sum(np.sin(p)**2)+(m+np.sum((1-np.cos(p))**2))**2,4))
  err=float(np.max(abs(np.sort(np.linalg.eigvalsh(H)**2)-expected)))
  errs.append(err);assert err<1e-6
 # Test direction-independent quadratic coefficient in E^2 for each mass.
 # At small p the ordinary Wilson correction would change it to 1+g.
 directionerr=0.
 for n in [np.eye(3)[0],np.eye(3)[1],np.eye(3)[2],np.ones(3)/np.sqrt(3)]:
  p=.001*n
  h=(np.sum(np.sin(p)**2)+(m+np.sum((1-np.cos(p))**2))**2-m*m)/(.001**2)
  directionerr=max(directionerr,float(np.max(abs(h-1))))
 assert directionerr<2e-6
 # Coarse lattice p=2k. Formula nonnegative term-by-term, not a grid proof.
 # At all seven nonzero sine nodes Wilson correction >0, smallest exactly4.
 gaps=[]
 for P in it.product((0.,np.pi),repeat=3):
  gaps.append(float(m[0]+np.sum((1-np.cos(P))**2)))
 assert abs(gaps[0]-m[0])<1e-12 and min(gaps[1:])>=m[0]+4-1e-12
 # Canonical alternative avoids selecting an eigenbasis: complementary exchange
 # operators give Clifford axes directly from normalized E and the right quaternion.
 canonical=None
 if m[0]>1e-10 and m[-1]<1-1e-10:
  n=4*d;I=np.eye(n)
  def polar(a):
   u,s,v=np.linalg.svd(a)
   return u@v,float(s[-1])
  assert np.max(abs(K@L+L@K))<1e-11
  assert np.max(abs(K@K+L@L+I))<1e-11
  Q,_=polar(L);Bnorm,_=polar(K);beta_can=1j*Bnorm
  right=[np.kron(r,np.eye(d))for r in R]
  alpha_can=[-Q@r for r in right]
  raw=[-L@r for r in right]
  Omins=[];Ores=[];errors=[];rawerrors=[]
  for j in range(3):
   Jj=np.kron(J[j],np.eye(d))
   O,small=polar(I-Q@Jj)
   assert small>1e-10
   assert abs(np.linalg.det(O)-1)<1e-10
   assert max(np.max(abs(O@r-r@O))for r in right)<1e-8
   assert np.max(abs(O@Jj@O.T-Q))<1e-8
   err=float(np.max(abs(O@np.kron(DS[j],np.eye(d))@O.T-alpha_can[j])))
   Omins.append(small);Ores.append(err);assert err<1e-8
  for i_,g in enumerate(alpha_can):
   assert np.max(abs(g.T-g))<1e-8
   assert np.max(abs(g@mass+mass@g))<1e-8 and np.max(abs(g@beta_can+beta_can@g))<1e-8
   for j_,g2 in enumerate(alpha_can):
    assert np.max(abs(g@g2+g2@g-2*I*int(i_==j_)))<1e-8
   assert np.max(abs(raw[i_]@raw[i_]-(I+K@K)))<1e-11
  for p in [np.zeros(3),np.array([np.pi,0,0]),np.pi*np.ones(3)]+[rng.uniform(-np.pi,np.pi,3)for _ in range(16)]:
   Hc=ham(p,alpha_can,beta_can,mass)
   exp=np.sort(np.repeat(np.sum(np.sin(p)**2)+(m+np.sum((1-np.cos(p))**2))**2,4))
   err=float(np.max(abs(np.sort(np.linalg.eigvalsh(Hc)**2)-exp)));errors.append(err);assert err<1e-6
   Hr=ham(p,raw,beta_can,mass)
   expraw=np.sort(np.repeat((1-m*m)*np.sum(np.sin(p)**2)+(m+np.sum((1-np.cos(p))**2))**2,4))
   err=float(np.max(abs(np.sort(np.linalg.eigvalsh(Hr)**2)-expraw)));rawerrors.append(err);assert err<1e-6
  canonical=dict(polar_intertwiner_min_singular_values=Omins,intertwiner_residual=max(Ores),
    canonical_dispersion_residual=max(errors),unnormalized_dispersion_residual=max(rawerrors),
    unnormalized_velocity_squared=list(map(float,1-m*m)))
 return dict(canonical=canonical,d=d,masses=list(map(float,m)),native_chord_gap_residual=float(np.max(abs(ch-np.repeat(m,4)))),
  quaternionic_frame_residual=float(np.max(abs(U.T@K@U-np.kron(BETA.imag,np.diag(m))))),
  finite_word_hamiltonian_residual=max(worderrs),squared_dispersion_residual=max(errs),
  coefficient_E_squared_max_error_at_1e_3=directionerr,seven_doubler_corner_min_gap=min(gaps[1:]))

def main():
 rng=np.random.default_rng(17)
 n=np.ones(3)/np.sqrt(3);u=np.array([1,-1,0])/np.sqrt(2)
 cases=[]
 for label,a,b in [
   ('shortest_return',np.array([0,2,1])/np.sqrt(5),np.array([2,0,1])/np.sqrt(5)),
   ('reflected_eps_0.2',(n-.2*u)/np.sqrt(1+.2**2),(n+.2*u)/np.sqrt(1+.2**2)),
   ('uniform_identical',n,n)]:
  rows=[model(a,b,i,rng)for i in range(5)]
  cases.append(dict(coins=label,rows=rows))
 out=dict(cases=cases,regular_dirac_quartets=sum(d*d for d in dims),
   supplied_controls='coherent signed linear combinations of translation words, programmable onsite quaternionic gates; not a single fixed-length word',
   dispersion='E^2=sum sin(p_j)^2 + [g + sum (1-cos p_j)^2]^2',
   unique_minima='per branch p=0 on the supplied scaled two-step lattice; disconnected parity copies outside that choice remain',
   global_species='all 60 Dirac quartets (regular multiplicities) retained; no physical selection')
 (HERE/'common_cone.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
 print('PASS native chord-preserving common cone; regular quartets',out['regular_dirac_quartets'])
 for case in cases: print(case['coins'],[(r['d'],r['masses'])for r in case['rows']])
if __name__=='__main__':main()
