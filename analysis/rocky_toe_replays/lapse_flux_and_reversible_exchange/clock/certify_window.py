"""Rigorously extend sampled capture to a continuous 16/J readout window."""
from pathlib import Path
import json
from mpmath import iv
from certify_ring import cexp, abs2

def cert(r):
    N=r["N"];p=r["pad_each_side"];f=r["integer_envelope"]
    S=sum(a*a for a in f);R=r["ready_interval_size"]
    bound=iv.mpf(".00019")
    max_loss=[]
    for th in (iv.mpf(0),2*iv.pi/3): # Minus sector same probabilities by complex conjugation.
        qs=[(2*iv.pi*k-th)/N for k in range(N)]
        mode=[sum(fj*cexp(-q*(p+j)) for j,fj in enumerate(f)) for q in qs]
        amp=[v*cexp(-128*iv.sin(q)) for q,v in zip(qs,mode)]
        rotations=[cexp(-2*iv.sin(q)) for q in qs]
        basis=[[cexp(q*j) for q in qs] for j in range(R,N)]
        loss=[]
        for t in range(64,81):
            err=sum(abs2(sum(a*b for a,b in zip(amp,row))) for row in basis)/(S*N*N)
            assert err.b<bound
            loss.append([t,str(err)])
            amp=[a*b for a,b in zip(amp,rotations)]
        max_loss.append(loss)
    # Uniform Lipschitz bound for the norm of the outside component:
    # <= sqrt(.00019) + .5 sqrt(.01927) between integer sample times.
    # xt = 1-(worst_certified_bound+.5*energy_bound)^2.
    pmin=1-(iv.sqrt(bound)+iv.sqrt(iv.mpf('.01927'))/2)**2
    assert pmin.a>iv.mpf(".993")
    return dict(JT_window=[64,80],certified_ready_probability_gt=.993,
                sufficient_probability_lower_bound=str(pmin),sampled_sector_losses=max_loss)

if __name__=="__main__":
    rows=json.loads(Path(__file__).with_name("results.json").read_text())
    r=next(r for r in rows if (r["packet_width"],r["pad_each_side"])==(48,16))
    print(json.dumps(cert(r),indent=2))
