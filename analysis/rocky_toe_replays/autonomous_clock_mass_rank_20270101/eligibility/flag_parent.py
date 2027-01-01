"""True flag orbitals and unit port-discrepancy Hamiltonian select rank two."""
from rank_selector import labels,spectra,record_count,logcosh
import numpy as np, math,json,itertools as it
from pathlib import Path
from scipy.special import logsumexp

def flag_matrices(F):
 E,B=labels(F);d=len(E);n=F+d
 flags=list(zip(*np.nonzero(B)));a=len(flags)
 dA=(F-1)*(F-2)//2;dB=F-2
 V=np.zeros((a,F));W=np.zeros((a,d))
 for k,(i,j)in enumerate(flags):V[k,i]=1;W[k,j]=1
 if a:VN=V/math.sqrt(dA);WN=W/math.sqrt(dB)
 else:VN=V;WN=W
 return flags,V,W,VN,WN

def flag_gain(F,Delta,t,beta=np.inf,include_flags=True):
 n=record_count(F);a=F*(F-1)*(F-2)//2
 if not a:return 0.
 s=spectra(F);l=np.r_[1+s,1-s,np.ones(n-2*F)]
 E=np.sqrt(Delta*Delta+t*t*l)
 v=(E-Delta).sum() if np.isinf(beta) else (2/beta*(logcosh(beta*E/2)-logcosh(beta*Delta/2))).sum()
 return float(v)/(n+a if include_flags else n)
def r(x,D,t,beta):
 e=math.sqrt(D*D+t*t*x)
 return e-D if np.isinf(beta) else float(2/beta*(logcosh(beta*e/2)-logcosh(beta*D/2)))

def port_laplacian(F):
 _,V,W,_,_=flag_matrices(F);a=V.shape[0]
 if not a:return np.zeros((0,0)),np.zeros((0,0))
 QV=np.diag((V@V.T).sum(axis=1))-V@V.T
 QW=np.diag((W@W.T).sum(axis=1))-W@W.T
 intra=np.block([[QV,np.zeros_like(QV)],[np.zeros_like(QW),QW]])
 I=np.eye(a)
 L=intra+np.block([[I,-I],[-I,I]])
 assert np.all(L.sum(axis=1)==0) and np.all(np.diag(L)==np.sum(L<0,axis=1))
 assert np.all(np.isin(L[np.triu_indices(2*a,1)],(-1.,0.)))
 return L,intra

def log_canonical_partition(eig,k,beta):
 # fixed-particle-number polynomial coefficient, stable log-space.
 a=np.full(k+1,-np.inf);a[0]=0
 for x in eig:
  a[1:]=np.logaddexp(a[1:],a[:-1]-beta*x)
 return float(a[k])

def controls():
 out=[]
 for F in range(3,13):
  flags,V,W,VN,WN=flag_matrices(F);a=len(flags);n=record_count(F)
  C=np.concatenate([VN.T,WN.T],axis=0)
  s=np.linalg.svd(C,compute_uv=False)
  z=spectra(F);expected=np.sort(np.r_[1+z,1-z,np.ones(n-2*F)])[::-1]
  assert np.allclose(s*s,expected[:len(s)])
  err=0
  if F<=8:
   for D,t in ((0,1),(.1,2),(1,1),(2,.5)):
    H=np.block([[D*np.eye(n),t*C],[t*C.T,-D*np.eye(a)]])
    eig=np.linalg.eigvalsh(H);E=-.5*np.abs(eig).sum()
    expected=-D*(n+a)/2-flag_gain(F,D,t)*(n+a)
    err=max(err,abs(E-expected));assert abs(E-expected)<1e-9
    for beta in (.1,1,5,20):
     est=-float((np.logaddexp(beta*eig/2,-beta*eig/2)/beta).sum())
     want=-np.logaddexp(beta*D/2,-beta*D/2)/beta*(n+a)-flag_gain(F,D,t,beta)*(n+a)
     err=max(err,abs(est-want));assert abs(est-want)<1e-8
     assert r(2,D,t,beta)+1e-12>=math.sqrt(2)*r(1,D,t,beta)
     if F>=4:
      assert flag_gain(F,D,t,beta)<=(5/11)*r(1,D,t,beta)+1e-12
      assert flag_gain(3,D,t,beta)-flag_gain(F,D,t,beta)>=(math.sqrt(2)/3-5/11)*r(1,D,t,beta)-1e-12
  L,intra=port_laplacian(F);eig=np.linalg.eigvalsh(L)
  q=np.linalg.eigvalsh(intra)
  assert np.min(eig)>-1e-9
  lo=int(np.count_nonzero(eig<2-1e-8))
  E=float(eig[:a].sum())
  if F==3:
   assert lo==a and abs(E)<1e-9 and np.allclose(eig,np.r_[np.zeros(a),np.full(a,2)])
  else:
   assert lo<=n and 6*n<=5*a
   assert E>=2*(a-n)-1e-8
   assert (E-a)/(2*a)>=-1/2+1/6-1e-10
   assert (E-a)/(n+2*a)>=-1/4+1/68-1e-10
  canonical=[];base=np.r_[np.zeros(a),np.full(a,2)]
  assert np.all(eig>=base-1e-9)
  for beta in (.1,.5,1.,3.,10.):
   F_rel=(log_canonical_partition(base,a,beta)-log_canonical_partition(eig,a,beta))/beta
   k=a-lo
   # move at least k formerly-low levels 0→2, derivative occupancy bound
   # P(occupied) >=1/(1+exp(beta*x)) at energy x≥0, all other levels ≥0.
   bound=k*(math.log(2)-math.log1p(math.exp(-2*beta)))/beta
   assert F_rel>=bound-1e-7
   canonical.append(dict(beta=beta,free_energy_excess_per_port=F_rel/(2*a),proved_lower_per_port=bound/(2*a)))
  out.append(dict(F=F,m=F-1,address_records=n,flags=a,physical_flag_orbitals=n+a,port_orbitals=2*a,
   flag_parent_energy_free_energy_residual=float(err),flag_parent_gain_per_total_orbital=flag_gain(F,1,1),
   flag_parent_gain_ignoring_flag_cost=flag_gain(F,1,1,include_flags=False),port_levels_below2=lo,numerical_port_kernel=int(np.count_nonzero(abs(eig)<1e-8)),
   port_ground_energy_per_port=(E-a)/(2*a),port_ground_energy_per_address_plus_port=(E-a)/(n+2*a),
   canonical_thermal_controls=canonical))
 return out

def global_budget():
 # Exact compare arbitrary cell ranks at same total port budget, global half filling.
 N=144;spec={F:np.linalg.eigvalsh(port_laplacian(F)[0])for F in (3,4,5,6)}
 choices=[]
 for n3 in range(N//6+1):
  for n4 in range(N//24+1):
   for n5 in range(N//60+1):
    for n6 in range(N//120+1):
     c=(n3,n4,n5,n6);r=tuple(spec)
     if sum(k*len(spec[F])for k,F in zip(c,r))!=N:continue
     e=np.sort(np.concatenate([np.tile(spec[F],k)for k,F in zip(c,r)if k]))
     bad=N-6*n3
     excess=float(e[:N//2].sum())
     assert excess>=bad/6-1e-8
     choices.append(dict(counts_F3_F4_F5_F6=c,bad_ports=bad,ground_excess=excess,lower=bad/6))
 assert min(choices,key=lambda x:x['ground_excess'])['counts_F3_F4_F5_F6']==(24,0,0,0)
 return choices

def fermionic_falsifier():
 # Without Pauli exclusion, any rank can put A bosons in single zero Laplacian mode.
 # Without intra-address coherence, every rank's matching cliques are merely dimers.
 rows=[]
 for F in range(3,9):
  L,intra=port_laplacian(F);a=len(L)//2
  m=L-intra;e=np.linalg.eigvalsh(m)
  assert np.allclose(e,np.r_[np.zeros(a),np.full(a,2)])
  assert np.linalg.eigvalsh(L)[0]<1e-8
  rows.append(dict(F=F,fermion_energy_per_port_without_address_coherence=float(e[:a].sum()/(2*a)-.5),
    boson_energy_per_port_with_address_coherence=-.5))
 return rows

def main():
 out=dict(flag_and_port_controls=controls(),global_half_filling_control=global_budget(),statistics_and_coherence_falsifiers=fermionic_falsifier())
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS',[(x['F'],x['flag_parent_gain_per_total_orbital'],x['port_ground_energy_per_port'])for x in out['flag_and_port_controls']])
if __name__=='__main__':main()
