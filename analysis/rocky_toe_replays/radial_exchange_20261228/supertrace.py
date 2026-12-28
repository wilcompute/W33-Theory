"""Matched principal lattice regulator. Contacts are separate assumptions."""
import json
from scipy.integrate import quad
from scipy.special import ive
import numpy as np


def integrals(mass2):
    def shell(t):
        z=ive(0,2*t)
        m=2*(1-ive(1,2*t)/z)
        return z**4*np.exp(-mass2*t),2*t*m
    def integrate(kind):
        return quad(lambda t:shell(t)[0]*(1 if kind==0 else (4*shell(t)[1]-3)),0,np.inf,
                    epsabs=1e-10,limit=200)[0]
    I,J=integrate(0),integrate(1)
    first=quad(lambda t:t*shell(t)[0],0,np.inf,limit=200)[0] if mass2 else 0
    assert abs(J+I+2*mass2*first)<1.e-8
    return I,J


def spectrum(ch,v,xi=0.):
    # (signed a0, signed tr E) for Laplace-type kinetic operator -D²+E
    # Weyl: minus two components at R/4. Vector plus ghosts: 2, R.
    a0=2*ch+2*v-2*(ch+v)
    e=2*xi*ch+v-.5*(v+ch)
    a1=a0/6-e
    assert a0==0
    return dict(chiral=ch,vector=v,xi=xi,a0=a0,a1=a1,
                shear=-e*I/2,volume=e*J/2,volume_normalized=e*I/2)


if __name__=='__main__':
    I,J=integrals(0.)
    out={}
    for label,c,v in [('E6_three_27',81,78),('E7_three_56_control',168,133),
                      ('E7_light_LR_scenario',3*(16+10+1)+8,15)]:
        out[label]=[spectrum(c,v,xi) for xi in (0.,1/6)]
    out['contact_ratios']={str(z):j/i for z in (0,.001,.01,.1,1.)
                           for i,j in [integrals(z)]}
    print(json.dumps(out,indent=2))
