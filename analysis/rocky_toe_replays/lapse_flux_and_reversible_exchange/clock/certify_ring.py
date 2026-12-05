"""Interval enclosure of the finite uniform-ring receiver at one winding."""
import json
from pathlib import Path
from mpmath import iv
iv.dps=35

def cexp(q):return iv.mpc(iv.cos(q),iv.sin(q))
def abs2(z):return z.real**2+z.imag**2
def cert(r):
    N=r["N"];p=r["pad_each_side"];f=r["integer_envelope"]
    S=sum(a*a for a in f);R=r["ready_interval_size"]
    allsect=[]
    for th in (iv.mpf(0),2*iv.pi/3,-2*iv.pi/3):
        qs=[(2*iv.pi*k-th)/N for k in range(N)]
        mode=[sum(fj*cexp(-q*(p+j)) for j,fj in enumerate(f)) for q in qs]
        phases=[cexp(-N*iv.sin(q)) for q in qs]
        amp=[a*b for a,b in zip(mode,phases)]
        z=sum(abs2(a)*phase for a,phase in zip(mode,phases))*cexp(-th)/(S*N)
        success=sum(abs2(sum(a*cexp(q*j) for a,q in zip(amp,qs))) for j in range(R))/(S*N*N)
        energy_sq=sum(abs2(a)*(2*iv.sin(q))**2 for q,a in zip(qs,mode))/(S*N)
        err=2*(1-z.real)
        assert success.a>iv.mpf(".99996")
        assert abs2(z).a>iv.mpf(".99907")
        assert err.b<iv.mpf(".000926")
        assert energy_sq.b<iv.mpf(".01927")
        allsect.append(dict(ready_probability=str(success),joint_error_squared=str(err),
                            exact_packet_overlap_squared=str(abs2(z)),input_energy_squared_per_J2=str(energy_sq)))
    return dict(N=N,JT=N/2,ready_range=[0,R],packet_range=[p,p+len(f)],sectors=allsect,
                thresholds=dict(ready_probability_gt=.99996,packet_overlap_gt=.99907,
                                joint_error_squared_lt=.000926,energy_squared_lt=.01927))
if __name__=="__main__":
    rows=json.loads(Path(__file__).with_name("results.json").read_text())
    r=next(r for r in rows if (r["packet_width"],r["pad_each_side"])==(48,16))
    print(json.dumps(cert(r),indent=2))
