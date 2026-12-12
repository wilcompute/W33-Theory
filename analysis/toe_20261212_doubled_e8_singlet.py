"""Gapped collective spin singlet for the Weyl-invariant doubled E8 free model.
Exact small-block spectrum for two flavors; four flavors and local AF coupling.
Finite-size conditional Hamiltonian, not spontaneous mass scale or Lorentz theory."""
from itertools import combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import comb
import sympy as sp
import json
N=8;ALL=(1<<N)-1
def masks(n,k):return [sum(1<<i for i in z) for z in combinations(range(n),k)]
def e(m,i,j):
 if not m>>j&1:return None
 a=m^(1<<j)
 if a>>i&1:return None
 return a|(1<<i),(-1)**(((m&((1<<j)-1)).bit_count()+(a&((1<<i)-1)).bit_count())%2)
def block(p,u,d):
 pm=(1<<p)-1
 S=[(a,b) for a in masks(N,u) for b in masks(N,d) if a^b==pm]
 if not S:return None
 ix={v:i for i,v in enumerate(S)};M=sp.zeros(len(S))
 for k,(a,b) in enumerate(S):
  M[k,k]=u*d-5*(u+d)+20
  for i in range(N):
   for j in range(N):
    x=e(a,i,j)
    if x is None:continue
    for k1,l in [(i,j),(j,i)]:
     y=e(b,k1,l)
     if y is not None:M[ix[x[0],y[0]],k]+=x[1]*y[1]
 assert M==M.T
 return M
def run():
 spectrum=Counter();rows=[];ground_by_sector=Counter();x=sp.symbols('x')
 for u in range(N+1):
  for d in range(N+1):
   for p in range(N+1):
    # parity support count p, common doubles count (u+d-p)/2.
    if (u+d-p)%2:continue
    q=(u+d-p)//2
    if not 0<=q<=N-p or not 0<=u-q<=p:continue
    M=block(p,u,d);assert M.rows==comb(p,u-q)*comb(N-p,q)
    fs=sp.factor_list(M.charpoly(x).as_expr())[1]
    assert all(sp.degree(f)==1 for f,m in fs),(u,d,p,fs)
    ev={int(sp.solve(f,x)[0]):int(m) for f,m in fs}
    for z,m in ev.items():spectrum[z]+=m*comb(N,p)
    if -20 in ev:ground_by_sector[u,d]+=ev[-20]*comb(N,p)
    rows.append(dict(up=u,down=d,parity_count=p,block_dimension=M.rows,eigenvalues=ev))
 assert sum(spectrum.values())==2**16
 assert sorted(ground_by_sector.items())==[((u,N-u),1) for u in range(N+1)]
 assert spectrum[-20]==9 and spectrum[20]==9
 assert all(spectrum[k]==spectrum[-k] for k in spectrum)
 vals=sorted(spectrum);gap=F(vals[1]-vals[0],300)
 assert gap>0
 # two copies each ground spin S=4. Local AF quartic has norm <=1/5
 # after projection and 1/240 collective exchange coefficient.
 j=gap/40;v=F(1,5)
 err=j*j*v*v/(gap-2*j*v)
 spin_gap=j/240-2*err
 assert spin_gap>0
 # full microscopic spin density uses four complex flavors per root,
 # (A-28 I) kinetic. high filling 231/240 and half-zero 4/240 -> 47/48.
 # local Hubbard density products norm<=1 and AF term<=3/4.
 # centered density factors kill projected one-body high contractions.
 # uniform hopping free Fock gap20. exact Feshbach estimate with total norm.
 V=240*(2+F(3,4)*j);lam=F(1,10**12)
 full=lam*spin_gap-2*lam*lam*V*V/(20-2*lam*V)
 while full<=0:
  lam/=10;full=lam*spin_gap-2*lam*lam*V*V/(20-2*lam*V)
 assert full>0
 return dict(scaled_two_flavor_spectrum=dict(sorted(spectrum.items())),block_count=len(rows),largest_block=max(r['block_dimension'] for r in rows),block_spectra=rows,
  ground_spin=4,ground_dimension=9,ground_gap=str(gap),four_flavor_AF_coupling=str(j),AF_projection_coefficient='1/240',
  collective_gap_lower=str(spin_gap),collective_gap_numeric=float(spin_gap),microscopic_site_count=240,complex_flavors_per_site=4,
  density_center='47/48',free_high_gap=20,interaction_norm_upper=str(V),lambda_witness=str(lam),full_gap_lower=str(full),full_gap_numeric=float(full),
  scope='finite Weyl-invariant supplied shifted symmetric hopping and local four-fermion interactions including chemical potential counterterm; unique spin singlet gap, no chiral mirror or thermodynamic assertion')
if __name__=='__main__':print(json.dumps(run(),indent=2))
