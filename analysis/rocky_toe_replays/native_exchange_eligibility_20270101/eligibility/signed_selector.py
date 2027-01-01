"""Antitwisted routed matter: positive closure penalty, certified dominance."""
from pathlib import Path
from fractions import Fraction as F
import itertools as it,json,math
import numpy as np
from scipy.special import ellipe,logsumexp
from collapse_selector import normal,energy,vectors
# Δ=1, h=40. Choose rho>=19/20 on spectral integral interval [1,2].
H=40
RHO=F(19,20);ALPHA=F(2,3);AMP=300;Q=F(9,17)
# Closed route generator uses six physical steps, half-ring length m=3r.
def baseline(h):return 2*np.sqrt(1+4*h*h)/np.pi*ellipe(4*h*h/(1+4*h*h))
def gap(r,n,h=H):
 m=3*r*n;k=np.arange(m)
 return 3*r*(baseline(h)-np.sqrt(1+4*h*h*np.sin(np.pi*k/m)**2).mean())
def dense(r,n,h=H):
 # Actual local ring matrix: 2m alternating massive fermionic modes, twist
 # (-1)^m. Compare exact negative band to spectral formula.
 m=3*r*n;L=2*m;R=np.zeros((L,L))
 for j in range(L):R[(j+1)%L,j]=(-1.)**m if j==L-1 else 1.
 A=np.diag([(-1.)**j for j in range(L)])-h*(R+R.T)
 e=np.linalg.eigvalsh(A)
 assert e[m-1]<0<e[m]
 x=e[:m].sum();y=-np.sqrt(1+4*h*h*np.sin(np.pi*np.arange(m)/m)**2).sum()
 assert abs(x-y)<2e-10
 return abs(float(x-y))
def proof_constants():
 assert 1+F(3,2*H*H)<(RHO+1/RHO)/2
 # With rho>=19/20 and pi sqrt(2)<5, gap for a closed route
 # is >1/5 rho^(3r); weight AMP*ALPHA^r.
 decay=ALPHA*RHO**3
 assert decay>Q
 assert len({__import__("hex_records").EDGES[i][0] for i in __import__("collapse_selector").RES})==3
 # paired Fourier coefficient bound = 14sqrt(17/8)/(1-Q) < 44.
 assert F(14)**2*F(17,8)/(1-Q)**2<F(44)**2
 assert AMP/5>44
 # Total local route stage weight finite; canonical opposite vectors
 # in shell r exactly (4r²+2)/2=2r²+1. Each costs 6r stages.
 # sum 6 AMP r(2r²+1)ALPHA^r via geometric derivatives.
 a=ALPHA
 stage_sum=6*AMP*(2*a*(1+4*a+a*a)/(1-a)**4+a/(1-a)**2)
 return dict(rho_lower=str(RHO),coupling_decay=str(ALPHA),weighted_decay=str(decay),
  band_fourier_paired_prefactor_upper=44,route_prefactor_lower=60,
  positive_margin_lower=16,total_weighted_stage_sum=str(stage_sum))
def row(p,R,beta):
 a=normal(p);v=vectors(R);rs=np.sum(abs(v),axis=1)
 S=(a@v.T)%p==0
 deg=np.array([AMP*float(ALPHA)**r*(gap(r,1)-gap(r,p))for r in rs])
 assert np.all(deg>0)
 penalty=S@deg
 e=[]
 for a0 in np.array_split(a,max(1,len(a)//128)):
  k=(2*np.pi/p)*a0[:,None,:]*np.arange(p)[None,:,None]
  e.extend(energy(k).mean(axis=1))
 e=np.array(e);w=-beta*p*(e+penalty);z=logsumexp(w)
 # Report log probabilities so vanishing rare events aren't mistaken for exact zeros.
 results=[]
 for r in range(1,R+1):
  good=~np.any(S[:,rs<=r],axis=1)
  if np.any(good)and np.any(~good):
   lg=float(logsumexp(w[good])-z);lb=float(logsumexp(w[~good])-z)
   results.append(dict(relation_radius=r,good_types=int(good.sum()),log_good_probability=lg,log_bad_probability=lb))
 total=e+penalty
 # Symmetry-related near-ties can differ by roundoff across BLAS builds.
 # Store the entire numerically co-minimal orbit at explicit absolute tolerance.
 minimum=float(total.min());tol=1e-10
 winners=sorted(tuple(map(int,x)) for x in a[total<=minimum+tol])
 return dict(prime=p,cutoff=R,beta=beta,types=len(a),min_penalty=float(penalty.min()),
  max_penalty=float(penalty.max()),spectral_winner=list(winners[0]),spectral_co_minimal=[list(w)for w in winners],minimum_total_energy=minimum,tie_tolerance=tol,rows=results)
def main():
 c=proof_constants();controls=[]
 for r in (1,2,3,4,8,12,20,32):
  d=gap(r,1);assert d>float(RHO)**(3*r)/5
  vals=[gap(r,n)for n in (1,2,3,5)]
  assert all(x>=y-1e-10 for x,y in zip(vals,vals[1:])) and vals[-1]>=-1e-10
  controls.append(dict(word_norm=r,closure_gap=d,rigorous_lower=float(RHO)**(3*r)/5,gaps_per_sheet=vals))
 dense_res=max(dense(r,n,h)for r,n,h in it.product((1,2,3),(1,2,3),(1.,4.,40.)))
 out=dict(constants=c,route_checks=controls,dense_local_ring_controls=27,dense_residual=dense_res,
  prime_controls=[row(p,R,b)for p,R,b in ((13,2,1.),(31,2,1.),(31,3,1.),(61,3,1.),(61,4,1.))])
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print('PASS dominance',c,'max ring residual',dense_res)
if __name__=='__main__':main()
