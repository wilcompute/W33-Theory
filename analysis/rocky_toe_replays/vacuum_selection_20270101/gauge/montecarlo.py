"""Sample actual four-dimensional integer polarization after exact gauge integration."""
import numpy as np
import itertools as it,json,math
from pathlib import Path
ROOT=Path(__file__).parent

def run(L,beta,mu,Q):
 shape=(L,)*4
 coords=np.array(list(it.product(range(L),repeat=4)));vol=len(coords)
 prs=list(it.combinations(range(4),2));n=6*vol
 sy=np.zeros(shape+(6,6),complex)
 for k in it.product(range(L),repeat=4):
  p=np.exp(2j*np.pi*np.array(k)/L)-1
  D=np.array([[p[a]*(r==b)-p[b]*(r==a) for r in range(4)]for a,b in prs])
  if np.linalg.norm(p)>1e-9:sy[k]=D@D.conj().T/np.vdot(p,p).real
 kernel=np.fft.ifftn(sy,axes=(0,1,2,3))
 assert np.max(abs(kernel.imag))<1e-12
 delta=(coords[:,None,:]-coords[None,:,:])%L
 # ordered flattened indices (site,plaquette)
 P=kernel.real[tuple(delta.transpose(2,0,1))].transpose(0,2,1,3).reshape(n,n)
 assert np.max(abs(P-P.T))<1e-12
 assert np.max(abs(P@P-P))<1e-11
 a=prs.index((1,2));modes=[(0,1,0,0),(1,1,0,0)]
 probe=np.stack([np.exp(-2j*np.pi*(coords@np.array(k))/L)/math.sqrt(vol) for k in modes])
 pi=[sy[k][a,a].real for k in modes]
 # Direct symmetric ±1 Metropolis updates, integer P untruncated; no matter loop truncation.
 rng=np.random.default_rng(1107+L);p=np.zeros(n,dtype=np.int64);z=np.zeros(n);diag=np.diag(P)
 rate=Q*Q/beta;accept=0;attempt=0;blocks=[];samples=[]
 # update uses contiguous projector row (symmetric)
 for sweep in range(1200):
  idx=rng.permutation(n);ds=rng.choice([-1,1],size=n);u=np.log(rng.random(n))
  for j,d,logu in zip(idx,ds,u):
   de=mu*(d*p[j]+.5)+rate*(d*z[j]+.5*diag[j])
   if logu< -de:
    p[j]+=d;z+=d*P[j];accept+=1
   attempt+=1
  if sweep>=200 and sweep%4==0:
   pp=z.reshape(vol,6)[:,a];samples.append(abs(probe@pp)**2)
  if sweep>=200 and (sweep+1-200)%200==0:
   blocks.append(np.mean(samples,axis=0));samples=[]
 assert np.max(abs(P@p-z))<1e-9
 blocks=np.array(blocks);est=np.array(pi)/beta-Q*Q/beta**2*blocks.mean(0);err=Q*Q/beta**2*blocks.std(0,ddof=1)/math.sqrt(len(blocks))
 lo=np.array(pi)/(beta+Q*Q/mu);hi=np.array(pi)/beta
 assert np.all(est>=lo-5*err-0.01) and np.all(est<=hi+5*err+0.01)
 return dict(L=L,sites=vol,integer_polarization_components=n,acceptance=accept/attempt,independent_block_means_count=len(blocks),samples_per_block=50,projector_rank=int(round(np.trace(P))),momentum=modes,magnetic_fourier_covariance=est.tolist(),block_standard_error=err.tolist(),exact_lower=lo.tolist(),exact_upper=hi.tolist(),max_projector_residual=float(np.max(abs(P@P-P))),max_incremental_update_residual=float(np.max(abs(P@p-z))))
if __name__=='__main__':
 rows=[]
 for L in (2,3,4):
  r=run(L,1.2,1.5,1);rows.append(r);print(L,r['magnetic_fourier_covariance'],r['block_standard_error'],flush=True)
 (ROOT/'montecarlo.json').write_text(json.dumps(rows,indent=2)+'\n')
