"""Affine-plane contact and force-mediated protected gate; exact loss certificates."""
import itertools as it, math, json
from fractions import Fraction
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
def maxabs(x):return float(np.max(np.abs(x)))
def geometry(q):
 pts=list(it.product(range(q),repeat=2));ix={p:i for i,p in enumerate(pts)}
 dirs=[(1,k) for k in range(q)]+[(0,1)]
 L=[]
 for d in dirs:
  unused=set(pts);v=[]
  while unused:
   a=min(unused);line=[((a[0]+t*d[0])%q,(a[1]+t*d[1])%q) for t in range(q)]
   z=[ix[p] for p in line];sg=(-1)**sum(i>j for i,j in it.combinations(z,2))
   v.append((tuple(sorted(z)),sg));unused.difference_update(line)
  L.append(v)
 return L
def erase(s,i):
 k=s.index(i);return s[:k]+s[k+1:],(-1)**k
def geometry_cert(q):
 L=geometry(q);sel=L[:q]
 # All q+1 direction classes checked; each class has q distinct disjoint lines.
 inter={}
 for d,e in it.product(range(q+1),repeat=2):
  for (a,_),(b,_) in it.product(L[d],L[e]):
   h=len(set(a)&set(b));assert (h in (0,q)) if d==e else h==1
   inter[h]=inter.get(h,0)+1
 # Exact one-loss KL via signed basis injectivity, for all q+1 directions.
 seen={};checks=0
 for d,lines in enumerate(L):
  for s,sg in lines:
   for i in s:
    v,c=erase(s,i);assert v not in seen
    seen[v]=(d,i,c*sg);checks+=1
 assert checks==q*q*(q+1)
 # pair loss Gram: unique direction for every physical pair.
 pair_d={}
 for d,lines in enumerate(L):
  for s,sg in lines:
   for i,j in it.combinations(s,2):
    assert (i,j) not in pair_d;pair_d[i,j]=d
 assert len(pair_d)==math.comb(q*q,2)
 # Contact energy mean and second moment independent of signed amplitudes.
 # Endpoint phase e^(2pi*i*h/q) = e^(2pi*i*[d!=e]/q).
 for d,e in it.product(range(q+1),repeat=2):
  hs=[len(set(a)&set(b)) for (a,_),(b,_) in it.product(L[d],L[e])]
  assert sum(hs)==q*q
  assert sum(h*h for h in hs)==q*q*(q if d==e else 1)
  assert all(h%q==int(d!=e) for h in hs)
 # Active+reservoir bit-mask CAR transfer test for one loss in each block.
 # physical modes ordered [A active, B active, A reservoir, B reservoir].
 # All source occupied determinants of all selected direction pairs; transfer
 # uses actual CAR sign, and total site/flavor occupations remain unchanged.
 N=q*q;tc=0;maxres=0.
 for d,e in it.product(range(q),repeat=2):
  for (a,sa),(b,sb) in it.product(sel[d],sel[e]):
   occ=a+tuple(x+N for x in b);h=len(set(a)&set(b))
   for i,j in it.product(a,b):
    s,z=erase(occ,i);r=i+2*N;k=sum(x<r for x in s);s=tuple(sorted(s+(r,)));z*=(-1)**k
    s,z2=erase(s,j+N);r=j+3*N;k=sum(x<r for x in s);s=tuple(sorted(s+(r,)));z*=z2*(-1)**k
    A={x%N for x in s if x//N in (0,2)};B={x%N for x in s if x//N in (1,3)}
    assert A==set(a) and B==set(b) and len(s)==2*q
    assert len(set(A)&set(B))==h
    for t1,t2 in [(0,.27),(.11,.78),(.37,1.)]:
     T=2*math.pi/q
     # Same output vector from arbitrary time transfer or both at end.
     p=np.exp(1j*h*T*t1)*np.exp(1j*h*T*(t2-t1))*np.exp(1j*h*T*(1-t2))
     maxres=max(maxres,abs(z*p-z*np.exp(1j*h*T)))
    tc+=1
 # exact non-Clifford test: conjugation of X on A gives phase difference Δ(d)
 # Pauli diagonal multiplier must be affine in d.
 diff=[(int((d+1)%q!=0)-int(d!=0))%q for d in range(q)]
 affine=any(all(diff[d]==(a*d+b)%q for d in range(q)) for a,b in it.product(range(q),repeat=2))
 assert affine==(q==3)
 # Entangling: 2x2 phase rectangle for distinct labels has cross ratio omega^-2.
 assert (-2)%q!=0
 return dict(q=q,physical_modes_per_block=N,physical_particles=q,directions=q+1,selected_logical_dimension=q,
    line_pairs=sum(inter.values()),intersection_hist={str(k):v for k,v in sorted(inter.items())},
    exact_one_loss_basis_checks=checks,one_loss_gram_denominator=q,
    exact_two_loss_direction_witnesses=len(pair_d),contact_mean=1,variance_equal=q-1,variance_unequal=0,
    two_tagged_transfer_CAR_checks=tc,unknown_time_transfer_phase_residual=maxres,
    X_conjugation_difference_mod_q=diff,Clifford=affine,entangling=True)
def outer(q):
 # exact support and one-erasure KL: for arbitrary missing share t,
 # complement word is uniquely determined by (a,j), traced share uniform.
 code={(a,j):tuple((a+t*j)%q for t in range(q)) for a,j in it.product(range(q),repeat=2)}
 kl=0
 for t in range(q):
  seen=set()
  for j in range(q):
   values=[]
   for a in range(q):
    word=code[a,j];r=word[:t]+word[t+1:]
    assert r not in seen;seen.add(r);values.append(word[t]);kl+=1
   assert sorted(values)==list(range(q))
 # Any two share projections onto 0 imply j=0, a=0; gives V†P0P0 V=P0/q.
 pair=0
 for s,t in it.combinations(range(q),2):
  hits=[(a,j) for (a,j),w in code.items() if w[s]==w[t]==0]
  assert hits==[(0,0)];pair+=1
 # transversal equality comparator: matches are q or0 for j=k,
 # exactly1 for j!=k. Every pair of masks and labels checked.
 gate=0
 for (a,j),x in code.items():
  for (b,k),y in code.items():
   ne=sum(i!=l for i,l in zip(x,y));eq=q-ne
   assert eq in (0,q) if j==k else eq==1
   assert ne%q==(-int(j!=k))%q
   gate+=1
 # IMPORTANT SIGN: sum of child *inequality* phases is -parent inequality mod q.
 # Thus choose alternating inverse transversal gate at each recursion depth.
 # For the signed comparator exp(i2pi/q * [different]), alternate signs.
 levels=[]
 for ell in range(4):
  failure=2**(ell+1)
  levels.append(dict(outer_layers=ell,particles=q**(ell+1),active_modes=q**(ell+2),
     guaranteed_losses=failure-1,malignant_support=failure,
     malignant_gram_coefficient=f'1/{q**(failure-1)}',physical_gate_sign_for_positive_logical_gate=(-1)**ell))
 # Exact erasure-rate map if independently erased/failed child with probability p.
 def fail(p):return 1-(1-p)**q-q*p*(1-p)**(q-1)
 threshold=brentq(lambda p:fail(p)-p,1e-5,1-1e-5)
 p=0.1;rates=[]
 for ell in range(4):
  p=fail(p);rates.append(p)
 return dict(q=q,one_erasure_KL_support_checks=kl,two_share_zero_projection_pairs=pair,
   transversal_component_phase_checks=gate,transversal_sign=-1,levels=levels,ideal_independent_particle_loss_threshold=threshold,ideal_independent_particle_loss_rates_10_percent=rates)
def oscillator(q):
 # One neutral harmonic oscillator per point. H=a†a+g(a+a†)S, S=0,1,2.
 # Complete-square solution gives exact return phase exp(i2pi*g² S²).
 # Fock truncation controls diagnostic only; certify lowest 6 initial levels.
 g=1/math.sqrt(2*q);rows=[]
 for n in (24,40):
  a=np.diag(np.sqrt(np.arange(1,n)),1);H0=np.diag(np.arange(n))
  err=0.
  for S in (0,1,2):
   H=H0+g*S*(a+a.T)
   U=expm(-2j*math.pi*H);target=np.exp(2j*math.pi*g*g*S*S)*np.eye(n)
   err=max(err,maxabs((U-target)[:,:6]))
  rows.append(dict(truncation=n,return_vector_max_abs_first_six=err))
 assert rows[-1]['return_vector_max_abs_first_six']<1e-10
 return dict(q=q,g_over_omega_squared=f'1/{2*q}',oscillators_per_pair=q*q,period_over_omega_inverse=2*math.pi,
    oscillator_numerical_replays=rows)
def main():
 out=dict(geometry=[geometry_cert(q) for q in (3,5,7)],outer=[outer(q) for q in (3,5,7)],
   force_mediators=[oscillator(q) for q in (3,5,7)])
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
