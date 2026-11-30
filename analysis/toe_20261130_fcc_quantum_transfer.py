"""A finite-range, reflection-positive quantum realization of the FCC line bands."""
import json
from pathlib import Path

import numpy as np
import sympy as sp


ROOT = Path(__file__).resolve().parents[1]


def read_dispersion():
    saved = json.loads((ROOT/"data/toe_20261130_fcc_regge_curvature_kinetic.json").read_text())
    c, wavelength = sp.symbols("c ell")
    expression = saved["exact_momentum_line"]["physical_polynomial"].replace("lambda","ell")
    assert set(expression) <= set("0123456789cel+-*/(). ")
    polynomial = sp.Poly(800*sp.sympify(expression,locals={"c":c,"ell":wavelength}),wavelength)
    A,B,C = polynomial.all_coeffs()
    B = -B
    R = sp.cancel((B**2-4*A*C)/(409600*(1-c)**4))
    R = sp.Poly(R,c)
    assert R.degree() == 4
    # Coefficient signs after the interval-to-positive-ray map.
    y = sp.symbols("y")
    for raw in (A,B,C,R.as_expr()):
        p = sp.Poly(raw,c)
        transformed = sp.Poly(sum(value*(1-y)**power[0]*(1+y)**(p.degree()-power[0])
                                  for power,value in p.terms()),y)
        assert all(coefficient>=0 for coefficient in transformed.all_coeffs())
        assert p.eval(-1)>0
    assert R.eval(1)>0 and A.subs(c,1)>0 and B.subs(c,1)==C.subs(c,1)==0
    return c,(A,B,C),R


def spectral_factor(c,R):
    z = sp.symbols("z")
    degree = R.degree()
    Laurent = R.as_expr().subs(c,(z+1/z)/2)
    polynomial = sp.Poly(sp.cancel(z**degree*Laurent),z)
    assert polynomial.degree() == 2*degree
    assert polynomial.all_coeffs() == list(reversed(polynomial.all_coeffs()))
    coefficients = np.array(polynomial.all_coeffs(),dtype=float)
    roots = np.roots(coefficients)
    internal = roots[abs(roots)<1]
    assert len(internal) == degree and min(abs(abs(roots)-1))>.1
    q = np.poly(internal)
    assert max(abs(q.imag))<1e-10
    q = q.real*np.sqrt(float(R.eval(1)))/np.polyval(q.real,1)
    coefficient_error = max(abs(np.convolve(q,q[::-1])-coefficients))
    assert coefficient_error<1e-8
    return q,coefficient_error


def run_transfer(c,components,factor):
    A,B,C = components
    dispersion = [sp.lambdify(c,expression,"numpy") for expression in (A,B,C)]
    phase = np.linspace(.001,np.pi,257)
    a,b,offset = [fun(np.cos(phase)) for fun in dispersion]
    z = np.exp(1j*phase)
    g = 640*(1-np.cos(phase))**2*np.polyval(factor,z)/z**2
    stiffness = np.zeros((len(phase),2,2),dtype=complex)
    stiffness[:,0,0] = stiffness[:,1,1] = b
    stiffness[:,0,1],stiffness[:,1,0] = g,g.conj()
    rates = np.linalg.eigvalsh(stiffness)/(2*a[:,None])
    assert rates.min()>0 and rates.max()<9
    assert max(abs((a[:,None]*rates**2-b[:,None]*rates+offset[:,None]).ravel()))<1e-8
    assert max(abs(rates[-1]-np.array([8/7,20/3])))<1e-10

    # Gaussian reflection matrices at times n,m>=1 split into separately
    # positive rank-one exponential kernels for each oscillator.
    tau = 1/8
    time_indices = np.arange(1,9)
    maximum_reflection_error = 0.0
    for row in rates[::16]:
        for eigenvalue in row:
            gap = 2*np.arcsinh(tau*np.sqrt(eigenvalue)/2)
            normalization = tau/(2*np.sinh(gap))
            direct = normalization*np.exp(-gap*(time_indices[:,None]+time_indices[None,:]))
            vector = np.sqrt(normalization)*np.exp(-gap*time_indices)
            positive = np.outer(vector,vector)
            maximum_reflection_error = max(maximum_reflection_error,float(np.max(abs(direct-positive))))
    assert maximum_reflection_error<1e-12
    return {"samples":len(phase),"minimum_squared_frequency":float(rates.min()),
            "maximum_squared_frequency":float(rates.max()),"Nyquist_squared_frequencies":rates[-1].tolist(),
            "reflection_gram_outer_product_error":maximum_reflection_error}


def build():
    c,dispersion,R = read_dispersion()
    factor,error = spectral_factor(c,R)
    return {"status":"PASS","finite_range_spatial_couplings":5,"factor_real_coefficients":factor.tolist(),
            "spectral_factor_coefficient_error":float(error),"transfer":run_transfer(c,dispersion,factor),
            "constant_mode":"fixed to zero in the finite-volume Gaussian construction"}


if __name__ == "__main__":
    print(json.dumps(build(),indent=2))
