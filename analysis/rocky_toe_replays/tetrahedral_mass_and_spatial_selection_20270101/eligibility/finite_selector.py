"""One finite edge-incidence antitwist parent; rigorous all-cover zero-T selector."""
from native_geometry import *
from fractions import Fraction as F
from scipy.integrate import quad
from scipy.special import logsumexp
from pathlib import Path
import json

WEIGHT=1500000
def constants():
 # Native imaginary Ihara radius r0=(sqrt(3)-1)/2 <367/1000.
 rr=F(367,1000)
 assert (2*rr+1)**2>3
 # r_aux(0)<19/40: a(0)=1/r+2r; decreasing for r<1/2.
 cap=F(19,40);assert 1/cap+2*cap<F(49,16)
 # aux t<=2, a(t)<=53/16; r>=39/100.
 lo=F(39,100);assert 1/lo+2*lo>F(53,16)
 # 2/pi>7/11, sqrt3/2<87/100, and all even l>=6 dominated.
 ratio=F(7,11)*(lo/rr)**6
 assert F(87,100)**2>F(3,4) and ratio>F(87,100)
 # (1/pi)∫(2r_aux)^2 dt <=9h^4/(4(1+3h²)^1.5)<2.
 aux2=F(9*4**4,4*7**3)
 assert aux2<2
 # Native scaled F2 <1; total scaled coeff <=3*(19/20)^(l-2).
 assert (2*rr)**2*F(87,100)<1
 q=F(19,20);bound=42*3*(2/(1-q)+q/(1-q)**2)
 assert bound==52920
 # Each route m<=9, rho>=19/20 on s∈[1,2]. 2*pi*sqrt2<10.
 assert 1+F(3,2*40**2)<(q+1/q)/2
 routegap=F(1,15)*q**9
 assert routegap>F(1,25)
 margin=WEIGHT*F(1,25)-bound;assert margin==7080
 assert set([(1,),(3,),(4,),(-2,),(-5,4)]).issubset({word(c)for c in HEX})
 # commutator 2 has two distinct singleton-removable letters; all three
 # pure commutator defects are bounded by the sum of DISTINCT physical
 # relation defects (no hidden repeated factor).
 for c in COM:
  core=[abs(j)for j in word(c)if abs(j)<=5]
  assert len(core)==len(set(core)) and set(core)<={1,2,3,4}
 return dict(aux_mass=1,aux_hopping=4,aux_r_lower_t0_2=str(lo),
   native_r_upper=str(rr),coefficient_ratio_at_length6_lower=str(ratio),
   scaled_radius_upper=str(q),scaled_aux_second_moment_upper=str(aux2),
   defect_energy_gain_bound=str(bound),route_mass=1,route_hopping=40,
   reward_sector_weight=WEIGHT,route_defect_gap_lower=str(routegap),
   certified_margin_per_defect=str(margin),native_orbitals_per_sheet=14,
   auxiliary_orbitals_per_sheet=35,routed_orbitals_per_sheet=sum(map(len,REL)),
   total_orbitals_per_sheet=14+35+sum(map(len,REL)))
def scaled_r_native(t):return 2/(math.sqrt(1+t*t)+math.sqrt(3+t*t))
def scaled_r_aux(t):
 a=3+(1+t*t)/16
 return 4/(a+math.sqrt(a*a-8))
def coeff(l):
 return tuple(quad(lambda t:fn(t)**l/math.pi,0,np.inf,epsabs=3e-17,epsrel=2e-10)[0]for fn in (scaled_r_native,scaled_r_aux))
def scaled_traces(a,M):
 # Ihara–Bass roots of characteristic polynomial, stable scaled recurrence.
 a=np.asarray(a);p=len(a)/14;u=2*np.ones_like(a);v=a/2
 ans=[42*p,float(v.sum())]
 for l in range(2,M+1):
  w=(a/2)*v-.5*u
  ans.append(float(w.sum()+7*p*(1+(-1)**l)*2.**(-l)))
  u,v=v,w
 return np.array(ans)
def dense_ring(m,n,h):
 L=2*m*n;A=np.diag(np.array([(-1.)**i for i in range(L)]))
 for i in range(L):
  A[i,(i+1)%L]-=h;A[(i+1)%L,i]-=h
 e=np.linalg.eigvalsh(A);expected=ring_energy(m,n,h)
 assert abs(e[:L//2].sum()-expected)<3e-10
 return abs(float(e[:L//2].sum()-expected))
def route_controls():
 out=[]
 for m in (3,9):
  e1=ring_energy(m,1);d=[]
  for n in range(2,9):
   x=ring_energy(m,n)/n-e1
   assert x>1/25
   d.append(x)
  out.append(dict(half_length=m,one_pass_energy=e1,per_sheet_nonfixed_costs=d))
 return out,max(dense_ring(m,n,h)for m in (3,9)for n in (1,2,3)for h in (1,4,40))
def trace_controls():
 # Numerically reconstruct the SIGNED + POSITIVE combined nonbacktracking energy.
 M=460;pairs={l:coeff(l)for l in range(6,M+1,2)}
 assert all(a<b for a,b in pairs.values())
 g=np.zeros(M+1)
 for l,(n,a)in pairs.items():g[l]=(a+(-1)**(l//2)*n)/l
 base=adjacency(flat((0,0,0),1));ev0=np.linalg.eigvalsh(base);t0=scaled_traces(ev0,M);E0=sum(native_aux(ev0))
 rng=np.random.default_rng(7021);rows=[]
 for p in (2,3,5,7):
  for mode in ('flat','random'):
   P=flat((1,2%p,3%p),p)
   if mode=='random':
    for i in CH:P[i]=rng.permutation(p)
   A=adjacency(P);a=np.linalg.eigvalsh(A);e=sum(native_aux(a));t=scaled_traces(a,M)
   s=float(g@(t-p*t0));res=abs((e-p*E0)-s)
   # |scaled trace difference|<=42p, total scaled moment2<=3.
   tail=42*p*3*(.95**(M-1))/((M+1)*.05)
   assert res<max(2e-8,10*tail)
   # Actual local staggered parents agree with adjacency expression.
   physical=max(abs(negtrace(physical_parent(P,k)[0])-v)for k,v in zip(('native','aux'),native_aux(a))) if p<=3 else None
   if physical is not None:assert physical<2e-11
   # Direct word counts, independently of spectral recurrence.
   H=defects(P);D=sum(H);maxratio=0.;counts=[]
   for l in (6,8,10,12):
    W=list(nonbacktracking_words(l));fixed_total=0;miss_zero=0;closed_nonzero=0
    for w0 in W:
     w=word(w0);v=np.zeros(3,int)
     for j in w:
      if abs(j)>5:v[abs(j)-6]+=1 if j>0 else -1
     q=wordperm(w,P);fixed=int(np.count_nonzero(q==np.arange(p)));fixed_total+=fixed
     if np.all(v==0):
      d=p-fixed
      assert d<=l*l*D
      miss_zero+=d
      if D:maxratio=max(maxratio,d/D/l**2)
     else:closed_nonzero+=fixed
    assert abs(t[l]*2.**l-fixed_total)<1e-6
    counts.append(dict(length=l,walks=len(W),fixed=fixed_total,missing_flat=miss_zero,extra_nonzero=closed_nonzero))
   rows.append(dict(prime=p,mode=mode,defects=D,energy_difference=e-p*E0,series_value=s,series_residual=res,tail_bound=tail,physical_parent_residual=physical,word_controls=counts,max_bound_ratio=maxratio))
 return dict(max_length=M,scaled_coefficient_samples=[dict(length=l,native=pairs[l][0],aux=pairs[l][1])for l in (6,10,18,32,64,128,256,460)],controls=rows)
def two_sheet():
 # Exhaust every 8-cotree sign assignment; explicit static spectral minimizer.
 rows=[]
 for mask in range(256):
  P=flat((0,0,0),2);I=np.arange(2)
  for j,k in enumerate(CH):P[k]=(I+((mask>>j)&1))%2
  n,a=native_aux(np.linalg.eigvalsh(adjacency(P)))
  r,d=route_penalty(P)
  assert r+1e-9>=d/25
  rows.append((mask,d,n+a,r,n+a+WEIGHT*r))
 m=min(z[-1]for z in rows);win=[z for z in rows if abs(z[-1]-m)<1e-6]
 assert all(z[1]==0 for z in win)
 return dict(configurations=len(rows),flat_types=sum(z[1]==0 for z in rows),
    winning_masks=[z[0]for z in win],winning_energy=m,
    min_nonflat_gap=min(z[-1]-m for z in rows if z[1]>0))
def relation_vectors(R):
 return np.array([v for v in it.product(range(-R,R+1),repeat=3)if 0<sum(map(abs,v))<=R and next(x for x in v if x)>0])
def prime_controls():
 V=relation_vectors(4);rv=np.abs(V).sum(axis=1);rows=[]
 for p in (13,31,61,97):
  A=normal(p);N=[];FQ=[]
  for a in np.array_split(A,math.ceil(len(A)/64)):
   k=2*np.pi/p*a[:,None,:]*np.arange(p)[None,:,None]
   n,q=bloch(k);N.extend(n.mean(axis=1));FQ.extend((n+q).mean(axis=1))
  n=np.array(N);e=np.array(FQ);R=A@V.T%p==0
  # Explicitly report all numerical co-minimizers at fixed tolerance.
  winners=np.flatnonzero(e<=e.min()+1e-10)
  bad=[]
  for r in range(1,5):
   good=~np.any(R[:,rv<=r],axis=1)
   if good.any() and (~good).any():
    w=-p*(e-e.min())
    bad.append(dict(radius=r,no_relation_types=int(good.sum()),log_bad_weight=float(logsumexp(w[~good])-logsumexp(w)),
                    energy_gap_bad=float(e[~good].min()-e.min()),all_winners_good=bool(good[winners].all())))
  rows.append(dict(p=p,types=len(A),minimum_combined_energy=float(e.min()),collapsed_energy=float(e[0]),
                   native_minimum=float(n.min()),winners=A[winners].tolist(),controls=bad))
 return rows
def main():
 c=constants();r,rr=route_controls()
 out=dict(constants=c,route_controls=r,route_dense_residual=rr,nonbacktracking=trace_controls(),two_sheet=two_sheet(),prime_controls=prime_controls())
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
 print('PASS finite selector',c,'max dense ring residual',rr,'static p2',out['two_sheet'])
if __name__=='__main__':main()
