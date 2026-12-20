"""Pass 13020 scales with a finite pulse, matter-like expansion and a hard diffusion control."""
from pulse_helicity import number
from scipy.integrate import quad
from scipy.optimize import brentq
import numpy as np,json

def run():
    TR=3e5;Mp=2.435e18
    H=np.sqrt(np.pi**2*106.75/90)*TR**2/Mp
    kd=np.sqrt(70*TR*H)
    def calc(m):
        need=4*4.62e-7*Mp**2/(TR*m)
        cut=min(60.,kd/(m*(H/m)**(2/3)))
        def moment(b,upper,p=2):
            return quad(lambda x:x**p*(number(x,b)+(-1)**(p+1)*number(x,-b))/(2*np.pi**2),0,upper,epsrel=1e-8)[0]
        b=brentq(lambda b:np.log(moment(b,cut)/need),3,100)
        return dict(m=m,cut=cut,turns=45*b,retained=need/moment(b,60),fraction=moment(b,60,3)*m*m/(3*Mp**2))
    rows=[calc(m) for m in [1e5,1e7,1e9,1e13]]
    limit=10**brentq(lambda z:np.log(calc(10**z)['fraction']),9,13)
    assert rows[-1]['fraction']>1
    return dict(rows=rows,energy_limit=limit)
if __name__=='__main__':print(json.dumps(run(),indent=2))