"""Finite-volume Villain + charged rotor certificate.
Run OPENBLAS_NUM_THREADS=1 python photon.py. Requires numpy/scipy."""
import itertools,json,math
import numpy as np
from scipy.special import ive,logsumexp
from scipy.fft import fft
# 3-cell, outward oriented square faces. d1 is 6 faces x 12 edges.
verts=list(itertools.product([0,1],repeat=3));edges=[(v,i) for v in verts for i in range(3) if v[i]==0]
faces=[(a,s) for a in range(3) for s in [0,1]]
d0=np.zeros((len(edges),8),int);d1=np.zeros((6,len(edges)),int)
for ei,(v,i) in enumerate(edges):
 w=list(v);w[i]=1;d0[ei,verts.index(v)]=-1;d0[ei,verts.index(tuple(w))]=1
for fi,(a,s) in enumerate(faces):
 i,j=[k for k in range(3) if k!=a]
 ss=(-1)**a*(2*s-1)
 for ei,(v,k) in enumerate(edges):
  if v[a]!=s:continue
  if k==i:d1[fi,ei]=ss*(1-2*v[j])
  if k==j:d1[fi,ei]=ss*(2*v[i]-1)
d2=np.ones((1,6),int);assert not np.any(d1@d0);assert not np.any(d2@d1)
assert np.linalg.matrix_rank(d1)==5
P=np.eye(6)-d1@np.linalg.pinv(d1)
assert np.max(np.abs(P-np.ones((6,6))/6))<1e-14
rng=np.random.default_rng(13147); probes=rng.normal(size=(8,6));probes/=np.linalg.norm(probes,axis=1)[:,None]
# source is a conserved plaquette boundary: external W of one face, doubled face,
# two adjacent faces, two opposing faces, all six (trivial boundary).
surfaces=np.asarray([[1,0,0,0,0,0],[2,0,0,0,0,0],[1,0,1,0,0,0],[1,1,0,0,0,0],[1,1,1,1,1,1]],dtype=float)
def makegrid(N):
 grid=(np.indices((2*N+1,)*6,dtype=np.int8).reshape(6,-1).T-N)
 return grid
def measure(grid,beta,kappa,charge):
 # zero flux exterior and single species. l determines j exactly.
 l=grid
 B=l@d1
 maxB=int(np.abs(B).max())
 if not kappa:
  valid=(B==0).all(axis=1)
 else:valid=(B%charge==0).all(axis=1)
 l=l[valid];B=B[valid]
 wlog=-np.sum(l.astype(float)**2,axis=1)/(2*beta)
 if kappa:
  b=np.abs(B//charge)
  coeff=ive(np.arange(maxB+1),kappa)/ive(0,kappa)
  wlog+=np.log(coeff[b]).sum(axis=1)
 Z=logsumexp(wlog);w=np.exp(wlog-Z);del wlog
 covl=(l.T*w)@l; covF=np.eye(6)/beta-covl/beta**2
 covj=(B.T*w)@B
 ward_err=float(np.max(np.abs(covj-d1.T@covl@d1)))
 fmin=float(np.linalg.eigvalsh(covF)[0]); jmin=float(np.linalg.eigvalsh(beta*d1.T@d1-covj)[0])
 assert fmin>-2e-9 and jmin>-2e-8
 # Real source completes square: mgf of F = Gaussian mgf * characteristic(l).
 mgf_ratios=[float(np.dot(w,np.cos(l@f/beta))) for f in probes]
 assert min(mgf_ratios)>0 and max(mgf_ratios)<1+1e-12
 # Imaginary-source characteristic of F via Gaussian factor times real l mgf.
 # For m=d2F/(2pi), integer-valued characteristic, using exact 1D sum histogram.
 # Magnetic component at cube orientation has norm^2=6.
 k=l.sum(axis=1); lim=int(np.abs(k).max()); ks=np.arange(-lim,lim+1)
 hist=np.bincount(k+lim,w,minlength=2*lim+1)
 logh=np.full_like(hist,-np.inf);good=hist>0;logh[good]=np.log(hist[good])
 def cf(t):
  return float(np.exp(logsumexp(logh+t*ks/(2*np.pi*beta))-6*t*t/(8*np.pi**2*beta)))
 # Distribution on Z/64Z from sampled periodic CF; high |m| alias exponentially tiny.
 period=64; tt=2*np.pi*np.fft.fftfreq(period)
 cfvals=np.asarray([cf(t) for t in tt]); probs=fft(cfvals).real/period
 # tail estimate from MGF; N truncation breaks exact periodicity, monitor it
 nonzero=float(1-probs[0]); bound=min(1.,2*np.exp(-np.pi**2*beta/3))
 periodic=float(max(abs(cf(t+2*np.pi)-cf(t)) for t in [-.3,0,.7]))
 # truncation shift test may need loose tolerance at high beta; report actual
 assert probs.min()>-2e-6 and nonzero<=bound+2e-6
 # W(J)=Z(with constraint shifted by J)/Z, equivalent to l shift for a boundary.
 # For kappa=0 closed sheets common l, exact numerator after shift sum.
 loops=[]
 for S in surfaces[:-1]:
  r=float(np.dot(w,np.exp((2*(l@S)-np.dot(S,S))/(2*beta))))
  loops.append(r)
 # Exact insertion J=boundary all 6 is identity; use direct symbolic identity not shifted sum.
 return dict(beta=beta,kappa=kappa,charge=charge,Z=float(np.exp(Z)),states=int(len(l)),F_var_diag=float(covF.trace()/6),F_min_eig=fmin,current_max_eig=float(np.linalg.eigvalsh(covj)[-1]),ward_residual=ward_err,current_bound_min_eig=jmin,mgf_range=[min(mgf_ratios),max(mgf_ratios)],monopole_nonzero=nonzero,monopole_bound=bound,character_periodic_residual=periodic,min_probability=float(probs.min()),wilson=loops,gauss_wilson=[float(np.exp(-np.linalg.norm((np.eye(6)-P)@S)**2/(2*beta))) for S in surfaces[:-1]])

def path_checks():
 # actual periodic 4-dimensional complex, signed dual curl of path cochain.
 from collections import defaultdict
 L=4
 verts=list(itertools.product(range(L),repeat=4))
 def shift(v,i,s=1):
  w=list(v);w[i]=(w[i]+s)%L;return tuple(w)
 cofaces=defaultdict(list)
 nf=0
 for v in verts:
  for i,j in itertools.combinations(range(4),2):
   for e,s in [((v,i),1),((shift(v,i),j),1),((shift(v,j),i),-1),((v,j),-1)]:
    cofaces[e].append((nf,s))
   nf+=1
 assert all(len(x)==6 for x in cofaces.values())
 rr=np.random.default_rng(13147); ntests=0; max_ratio=0.;max_n=0
 for attempt in range(240):
  v=verts[int(rr.integers(len(verts)))];seen={v};path=[]
  for _ in range(150):
   opts=[]
   for i in range(4):
    for s in [-1,1]:
     w=shift(v,i,s)
     if w not in seen:opts.append((w,(v,i) if s==1 else (w,i),s))
   if not opts:break
   w,e,s=opts[int(rr.integers(len(opts)))];path.append((e,s));v=w;seen.add(v)
  for nn in sorted(set([1,min(8,len(path)),min(32,len(path)),len(path)])):
   if nn<1:continue
   p=path[:nn]
   for mode in range(6):
    vals=np.zeros(nf,dtype=int)
    signs=[s for e,s in p] if mode==0 else 2*rr.integers(2,size=nn)-1
    for (e,s),sg in zip(p,signs):
     for f,t in cofaces[e]:vals[f]+=sg*t
    norm=int(vals@vals);assert norm<=14*nn-2
    max_ratio=max(max_ratio,norm/nn);max_n=max(max_n,nn);ntests+=1
 return dict(L=L,paths=ntests,max_length=max_n,max_norm_per_edge=max_ratio,new_threshold=7*math.log(14)/math.pi**2,directed_threshold=7*math.log(7)/math.pi**2)

def main():
 rows=[]
 # modest cell tests; large coupling limited finite sum convergence
 N=5;grid=makegrid(N)
 configs=[(b,k,q) for b in [.3,.8,1.5,2.5] for q in [1,2] for k in [0.,.2,.8,2.]]
 for b,k,q in configs:rows.append(measure(grid,b,k,q))
 del grid
 # re-evaluate representative strongest truncation cases
 N2=6;grid=makegrid(N2)
 confirm=[measure(grid,b,k,q) for b,k,q in [(2.5,0,1),(2.5,2.,1),(2.5,2.,2),(.8,2.,1)]]
 del grid
 trunc=[]
 for c in confirm:
  a=next(r for r in rows if (r["beta"],r["kappa"],r["charge"])==(c["beta"],c["kappa"],c["charge"]))
  trunc.append(max(abs(a["monopole_nonzero"]-c["monopole_nonzero"]),abs(a["F_var_diag"]-c["F_var_diag"]),max(abs(x-y) for x,y in zip(a["wilson"],c["wilson"]))))
 # Monotonicity in kappa in each series (Ginibre)
 min_delta=1.
 for b in [.3,.8,1.5,2.5]:
  for q in [1,2]:
   sub=[r for r in rows if r["beta"]==b and r["charge"]==q]
   for r,s in zip(sub,sub[1:]):
    min_delta=min(min_delta,min(np.subtract(s["wilson"],r["wilson"])))
    # q=1 explicit beta=0 screening perimeter comparator
    if s["charge"]==1:
     lb=[]
     for S in surfaces[:-1]:
      J=np.abs(d1.T@S).astype(int)
      lb.append(float(np.prod(ive(J,s["kappa"])/ive(0,s["kappa"]))))
     assert min(np.subtract(s["wilson"],lb))>-2e-6
 assert min_delta>-2e-6
 # Pure gauge no-matter exact Gaussian lower bound on F covariance: Q/beta,
 # and Wilson no larger than Gaussian. Matter can exceed it via screening.
 pure_max=max(max(np.subtract(r["wilson"],r["gauss_wilson"])) for r in rows if r["kappa"]==0.)
 assert pure_max<1e-7
 # independent Higgs-limit wrapped integer variance, exact to negligible Gaussian tail.
 lim=[]
 for beta in [.3,.8,1.5,2.5,6.]:
  n=np.arange(-15,16,dtype=float);w=np.exp(-2*np.pi**2*beta*n*n);w/=w.sum()
  lim.append(dict(beta=beta,F_var=float(4*np.pi**2*np.dot(w,n*n)),W=1.,offsite_covariance=0.))
 print(json.dumps(dict(cube_d1=d1.tolist(),d2d1_zero=True,configs=len(rows),rows=rows,confirm=confirm,truncation_observed_max=max(trunc),min_wilson_monotonic_delta=min_delta,pure_wilson_max_excess=pure_max,screened_examples_exceed_gaussian=int(sum(any(a>b+1e-6 for a,b in zip(r["wilson"],r["gauss_wilson"])) for r in rows if r["kappa"]>0)),max_ward_residual=max(r["ward_residual"] for r in rows+confirm),max_periodicity_residual=max(r["character_periodic_residual"] for r in rows+confirm),higgs_limit=lim,path_certificate=path_checks(),prior_threshold=8*math.log(14)/math.pi**2),indent=2))
if __name__=="__main__":main()
