"""Finite polarization record cutoff with certified finite-volume density ratio."""
import math,json
from pathlib import Path
P=Path(__file__).parent

def rel_tail(mu,R):
 min_theta=math.sqrt(2*math.pi/mu)*math.exp(-math.pi**2/(2*mu))
 tail=2*math.exp(-mu*(R+1)**2/2)/(1-math.exp(-mu*(2*R+3)/2))
 return tail/min_theta

def need(mu,N,eta):
 for R in range(1,100):
  e=rel_tail(mu,R)
  if e>=1:continue
  logratio=N*(math.log1p(e)-math.log1p(-e))
  if logratio<=math.log1p(eta):return dict(mu=mu,plaquettes=N,target=eta,cutoff=R,local_dimension=2*R+1,epsilon_local=e,global_relative_density_bound=math.expm1(logratio))
 raise RuntimeError
if __name__=='__main__':
 out=[]
 for mu in (.5,1.2,1.5,2.):
  for L in (4,16,64,256,1024):
   out.append(need(mu,6*L**4,.01))
 # local F branch tail via subGaussian beta^-1, union finite-volume.
 out2=[]
 for beta in (1.,1.2,2.):
  for L in (4,16,64,256,1024):
   N=6*L**4;fmax=math.sqrt(2*math.log(2*N/.01)/beta)
   out2.append(dict(beta=beta,L=L,plaquettes=N,F_bound=fmax,probability_union_bound=2*N*math.exp(-beta*fmax*fmax/2)))
 d=dict(polarization_cutoff=out,magnetic_lift_tail=out2)
 print(json.dumps(d,indent=2));(P/'cutoff.json').write_text(json.dumps(d,indent=2)+'\n')
