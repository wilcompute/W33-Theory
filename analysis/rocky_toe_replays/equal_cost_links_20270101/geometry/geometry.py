"""Two protected six-mode clusters: exact virtual cross-exchange, SU3 twirl and interacting propagation."""
import numpy as np, sympy as s, math,json
from itertools import product,combinations
from collections import Counter,deque
from pathlib import Path
from scipy.sparse import csr_matrix,kron,eye
from scipy.sparse.linalg import eigsh
from scipy.linalg import expm
P=Path(__file__).parent
edges=[(0,3),(2,5),(4,1)]
W=np.zeros((64,4),dtype=np.int64)
for col,(z0,z1) in enumerate(product([0,1],repeat=2)):
 for bs in product([0,1],repeat=3):
  bits=[0]*6
  for i,(a,b) in enumerate(edges):bits[a]=bs[i];bits[b]=bs[i]^[z0,z1,z0^z1][i]
  W[sum(x<<j for j,x in enumerate(bits)),col]=1
assert np.array_equal(W.T@W,8*np.eye(4,dtype=np.int64))
# X-character basis: s,t0,t1,t2, where ti=Zpair_i s.
G=np.array([[1,(-1)**z0,(-1)**z1,(-1)**(z0^z1)] for z0,z1 in product([0,1],repeat=2)],dtype=np.int64)
assert np.array_equal(G.T@G,4*np.eye(4,dtype=np.int64))
def pmat(site,pauli):
 P=np.zeros((64,64),dtype=np.complex128)
 for i in range(64):
  b=(i>>site)&1
  if pauli=='X':j=i^(1<<site);ph=1
  elif pauli=='Z':j=i;ph=(-1)**b
  else:j=i^(1<<site);ph=1j*((-1)**b)
  P[j,i]=ph
 return P
Pq={(i,q):pmat(i,q)for i in range(6)for q in 'XYZ'}
p2={}
for q in 'XYZ':
 for i,j in product(range(6),repeat=2):
  M=G.T@(W.T@Pq[i,q]@Pq[j,q]@W)@G/32
  assert np.max(abs(M.imag))<1e-14 and np.max(abs(M.real-np.rint(M.real)))<1e-14
  p2[q,i,j]=np.rint(M.real).astype(np.int64)
  if (q,j,i) in p2:assert np.array_equal(p2[q,i,j],p2[q,j,i])
SS=[0];ST=list(range(1,4));TS=[4,8,12];TT=[4*i+j for i in range(1,4)for j in range(1,4)]
swap=np.zeros((16,16),dtype=np.int64)
for i,j in product(range(4),repeat=2):swap[4*j+i,4*i+j]=1
def rat(x,d=1):return s.Rational(int(x),int(d))
# All H2 pair coefficients stored as integer multiples of 1/(16J): X/Z -2, Y -1.
def pair_H(a,b,c,d):
 return -2*np.kron(p2['X',a,c],p2['X',b,d])-2*np.kron(p2['Z',a,c],p2['Z',b,d])-np.kron(p2['Y',a,c],p2['Y',b,d])
def invariants(H):
 tr=int(np.trace(H[np.ix_(TT,TT)]));trS=int(np.trace((swap@H)[np.ix_(TT,TT)]))
 return (rat(H[0,0],16),rat(np.trace(H[np.ix_(ST,ST)]),48),
    rat(np.trace(H[np.ix_(TS,TS)]),48),rat(sum(H[i,4*i]for i in range(1,4)),48),
    rat(tr+trS,192),rat(tr-trS,96))
def twirled(c):
 a,b,d,t,e,f=map(float,c)
 U=np.zeros((16,16))
 U[0,0]=a
 for i in ST:U[i,i]=b
 for i in TS:U[i,i]=d
 for i in ST:U[i,4*i]=U[4*i,i]=t
 I=np.eye(16)[np.ix_(TT,TT)]
 U[np.ix_(TT,TT)]=(e+f)/2*I+(e-f)/2*swap[np.ix_(TT,TT)]
 return U
def canonU(U):
 v=U.ravel();k=int(np.argmax(abs(v)>1e-8));ph=v[k]/abs(v[k]);V=U/ph
 V[np.abs(V)<1e-10]=0
 return tuple(np.round(np.concatenate([V.real.ravel(),V.imag.ravel()]),9)),V
def clifford():
 omega=np.exp(2j*np.pi/3)
 X=np.roll(np.eye(3),1,axis=0).astype(complex)
 Z=np.diag([1,omega,omega**2])
 F=np.array([[omega**(i*j) for j in range(3)]for i in range(3)])/math.sqrt(3)
 S=np.diag([1,1,omega])
 out={};key,U=canonU(np.eye(3,dtype=complex));out[key]=U;Q=deque([U])
 while Q:
  a=Q.popleft()
  for g in [X,Z,F,S]:
   k,U=canonU(a@g)
   if k not in out:out[k]=U;Q.append(U)
   assert len(out)<=216
 assert len(out)==216
 # determinant-one lifts, central phases distinguish excitation number mod3.
 R=[]
 for G0 in out.values():
  G0=G0/np.exp(np.log(np.linalg.det(G0))/3)
  for j in range(3):
   Q0=np.zeros((4,4),complex);Q0[0,0]=1;Q0[1:,1:]=omega**j*G0
   R.append(np.kron(Q0,Q0))
 return R
def interface():
 # Native intrablock uniform exchange selection: in X-character basis P sum SWAP P
 # is diag(15,7,7,7); negative intra-exchange gives a leading singlet gap8h.
 intra=sum((np.eye(4,dtype=np.int64)+p2['X',i,j]+p2['Y',i,j]+p2['Z',i,j])for i,j in combinations(range(6),2))/2
 assert np.array_equal(intra,np.diag([15,7,7,7]))
 links=list(product(range(6),repeat=2));counts=Counter();examples={}
 eidx={i:j for j,e in enumerate(edges)for i in e}
 matching=mismatch=0
 for ((a,b),(c,d)) in combinations(links,2):
  H=pair_H(a,b,c,d);v=invariants(H);key=tuple(map(str,v));counts[key]+=1
  examples.setdefault(key,[[a,b],[c,d]])
  # nonzero hopping iff the two links are a full matched Bell interface.
  truth=(a!=c and b!=d and eidx[a]==eidx[c]==eidx[b]==eidx[d])
  assert bool(v[3])==truth
  if truth:matching+=1
  elif a!=c and b!=d and eidx[a]==eidx[c] and eidx[b]==eidx[d]:mismatch+=1
 # all 630 patterns, choose one representative per invariant type; verify finite twirl
 R=clifford();err=[]
 for key,ex in examples.items():
  M=pair_H(*ex[0],*ex[1])/16
  tw=sum((U.conj().T@M@U for U in R),np.zeros((16,16),complex))/len(R)
  expect=twirled(tuple(s.Rational(i)for i in key))
  err.append(float(np.max(abs(tw-expect))))
 assert max(err)<1e-12
 # Twirl example: physical ordered toggled pulses vs exponential of the averaged interaction.
 M=pair_H(0,0,3,3)/16;tw=twirled(invariants(pair_H(0,0,3,3)))
 dyn=[]
 for delta in [.4,.2,.1]:
  U=np.eye(16,dtype=complex)
  G0=expm(-1j*delta*M/len(R))
  for r in R:U=(r.conj().T@G0@r)@U
  err0=float(np.linalg.norm(U-expm(-1j*delta*tw),ord=2))
  dyn.append(dict(cycle_time=delta,operator_norm_error=err0))
 return dict(intrablock_sum_swap_eigenvalues=[15,7,7,7],leading_triplet_gap_coefficient=8,all_unordered_link_pairs=630,matched_hopping_motifs=matching,mismatched_full_Bell_motifs=mismatch,
  distinct_twirl_signatures=len(counts),signature_fields=['E00','E0T','ET0','hop','E6','Ebar3'],
  signatures=[dict(values=list(k),count=v,example=examples[k])for k,v in sorted(counts.items())],
  finite_common_clifford_mod_phase=216,twirl_pulses=len(R),max_twirl_residual=max(err),pulse_cycle_checks=dyn)
def full_ED():
 # H0 single block -sum XX Bell pair - Zparity. sparse exact matrices.
 H=np.diag([-(-1)**i.bit_count()for i in range(64)])
 for i,j in edges:
  for k in range(64):H[k^((1<<i)|(1<<j)),k]-=1
 assert np.array_equal(H@W,-4*W)
 H0=kron(csr_matrix(H),eye(64))+kron(eye(64),csr_matrix(H));H0=H0.tocsr()
 WW=np.kron(W,W);assert np.array_equal(WW.T@WW,64*np.eye(16,dtype=np.int64))
 def sw(i,j):
  k=np.arange(4096);a=i+6;b=j
  q=k^((((k>>a)^(k>>b))&1)*((1<<a)|(1<<b)))
  return csr_matrix((np.ones(4096),(q,k)),shape=(4096,4096))
 Wrot=WW@np.kron(G,G)//1
 # Full SWAP pair effective perturbation, computed in original W basis then rotate.
 patterns=[[(0,0),(3,3)],[(0,2),(3,5)],[(0,0),(2,2)],[(0,0),(0,3)]]
 out=[];checks=[]
 for pi,links in enumerate(patterns):
  V=sum((sw(i,j)for i,j in links),csr_matrix((4096,4096)))
  VW=V@WW
  assert np.array_equal(WW.T@VW,64*np.eye(16))
  Q=VW-WW
  DQ=H0@Q+8*Q
  # Gap eigenvalues 4 and8 across all off-code amplitudes.
  assert np.array_equal(H0@DQ+8*DQ-12*DQ+32*Q,np.zeros_like(Q))
  num=-VW.T@(12*Q-DQ) # factor 1/2048
  pred=(pair_H(*links[0],*links[1])/16-5/16*np.eye(16))
  G2=np.kron(G,G)
  actual=G2.T@(num/2048)@G2/16
  assert np.max(abs(actual-pred))<1e-14
  checks.append(dict(pattern=links,max_exact_projection_residual=float(np.max(abs(actual-pred)))))
  if pi>0:continue
  # generic deterministic start to resolve degeneracies; no claim full excited spectrum.
  rng=np.random.default_rng(20270101)
  for eps in [.16,.08,.04]:
   Htot=H0+eps*V
   # Block Krylov starting with the ENTIRE code space, not one Lanczos vector:
   # exact degeneracies otherwise lose low-energy states.
   Qb=WW/8.;new=Qb
   for step in range(12):
    y=Htot@new
    for _ in range(2):y-=Qb@(Qb.T@y)
    u,sv,vh=np.linalg.svd(y,full_matrices=False)
    new=u[:,sv>1e-10]
    if not new.shape[1]:break
    Qb=np.column_stack([Qb,new])
   val,vec0=np.linalg.eigh(Qb.T@(Htot@Qb))
   val=val[:16];vec=Qb@vec0[:,:16]
   assert len(val)==16 and max(val)<-8+2*eps+1e-10 and eps<.5
   ref=np.linalg.eigvalsh((-8+eps)*np.eye(16)+eps**2*pred)
   error=float(np.max(abs(val-ref)))
   # verify residuals after independent sorting? val sorted already eigsh sorted for SA, sort vec independently.
   ray=np.sum(vec*(Htot@vec),axis=0)
   res=float(np.max(np.linalg.norm(Htot@vec-vec*ray,axis=0)))
   leak=float(np.max(1-np.sum(abs(WW.T@vec)**2,axis=0)/64))
   assert res<1e-9 and error<eps**3 and leak<eps**2
   out.append(dict(epsilon=eps,spectrum_error=error,max_residual=res,max_leakage=leak,block_Krylov_dimension=Qb.shape[1]))
 return dict(exact_pair_projection_checks=checks,finite_4096D_spectrum=out)
def two_particle():
 # t=1; nearest-neighbor contact V6=-.5 and Vbar3=1.
 # Relative half-line at fixed total momentum K: hopping c=2cos(K/2).
 # Bound E=V+c²/V, wavefunction ratio -c/V (if |V|>|c|).
 cases=[]
 N=400
 from scipy.linalg import eigh_tridiagonal
 for K in [0.,math.pi/2,2.8,3.,math.pi]:
  c=2*math.cos(K/2)
  for name,V in [('6',-.5),('bar3',1.)]:
   diag=np.zeros(N);diag[0]=V
   # exact near-edge eigenvector
   val,vec=eigh_tridiagonal(diag,np.full(N-1,-c),select='i',select_range=(0,0) if V<0 else (N-1,N-1))
   theory=V+c*c/V if abs(V)>abs(c) else None
   local=float(vec[0,0]**2)
   if theory is not None:assert abs(val[0]-theory)<1e-10 and abs(local-(1-c*c/(V*V)))<1e-8
   cases.append(dict(K=K,channel=name,V=V,relative_hopping=c,bound=theory is not None,
      extremal_energy=float(val[0]),analytic_bound_energy=theory,contact_probability=local))
 return dict(relative_chain_length=N,cases=cases,one_particle_dispersion="Delta-2t*sum_i cos(k_i)")
def transport():
 omega=np.exp(2j*np.pi/3);A=np.diag([1,omega,omega**2]);B=np.roll(np.eye(3),1,axis=0).astype(complex)
 assert np.max(abs(A@B-omega*B@A))<1e-12
 def embed(U):
  V=np.eye(4,dtype=complex);V[1:,1:]=U;return V
 H=twirled(invariants(pair_H(0,0,3,3)))
 def dressed(G):
  U=np.kron(np.eye(4),embed(G));return U@H@U.conj().T
 rng=np.random.default_rng(31);res=[]
 for k in range(32):
  Q=[]
  for j in range(3):
   U,r=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)));U=U/np.exp(np.log(np.linalg.det(U))/3);Q.append(U)
  A0,B0,G=Q;V=np.kron(embed(A0),embed(B0))
  res.append(float(np.max(abs(V@dressed(G)@V.conj().T-dressed(B0@G@A0.conj().T)))))
 assert max(res)<1e-12
 def ring(B):
  links=[(0,1,A),(1,3,B),(0,2,B),(2,3,A)]
  H=np.zeros((12,12),complex)
  for i,j,U in links:H[3*j:3*j+3,3*i:3*i+3]=-U;H[3*i:3*i+3,3*j:3*j+3]=-U.conj().T
  W=(A@B).conj().T@(B@A)
  phases=np.angle(np.linalg.eigvals(W))
  theory=sorted([-2*math.cos((2*math.pi*m+phi)/4)for phi in phases for m in range(4)])
  actual=np.linalg.eigvalsh(H)
  assert np.max(abs(actual-theory))<1e-12
  amps=[]
  x=np.eye(12,dtype=complex)[:,0]
  for t in [.01,.025,.05,.1,.3,1.]:
   y=expm(-1j*t*H)@x;amps.append(float(np.sum(abs(y[9:12])**2)))
  # exact numerical coefficient (unit input) from matrix power, independent of time.
  short=np.linalg.norm((H@H@x)[9:12]/2)**2
  return dict(spectrum=actual.tolist(),phase=phases.tolist(),arrival_probabilities=amps,leading_t4_coefficient=float(short))
 comm=ring(A);non=ring(B)
 assert abs(non['leading_t4_coefficient']/comm['leading_t4_coefficient']-.25)<1e-12
 return dict(covariance_checks=32,max_covariance_residual=max(res),commuting_link_spectrum=comm,
  noncommuting_link_spectrum=non,times=[.01,.025,.05,.1,.3,1.],
  arrival_probability_ratio=[a/b for a,b in zip(non['arrival_probabilities'],comm['arrival_probabilities'])],
  exact_short_time_ratio="1/4",loop_holonomy="omega^-1 I")
def main():
 a=interface();b=full_ED();c=two_particle();d=transport()
 (P/'results.json').write_text(json.dumps(dict(interface=a,full_ED=b,two_particle=c,transport=d),indent=2)+'\n')
 print({k:v for k,v in a.items()if k!='signatures'})
 print(*a['signatures'],sep='\n')
 print(b);print(c);print(d)
if __name__=='__main__':main()
