"""Local Ward lifts, null-cone boost scaling and the spin-one spectral window."""
import json
from math import pi, sin
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog

from toe_20261130_fcc_scalar_cone import TIME_SQUARED, arcsine_coefficient, multiply, spatial_stencil
from toe_20261130_fcc_scalar_ward_vertex import (
    accumulate, divergence, lift_symmetric_gradient, shell_target, symmetric_matter,
)


ZERO = (0,0,0,0)


def local_ward():
    rows = []
    for order in [1,2,3]:
        spatial = spatial_stencil(order)
        kinetic = {(0,)+k:v for k,v in spatial.items()}
        for index,coefficient in [(0,-2/TIME_SQUARED),(1,1/TIME_SQUARED),(-1,1/TIME_SQUARED)]:
            accumulate(kinetic,(index,0,0,0),coefficient)
        weight = {}
        for j in range(1,order+1):
            spatial4 = {(0,)+a:b for a,b in spatial_stencil(order-j+1).items()}
            power = {ZERO:1}
            for _ in range(j-1):
                power = multiply(power,spatial4)
            factor = j*arcsine_coefficient(j)*(TIME_SQUARED/4)**(j-1)
            for step,value in power.items():
                accumulate(weight,step,value*factor)
        pair_weight = {}
        for a,c in weight.items():
            accumulate(pair_weight,a+ZERO,c/2)
            accumulate(pair_weight,tuple(-v for v in a)+a,c/2)
        target = shell_target(kinetic)
        current = symmetric_matter(lift_symmetric_gradient(target))
        assert divergence(current)==target
        # The pair multiplier commutes with divergence coefficient-wise.
        # Check symmetry without expanding the large factored product.
        assert symmetric_matter([pair_weight])==[pair_weight]
        with mp.workdps(55):
            def source_charge(rays,scale):
                result = mp.matrix([0,0,0])
                for ray in rays:
                    phase = [scale*k for k in ray]
                    analytic = [(sum(a*b for a,b in zip(k,phase)),k,mp.mpf(c.numerator)/c.denominator)
                                for k,c in spatial.items()]
                    gradient = [-sum(c*k[i]*mp.sin(z) for z,k,c in analytic) for i in range(3)]
                    a = sum(mp.mpf(c.numerator)/c.denominator*mp.cos(
                        sum(k*v for k,v in zip(step[1:],phase))) for step,c in weight.items())
                    result += mp.matrix([(v+sum(gradient))*a/2 for v in gradient])
                return result
            scales = [mp.mpf(1)/2**j for j in [5,6,7]]
            errors = []
            for h in scales:
                charge = source_charge([(2,1,0),(2,3,4)],h)
                errors.append(mp.norm(charge-mp.matrix([charge[2],charge[0],charge[1]])))
            exponents = [float(mp.log(a/b,2)) for a,b in zip(errors,errors[1:])]
            assert abs(exponents[-1]-(2*order+1))<.03
        rows.append({"order":order,"kinetic_coefficients":len(kinetic),
                     "base_vertex_coefficients":sum(map(len,current)),
                     "pair_multiplier_coefficients":len(pair_weight),
                     "max_coordinate_offset_bound":max(abs(v) for row in current for key in row for v in key)
                     + max(abs(v) for key in pair_weight for v in key),
                     "elastic_collision_charge_orders":exponents})
    return rows


def null_boost():
    center = .6
    def f(x):
        return (1-x*x)**3 if abs(x)<1 else 0.
    def dg(x):
        return (1-x*x)**2*(1-7*x*x) if abs(x)<1 else 0.
    def bracket(width,difference):
        # Both smearings transform by the multiplicative argument in F.2.
        # Change variables to the first packet to resolve arbitrarily small widths.
        k = np.exp(-difference)
        shift = center*np.expm1(-difference)/width
        lower,upper = max(-1.,(-1-shift)/k),min(1.,(1-shift)/k)
        if upper<=lower:
            return 0.
        return k*quad(lambda x:f(x)*dg(k*x+shift),lower,upper,epsabs=1e-13)[0]
    reference = bracket(.01,0.)
    results = []
    for width in [.04,.01,.0025,.000625]:
        equal = bracket(width,0.)/reference
        relative = bracket(width,.8*width/center)/reference
        fixed = bracket(width,.25)/reference
        assert abs(equal-1)<1e-13
        results.append({"width":width,"equal_boost_scaled_contact":equal,
                        "relative_boost_scaled_with_width":relative,"fixed_relative_boost":fixed})
    corner_derivative = (bracket(.000625,1e-6)-bracket(.000625,-1e-6))/(2e-6)
    # Even/odd packet pair has zero first derivative at zero in the
    # translation limit. Measure the rapidity curvature instead.
    width = .000625
    e = width/100
    curvature = (bracket(width,e)+bracket(width,-e)-2*reference)/e**2
    assert results[-1]["fixed_relative_boost"]==0 and abs(curvature*width**2)>1
    return {"controls":results,"relative_corner_derivative":corner_derivative,
            "width_squared_times_relative_rapidity_curvature":curvature*width**2}


def spin1_window():
    folder = Path(__file__).resolve().parent/"rocky_toe_replays"/"spin1_spectra_live_regge_native_winding"
    results = []
    for length in [4,6,8,10]:
        dyn = [line.split() for line in (folder/f"spin1_dyn_L{length}.txt").read_text().splitlines()]
        static = [line.split() for line in (folder/f"spin1_static_L{length}.txt").read_text().splitlines()]
        for mu,seed in [(mu,seed) for mu in [0.,.02] for seed in ['3323','8849']]:
            records = [r for r in dyn if r[2]==seed and float(r[5])==mu and float(r[6])==0.]
            beta = float(records[0][3])
            s = [r for r in static if abs(float(r[3])-beta)<1e-7
                 and float(r[5])==mu and float(r[6])==0.]
            # Vary input values independently inside two reported marginal
            # errors, only as a feasibility sensitivity analysis.
            zero_time = [float(r[12]) for r in s]
            data = [float(np.mean(zero_time)),*[float(r[12]) for r in records]]
            sigmas = [max(float(r[13]) for r in s)+float(np.ptp(zero_time))/2,
                      *[float(r[13]) for r in records]]
            assert len(records)==2 and np.isclose(float(records[1][4]),4*float(records[0][4]))
            u = np.linspace(1e-12,1.,4001)
            features = np.stack((u**0,u,u**4))
            q = 2*sin(pi/length)
            lo,hi = np.exp(-float(records[0][4])*q*np.array([2.,.5]))
            objective = ((u>=lo)&(u<=hi)).astype(float)
            energy = -np.log(u)/float(records[0][4])
            inequalities = np.vstack((features,-features,energy))
            upper = np.r_[np.array(data)+2*np.array(sigmas),-np.array(data)+2*np.array(sigmas),q*q]
            witnesses = [linprog(sign*objective,A_ub=inequalities,b_ub=upper,
                                 bounds=(0,None),method="highs") for sign in (1,-1)]
            results.append({"length":length,"electric_mu":mu,"seed":int(seed),"reported_moments":data,
                            "reported_marginal_errors":sigmas,
                            "feasible_grid_window_fractions":[float(objective@w.x/sum(w.x))
                                if w.success else None for w in witnesses],
                            "feasible_witness_speed_weight_pairs":[[[float(energy[i]/q),float(w.x[i])]
                                for i in np.flatnonzero(w.x>1e-8)] if w.success else []
                                for w in witnesses]})
    assert all(row["feasible_grid_window_fractions"][0]<1e-8 for row in results)
    return results


if __name__=="__main__":
    print(json.dumps({"status":"PASS","local_ward":local_ward(),"null_boost":null_boost(),
                      "spin1_window_feasibility":spin1_window()},indent=2))
