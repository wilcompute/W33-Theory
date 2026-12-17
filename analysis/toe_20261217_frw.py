"""Conditional false-vacuum Friedmann estimates, without bubble nucleation."""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import quad
def read(name):return json.loads(Path(__file__).with_name(name).read_text())
def run():
    lo,hi=read('toe_20261217_cooling.json')['T_bounds']
    x=read('toe_20261217_trapping.json')
    row=next(v for v in x['finite'] if v['T']==.02)
    # Use the T=0 energy offset above the all-positive configuration.
    gap=(read('toe_20261217_cw.json')['points']['opposite']['cw']-x['cw'])*row['epsilon']
    mass=np.sqrt(row['epsilon']*row['min_eig'])
    result=[]
    for g in (100,3*14+7/8*4*(3654-728+14)):
        rho=lambda t:np.pi**2/30*g*t**4
        H=lambda t:np.sqrt((rho(t)+gap)/3)
        dt=quad(lambda t:1/(t*H(t)),lo,hi)[0]
        result.append(dict(g=g,time_factor=dt,vacuum_over_radiation=gap/rho(.02),
                           equal_T=(gap/rho(1))**.25,mass_over_H_times_F_over_Mpl=mass/H(.02)))
    return dict(gap=gap,light_mass=mass,efolds=np.log(hi/lo),examples=result)
if __name__=='__main__':
    out=run()
    print(out)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
