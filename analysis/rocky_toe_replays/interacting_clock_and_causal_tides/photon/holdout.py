#!/usr/bin/env python3
"""Fresh-seed calibration of one frozen prior-model contrast."""
import argparse
from pathlib import Path
import json
import numpy as np
from scipy import stats
from scipy.optimize import brentq

P=argparse.ArgumentParser()
P.add_argument('old_loop',type=Path,help='pinned forward_link_clock_and_scale/loop')
P.add_argument('witnesses',type=Path,help='pinned joint photon witnesses.json')
P.add_argument('new',type=Path,help='folder containing raw44 and raw56')
args=P.parse_args()
ii,jj=np.triu_indices(5)
R=np.eye(5)
R[2:,1]=[-.44,-.46,-.39]
R[2:,0]=[-.0014,.009,.0028]

def load(paths):
    z=np.array([np.loadtxt(p,skiprows=1,usecols=range(2,62)).reshape(-1,4,15) for p in paths])
    m=np.zeros((*z.shape[:-1],5,5))
    m[...,ii,jj]=m[...,jj,ii]=z
    m=R@m@R.T
    return m[...,ii,jj].reshape(z.shape[0],z.shape[1],60)

def prediction(witness):
    s,f=map(np.asarray,[witness['speed'],witness['factors']])
    return (np.exp(-.45*np.arange(4)[:,None]*s)@np.einsum('kia,kia->ki',f[:,ii,:],f[:,jj,:])).ravel()

arch=load(sorted((args.old_loop/'deep').glob('L6_s*.txt')))
assert arch.shape==(4,25,60)
m=arch.mean(axis=1)
g=arch.reshape(4,5,5,60).mean(axis=2).reshape(20,60)
Sp=np.cov(g.T)/20
d=np.sqrt(np.maximum(np.diag(np.cov(m.T))/4,np.diag(Sp)))
Sp+=np.diag(d*d-np.diag(Sp))
w=json.loads(args.witnesses.read_text())['long']['models']
# Never pick support based on held-out blocks. Compare the archived 1.365 line
# to the archived wider-gap PSD matrix model >= .05 away from target.
single,gap=prediction(w['single-best']),prediction(w['wide-gap'])
delta=(gap-single)/d
Sc=Sp/d[:,None]/d[None,:]
# 50% diagonal shrinkage, frozen before evaluating new seeds.
a=np.linalg.solve(.5*Sc+.5*np.eye(60),delta)/d
a/=a@(gap-single)
offset=a@single
print('fixed model targets: single=0 wider gap=1')
print('training robust nominal SE', float(np.sqrt(a@Sp@a)), 'max diag SE',float(np.linalg.norm(a*d)))
print('top coefficients (index, a*SE)',[(int(k),float(a[k]*d[k])) for k in np.argsort(abs(a*d))[-8:][::-1]])
print('archival comparator, descriptive only',float(a@arch.mean((0,1))-offset))
actual={}
for tail in [44,56]:
    paths=sorted((args.new/f'raw{tail}').glob('*.log'))
    if len(paths)<4: continue
    X=load(paths)
    chain=(X.mean(1)@a-offset)
    n=len(chain)
    assert n>=4
    actual[tail]=chain
    mu,sd=chain.mean(),chain.std(ddof=1)
    interval=stats.t.interval(.95,n-1,loc=mu,scale=sd/np.sqrt(n))
    hot=np.array([int(p.stem)%2==0 for p in paths])
    print('tail',tail,'shape',X.shape,'chain values',np.round(chain,5).tolist())
    print('contrast',mu,'chain sd',sd,'SE',sd/np.sqrt(n),'95% approximate t CI',interval,'hot/cold',chain[hot].mean(),chain[~hot].mean())
    for target in [0.,1.]:
        p=stats.ttest_1samp(chain,target).pvalue
        print('fixed model target',target,'two-sided t P',p,'signs',int(np.sum(chain>target)),int(np.sum(chain<target)))
    def required(effect):
        for count in range(3,5000):
            crit=stats.t.ppf(.975,count-1)
            ncp=effect*np.sqrt(count)/sd
            power=stats.nct.sf(crit,count-1,ncp)+stats.nct.cdf(-crit,count-1,ncp)
            if power>=.80: return count
        return None
    print('plug-in 80% power chain counts for contrast separations 1, .25, .10', [required(g) for g in [1.,.25,.10]])
    A=X@a-offset
    paired=A[:,6:].mean(1)-A[:,:6].mean(1)
    split=stats.t.interval(.95,n-1,loc=paired.mean(),scale=paired.std(ddof=1)/np.sqrt(n))
    print('late-half minus early-half contrast',paired.mean(),'paired t CI',split)
    if np.sum(hot)>1 and np.sum(~hot)>1:
        print('hot minus cold contrast',chain[hot].mean()-chain[~hot].mean(), 'Welch t',stats.ttest_ind(chain[hot],chain[~hot],equal_var=False))
    # Nonparametric exclusion is not claimed: sign test needs continuous
    # symmetry for testing mean via median, t interval needs near-normal chains.
    # This interval is limited to the nominated four entries and probes the
    # whole one-frequency family, not just the two frozen vectors.
    indices=[(t*15+np.flatnonzero((ii==i)&(jj==j))[0]) for t,i,j in [(0,0,0),(0,1,1),(0,1,4),(3,1,4)]]
    Y=X.mean(1)
    y=Y[:,indices].mean(0)
    e=Y[:,indices].std(0,ddof=1)/np.sqrt(n)
    k=stats.t.ppf(1-.05/(2*4),n-1)
    lo,hi=y-k*e,y+k*e
    vf=np.sqrt(max(0.,lo[1])/hi[0]) if hi[0]>0 else 0.
    # In both measured examples this applies to a positive final BG lower
    # limit. A signed entry otherwise cannot be turned into this monotone bound.
    cap=max(hi[2],hi[2]*np.exp(-1.35*vf))
    if hi[2]>0: cap=hi[2]*np.exp(-1.35*vf)
    reject=bool(lo[3]>cap)
    # Earliest-lag electric commutator moment, an all-measures one-sided screen:
    # exact no-gap support implies integral (v-a)(v-b) dM_EE >= 0.
    for av,bv in [(1.10,1.70),(1.15,1.65)]:
        einds=[int(np.flatnonzero((ii==i)&(jj==j))[0]) for i,j in [(0,0),(0,1),(1,1)]]
        gap_screen=Y[:,einds]@np.array([av*bv,-(av+bv),1.])
        est=gap_screen.mean()
        er=gap_screen.std(ddof=1)/np.sqrt(n)
        bound=est+stats.t.ppf(.95,n-1)*er
        h=(bv-av)**2/4
        def upper(r,alpha):
            Xr=gap_screen+r*h*Y[:,einds[0]]
            return Xr.mean()+stats.t.ppf(1-alpha,n-1)*Xr.std(ddof=1)/np.sqrt(n)
        def fraction(alpha):
            if upper(0.,alpha)>=0: return 0.
            if upper(1.,alpha)<0: return 1.
            return brentq(lambda r:upper(r,alpha),0.,1.)
        print('electric all-measures gap screen',av,bv,'estimate',est,'SE',er,
              'one-sided 95% upper (unadjusted)',bound,'p',stats.ttest_1samp(gap_screen,0.,alternative='less').pvalue,
              'electric band fraction lower bounds (unadjusted, four-screen adjusted)',fraction(.05),fraction(.0125))
    print('four-entry family screen 95% approximate Bonferroni',k,'earliest EE BB BG latest BG centers',y,'SE',e,'late BG lower',lo[3],'single line feasible upper',cap,'reject',reject)
if len(actual)==2:
    print('tail difference 56-44',actual[56].mean()-actual[44].mean(),'Welch t',stats.ttest_ind(actual[56],actual[44],equal_var=False))
