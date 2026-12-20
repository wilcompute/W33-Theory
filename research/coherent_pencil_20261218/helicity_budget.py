"""Test Pass 13019 against a bounded single wall transit in a conducting plasma."""
import math,json
def run():
    rows=[]
    for T in [2e5,3e5,4e5,1e6]:
        g=106.75;alpha=1/(98.4-41/(12*math.pi)*math.log(T/91.19))
        H=1.66*math.sqrt(g)*T**2/1.22e19
        sigma=70*T;kd=math.sqrt(sigma*H)
        c=alpha/math.pi
        # Amp exponent for fixed k, constant T: (c k delta_theta-k^2 tau)/sigma.
        scale=sigma/(c*kd)
        rho=math.pi**2*g*T**4/30
        def needed(N,duration):
            u=min(1.,math.sqrt(N/duration))
            return scale*(N/u+u*duration)
        speed=needed(1,1)*H
        assert math.isclose(speed,2*kd/c)
        rows.append(dict(T=T,one_turn_amp_upper=2*math.pi/scale,excursion_lower_1=scale,
                         one_Hubble_1=needed(1,1),one_Hubble_10=needed(10,1),speed=speed,
                         energy_bound_10=math.sqrt(2*rho)/(needed(10,1)*H)))
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))