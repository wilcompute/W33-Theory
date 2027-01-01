"""Reciprocal rank-independent branch selector, exact address basis and entropy."""
import itertools as it, math, json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigvalsh
import sympy as S

def labels(F):
 E=list(it.combinations(range(F),2));B=np.array([[int(i not in e)for e in E]for i in range(F)],float).reshape(F,len(E))
 return E,B

def spectra(F,normalized=True):
 if F<3:return np.zeros(F)
 dA=(F-1)*(F-2)/2;dB=F-2
 return np.array([1 if normalized else math.sqrt(dA*dB)]+[1/math.sqrt(dA)if normalized else math.sqrt(dB)]*(F-1))
def record_count(F):return F*(F+1)//2
def logcosh(x):return np.logaddexp(x,-x)-np.log(2.)
def gain(F,Delta,t,beta=np.inf,normalized=True):
 s=spectra(F,normalized);E=np.sqrt(Delta*Delta+t*t*s*s)
 if np.isinf(beta):return float((E-Delta).sum())
 return float((2/beta*(logcosh(beta*E/2)-logcosh(beta*Delta/2))).sum())
def gain_per(F,Delta,t,beta=np.inf,normalized=True):return gain(F,Delta,t,beta,normalized)/record_count(F)
def census():
 num=[]
 for F in range(2,21):
  E,B=labels(F);d=len(E);N=F+d
  dA=(F-1)*(F-2)//2;dB=F-2
  D=B/math.sqrt(dA*dB)if F>=3 else B
  s=np.linalg.svd(D,compute_uv=False)
  want=spectra(F)[:len(s)]
  assert np.allclose(s,want)
  if F>=3:
   # actual uniform flag isometries into directed eligible records
   flags=[(i,j)for i in range(F)for j in range(d)if B[i,j]]
   L=np.zeros((len(flags),F));R=np.zeros((len(flags),d))
   for k,(i,j)in enumerate(flags):L[k,i]=1/math.sqrt(dA);R[k,j]=1/math.sqrt(dB)
   err=max(np.max(abs(L.T@L-np.eye(F))),np.max(abs(R.T@R-np.eye(d))),np.max(abs(L.T@R-D)))
   assert err<1e-12
  else:err=0.
  maxerr=0.
  for Delta,t in ((0,1),(.1,2),(1,1),(2,.5),(10,1)):
   H=np.block([[Delta*np.eye(F),t*D],[t*D.T,-Delta*np.eye(d)]])
   eig=np.linalg.eigvalsh(H)
   energy=-.5*np.abs(eig).sum()
   expected=-Delta*N/2-gain(F,Delta,t)
   maxerr=max(maxerr,abs(energy-expected))
   assert abs(energy-expected)<1e-9
   for beta in (.03,.2,1,4,20):
    free=-float((np.logaddexp(beta*eig/2,-beta*eig/2)/beta).sum())
    want=-(np.logaddexp(beta*Delta/2,-beta*Delta/2)/beta)*N-gain(F,Delta,t,beta)
    maxerr=max(maxerr,abs(free-want));assert abs(free-want)<1e-8
    x=gain_per(F,Delta,t,beta);ref=gain_per(3,Delta,t,beta)
    if F==3:assert abs(ref-x)<1e-10
    else:assert x<=(.8*ref if F>=4 else 0)+1e-10
  num.append(dict(F=F,m=F-1,chart_dimension=d,address_records=N,eligible_flag_count=int(B.sum()),
    normalized_singulars=s.tolist(),uniform_flag_identity_residual=err,energy_and_free_energy_residual=maxerr,
    gain_per_record_unit=gain_per(F,1,1),unnormalized_gain_per_record_unit=gain_per(F,1,1,normalized=False)))
 return num

def pairs_basis():
 rows=[]
 for F in range(2,14):
  m=F-1;edges,B=labels(F);C=[]
  def root(i,j):
   x=np.zeros(F,dtype=np.int64);x[i]=1;x[j]=-1;return x[:m]
  mats=[np.outer(root(i,j),root(i,j))for i,j in edges]
  iu=np.triu_indices(m)
  M=np.stack([x[iu]for x in mats],axis=1)
  det=int(S.Matrix(M).det());assert abs(det)==1
  cnt=0
  for g in range(F-1):
   p=list(range(F));p[g],p[g+1]=p[g+1],p[g]
   T=np.stack([root(p[i],p[-1])for i in range(m)],axis=1)
   for (i,j),X in zip(edges,mats):
    ij=tuple(sorted((p[i],p[j])));Y=mats[edges.index(ij)]
    assert np.array_equal(T@X@T.T,Y)
    cnt+=1
  # All oriented rank-one pair forms correspond to exact chart coordinates.
  rows.append(dict(F=F,m=m,dimension=len(edges),basis_determinant=det,equivariance_checks=cnt))
 # F=3 complement intertwines both permutation modules on every permutation
 F=3;E,B=labels(F);cnt=0
 for p in it.permutations(range(F)):
  P=np.eye(F)[:,p];Q=np.zeros((len(E),len(E)))
  for i,e in enumerate(E):Q[E.index(tuple(sorted(p[k]for k in e))),i]=1
  # P columns p[i], Q columns p[e]
  assert np.array_equal(P@B,B@Q)
  cnt+=1
 # A nondegenerate qPascal chain mass operator cannot commute with this action.
 mass=np.diag([1.,.0765072663771,.00046881893036]);P=np.eye(3)[:,[2,1,0]]
 obstruction=np.linalg.norm(P@mass-mass@P,2)
 return dict(basis=rows,complement_equivariance_checks=cnt,nondegenerate_mass_commutator_norm=float(obstruction),
   meaning='S_F permutation on abstract records only, not on unequal-energy mass-chain states')

def falsifiers():
 rows=[]
 for Delta in (0.,.3,1.,10.):
  # Rigorous tail e_F≤(sqrt2+2)/sqrt(F) unnormalized, choose F≥1000.
  vals=[gain_per(F,Delta,1,normalized=False)for F in range(2,1000)]
  ix=int(np.argmax(vals));F=ix+2
  assert max(vals)>(math.sqrt(2)+2)/math.sqrt(1000)
  assert vals[ix]>gain_per(3,Delta,1)
  rows.append(dict(Delta=Delta,winning_F=F,winning_m=F-1,gain=vals[ix],rank_two_gain=gain_per(3,Delta,1),tail_upper=(math.sqrt(2)+2)/math.sqrt(1000)))
 # Normalization without parity restriction: allow singleton contained in pair.
 # For F=2, two singleton endpoints one pair, one singular=1; record gain d/n=1/3.
 # For F=3 graph cycle degree2; normalized D has singulars 1,.5,.5, below complement.
 controls=[]
 for F in range(2,15):
  E,B=labels(F);C=1-B;D=C/math.sqrt((F-1)*2)
  s=np.linalg.svd(D,compute_uv=False);e=float((np.sqrt(1+s*s)-1).sum()/record_count(F))
  controls.append(dict(F=F,contained_branch_gain_per_record=e))
 return dict(unnormalized=rows,contained_branch=controls)

def renewal(beta,Delta=1,t=1,maxF=250):
 fs=np.arange(2,maxF+1)
 n=np.array([record_count(int(f))for f in fs]);ref=gain_per(3,Delta,t,beta)
 logw=np.array([beta*(gain(int(f),Delta,t,beta)-record_count(int(f))*ref)for f in fs])
 assert abs(logw[1])<1e-9
 # numerical root x=-log z; unique sum exp(logw - n x)=1
 fn=lambda x:float(np.exp(logw-n*x).sum()-1)
 x=brentq(fn,0,2,xtol=1e-15)
 p=np.exp(logw-n*x)
 assert abs(sum(p)-1)<1e-10
 # truncated tail bound: other rank gain at most .8 ref per record.
 # geometric in F beyond maxF, using n_F>=F and increment>=maxF.
 delta=.2*ref;y=beta*delta+x
 tail=math.exp(-y*record_count(maxF+1))/(-math.expm1(-y*(maxF+2)))
 assert tail<1e-10
 good=float(6*p[1]/(p@n))
 return dict(beta=beta,good_rank_record_fraction=good,mean_cell_records=float(p@n),rank_two_cell_probability=float(p[1]),
   pressure=float(x),tail_probability_bound=tail,ref_gain=ref,per_bad_record_free_energy_margin_lower=delta,
   entropy_only_bad_fraction_upper=min(1,math.log(2)/(beta*delta)))

def budget():
 # exact static rank allocation by record number, allow F>=1 rank0 vacancy.
 out=[]
 for N in (6,12,18,30,60,120,240):
  best=[0.]+[-math.inf]*N;winners=[()]+[None]*N
  for k in range(1,N+1):
   for F in range(1,int(math.sqrt(2*k))+1):
    n=record_count(F)
    if n>k:continue
    e=best[k-n]+gain(F,1,1)
    if e>best[k]+1e-12:best[k]=e;winners[k]=winners[k-n]+(F,)
  assert winners[N]==(3,)*(N//6)
  out.append(dict(records=N,optimal_rank_F_sequence=winners[N],total_gain=best[N]))
 return out

def main():
 out=dict(rank_census=census(),chart_address_basis=pairs_basis(),falsifiers=falsifiers(),
          fixed_record_budget=budget(),thermal_renewal=[renewal(b)for b in (.03,.1,.3,1.,3.,10.,20.,50.,100.)])
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS',len(out['rank_census']),'ranks, chart equivariance',sum(z['equivariance_checks']for z in out['chart_address_basis']['basis']))
 print([(z['beta'],z['good_rank_record_fraction'])for z in out['thermal_renewal']])
if __name__=='__main__':main()
