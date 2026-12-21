"""Distinguish exchange delay, a static energetic interaction, and metric clock assumptions."""
import json
from pathlib import Path
from fractions import Fraction
from collections import Counter
from intrinsic_schedule import cycles,step

def main():
    periods=Counter()
    for orbit in cycles():
        sites=[step(tuple(map(int,x)))[0][0] for x in orbit]
        repeats=sum(i==j for i,j in zip(sites,sites[1:]+sites[:1]))
        periods[len(sites),repeats]+=1
    assert periods=={(72,24):18,(72,30):12}
    # Toy obstruction A: one unit per cycle. B: one per repeated address.
    def eta(x,y):return str(Fraction(2*abs(x-y),x+y))
    cert=json.loads(Path(__file__).with_name('crystal_field.json').read_text())
    G0=cert['G0']
    sample=[]
    for r,G,force,ratio,corr in cert['r_G_secant_ratio_correction']:
        u=3*G/72
        sample.append(dict(r=r,one_unit_delay=u,forward_fraction=1/(1+u),
           signed_rate=(1-u)/(1+u),optical_index_if_schwarzschild=(1+u)**3/(1-u)))
    # If q_i=2 m_i c^2 is a *linear* source, integrating out u gives
    # -q_i q_j G_ij/K. For an exponential or rational energy, source dressing matters.
    dress=[]
    for units in [1,2,4,8,16,32]:
        bare=units*3*G0/72
        # E_i=m_i c^2 (1-u)/(1+u); u_self=bare/(1+u_self)^2.
        lo,hi=0,bare
        for _ in range(80):
            t=(lo+hi)/2
            if t*(1+t)**2<bare:lo=t
            else:hi=t
        s=(lo+hi)/2
        q=1/(1+s)**2
        # self energy includes K u^2/(2 G0)
        mass=(1-s)/(1+s)+s*s/bare
        dress.append([units,s,q,mass,q/mass])
    print(json.dumps(dict(histories={str(k):v for k,v in periods.items()},
        equal_bare_mass_eta_cycle=eta(1,1),equal_bare_mass_eta_repeat=eta(24,30),
        rates=sample,dressing=dress,
        eta_dressed_1_2=2*abs(dress[0][-1]-dress[1][-1])/(dress[0][-1]+dress[1][-1]))))
if __name__=='__main__':main()
