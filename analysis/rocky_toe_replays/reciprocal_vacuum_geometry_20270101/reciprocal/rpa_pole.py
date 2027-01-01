"""Retarded transverse Gaussian/RPA poles of free pi-flux Dirac carrier
plus the derived square-ring heavy Cayley stiffness.
Not a nonperturbative compact dynamical gauge result.
"""
from pathlib import Path
import json,math
import numpy as np
from scipy.optimize import brentq
from fractions import Fraction

K4=float(2*abs(Fraction(-528,343))/28**3)

def spectrum(L,q):
    full=-np.pi+(np.arange(L)+.5)*2*np.pi/L
    half=-np.pi/2+(np.arange(L//2)+.5)*2*np.pi/L
    cx=np.cos(half)[:,None];cy=np.cos(half)[None,:];sx=np.sin(half)[:,None]
    xy2=cx*cx+cy*cy
    norm=L*(L//2)**2*4
    ds=[];ws=[];static=0.
    for kz in full:
        cz=np.cos(kz);cz2=np.cos(kz+q)
        r=np.sqrt(xy2+cz*cz);r2=np.sqrt(xy2+cz2*cz2)
        d=2*(r+r2)
        wx=4*sx*sx*(1-(cx*cx-cy*cy-cz*cz2)/(r*r2))
        wx=np.maximum(wx,0)
        w=2*wx/d/norm
        base=2*4*sx*sx*(2-2*cx*cx/(r*r))/(4*r)/norm
        static+=float(np.sum(base-w))
        ds.append(d.ravel());ws.append(w.ravel())
    return np.concatenate(ds)**2,np.concatenate(ws),static

def poles(L,q):
    d2,w,static=spectrum(L,q)
    # Infinite-volume PH threshold conservative analytic bound; never rely on
    # finite-grid accidental gaps. 2 sin q <= 2(|cos z|+|cos(z+q)|) <= delta.
    ph=2*math.sin(q);assert np.min(d2)>=ph*ph-1e-12
    k=2*math.sin(q/2)
    rows=[]
    for kappa in (.02,.2,2.,10.):
        I0=1/(2*kappa)
        # q=0 lattice twist curvature removed as in pi_flux.py.
        top=K4*k*k+static
        def f(z):return top-I0*z-float(np.sum(w*z/(d2-z)))
        if f(ph*ph*(1-1e-6))>=0:
            rows.append(dict(kappa=kappa,below_threshold_pole=False));continue
        z=brentq(f,0,ph*ph*(1-1e-6),xtol=1e-15)
        derivative=-I0-float(np.sum(w*d2/(d2-z)**2))
        assert derivative<0 and abs(f(z))<1e-10
        root=math.sqrt(z)
        rows.append(dict(kappa=kappa,below_threshold_pole=True,omega=root,omega_over_q=root/q,
                         fraction_of_Dirac_speed=root/(2*q),pole_weight_in_omega_squared=-1/derivative,
                         inverse_kernel_residual=abs(f(z))))
    return dict(L=L,q=q,continuum_threshold_lower=ph,finite_grid_threshold=float(np.sqrt(np.min(d2))),
                subtracted_static=static,rows=rows)

def main():
    controls=[poles(192,q)for q in (math.pi/8,math.pi/16,math.pi/32,math.pi/48)]
    out=dict(t=1,derived_heavy_stiffness=K4,controls=controls,
       scope='Gaussian/RPA finite-grid bubble with subtracted twist curvature; neither genuine interacting compact phase nor nonperturbative pole claim')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('last',controls[-1])
if __name__=='__main__':main()
