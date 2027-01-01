"""Positive non-Gaussian single-mode transfer control of acoustic spectral bound."""
import math,json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
ROOT=Path(__file__).parent

def theta(mu,z):
 z=(z+np.pi)%(2*np.pi)-np.pi
 f=sum(np.exp(-(z-2*np.pi*n)**2/(2*mu)) for n in range(-3,4))
 return f/sum(math.exp(-(2*np.pi*n)**2/(2*mu)) for n in range(-3,4))

def run(L,beta,mu,Q,step=.16):
 s=2*math.sin(math.pi/L)
 # broad position width in ground state scales s^-1/2
 h=step;X=np.arange(-math.ceil(9/(math.sqrt(s)*h)),math.ceil(9/(math.sqrt(s)*h))+1)*h
 M=np.exp(-beta*(s*X)**2/4)*np.sqrt(theta(mu,Q*s*X))
 dx=X[:,None]-X[None,:]
 W=np.exp(-beta*dx*dx/2)*theta(mu,Q*dx)
 T=h*(M[:,None]*W*M[None,:])
 # symmetric positive trace-class discretized transfer, enough top states for magnetic probe
 vals,U=eigh(T,subset_by_index=[len(X)-70,len(X)-1])
 assert min(vals)>0
 vals=vals[::-1];U=U[:,::-1]
 energy=np.maximum(-np.log(vals/vals[0]),0);weight=abs(U.T@(s*X*U[:,0]))**2
 weight[0]=0
 Z=sum(weight);c1=1/(beta+Q*Q/mu);c2=1/beta
 alpha=math.sqrt(c1/(8*c2));Mband=math.sqrt(16*c2/c1)
 d=2*np.sinh(energy/2)
 band=float(weight[(d>=alpha*s)&(d<=Mband*s)].sum())
 def C(w):
  return float(np.dot(weight[1:],np.sinh(energy[1:])/(np.cosh(energy[1:])-math.cos(w))))
 tests=[]
 for factor in (0,1,2,4):
  if factor*s>=2:continue
  w=2*math.asin(factor*s/2)
  lo=c1/(1+factor*factor);hi=c2/(1+factor*factor);val=C(w)
  assert lo-5e-5<=val<=hi+5e-5,(L,beta,mu,Q,factor,val,lo,hi)
  tests.append([factor,val,lo,hi])
 assert band>=c1*s/(4*math.sqrt(2))-1e-8
 mind=np.argmax(weight)
 return dict(L=L,beta=beta,mu=mu,Q=Q,step=h,grid_dim=len(X),smallest_gap=float(energy[1]),dominant_spectral_energy=float(energy[mind]),dominant_spectral_weight=float(weight[mind]),dominant_fraction=float(weight[mind]/Z),weight_band=band,weight_lower=c1*s/(4*math.sqrt(2)),weight_upper=c2*Mband*s/2,gap_over_shat=float(energy[mind]/s),band_weight_over_shat=band/s,frequency_tests=tests)
if __name__=='__main__':
 rows=[]
 for L in (32,64,128,256):
  rows.append(run(L,1.2,1.5,1));print(L,rows[-1]['gap_over_shat'],rows[-1]['band_weight_over_shat'],flush=True)
 # independent grid convergence and different charge
 rows.append(run(128,1.2,1.5,1,.12));rows.append(run(128,1.6,2.,2))
 (ROOT/'transfer.json').write_text(json.dumps(rows,indent=2)+'\n')
