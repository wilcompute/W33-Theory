"""Independent analytic cross-track audit of mesogenesis evidence and detector reach.
Does not change the parallel ledger. Exact truncated-uniform CDF (floating log endpoints)."""
import math,json
from itertools import product
from pathlib import Path
def cdf(x):
 # log10(BRneed/1.3e-8)=U(0,3)+U(0,1)+U(log10(60/17),1)
 off=math.log10(60/17);w=[3.,1.,1.-off];y=x-off
 r=sum((-1)**sum(b)*max(0,y-sum(a*t for a,t in zip(b,w)))**3 for b in product((0,1),repeat=3))/(6*math.prod(w))
 return min(1.,max(0.,r))
def run(root):
 old=json.loads((root/'data/toe_pass12910_round.json').read_text())
 belle=json.loads((root/'data/toe_pass12911_round.json').read_text())['belle2']
 led=json.loads((root/'data/toe_ledger.json').read_text());odds=led['odds_A_Bprime'];pa=odds/(1+odds)
 h=lambda q: -sum(z*math.log2(z) for z in (q,1-q) if z>0)
 info=lambda s: h((1-pa)*s)-(1-pa)*h(s)
 u=lambda r:math.log10(r/1.3e-8)
 cov=lambda reach,cap:max(0.,1-cdf(u(reach))/cdf(u(cap)))
 rows=[]
 for cap in (1e-5,1e-4):
  p=cdf(u(cap))/(math.log10(cap)+9);f=p/.1
  mc=old['baryogenesis']['Bprime'][str(cap)]['density']
  assert abs(p-mc)<.002
  rows.append(dict(cap=cap,conditional_density=p,monte_carlo_density=mc,conditional_factor=f,
   factor_using_original_log_prior_1e_9_to_1e_4=cdf(u(cap))/5/.1))
 checks=[]
 for k,v in belle.items():
  a=cov(v['reach'],1e-5)
  assert abs(a-v['coverage'])<.002
  checks.append(dict(scenario=k,reach=v['reach'],analytic_coverage=a,Monte_Carlo=v['coverage']))
 # Original reach base / (2g) assumes g relative to same definition
 # of total BR. If baseline limit is exclusive, BR_excl=f_excl BR_total,
 # summed efficiency relative to baseline <=1 when f_sum<=1 and equal
 # per-decay efficiency. Do not convert inclusive gains to total BR
 # without f_excl and backgrounds. Show idealized f_sum scenarios.
 scenarios=[]
 for L,p,frac in product((10,50),(.5,1),(1.,.5,.2)):
  b=3e-5*(.711/L)**p/2/frac
  for cap in (1e-5,1e-4):
   c=cov(b,cap)
   scenarios.append(dict(luminosity=L,background_exponent=p,visible_fraction=frac,BR_cap=cap,BR_total_reach=b,
    coverage=c,information_bits=info(c),null_odds_multiplier=1/(1-c) if c<1 else None))
 # posterior mass weighting sensitivity: small-angle uniform theta only,
 # illustrative (not valid near hilltop); not a replacement for A's model.
 a=json.loads((root/'data/toe_pass12914_round.json').read_text())['A_axion_by_Mt']
 tilt=[]
 for k,v in a.items():
  if k=='equal mixture':continue
  s=(math.log(v['p84'])-math.log(v['p16']))/2
  tilt.append(dict(source=k,unweighted_median=v['median'],log_sigma=s,illustrative_tilted_median=v['median']*math.exp((7/12)*s*s)))
 return dict(density_checks=rows,coverage_checks=checks,conditional_detector_scenarios=scenarios,illustrative_axion_mass_tilt=tilt,
 scope='analytic reproduction under prior assumptions; detector scenario conditional on equal per-decay efficiencies and assumed background scaling; no new Belle II detector study or posterior for A')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2))
