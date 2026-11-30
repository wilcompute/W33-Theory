"""Recheck the coupled ALP distance test with DESI DR2 and a radiation-era solve."""
import json
from pathlib import Path

import camb
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import brentq, root

from toe_20261119_physics_full_covariance_uv_operational import _source_bao


ROOT = Path(__file__).resolve().parents[1]
C_OVER_H100 = 299792.458/100
OMEGA_B = .02237
OMEGA_C = .1200
H_FID = .674


def score_frozen_predictions(z, data, kinds, precision):
    old_redshifts = [.295,.510,.510,.706,.706,.934,.934,1.321,1.321,1.484,1.484,2.330,2.330]
    old_types = ["DV","DM","DH","DM","DH","DM","DH","DM","DH","DM","DH","DM","DH"]
    old_data = np.array([7.942,13.588,21.863,17.351,19.455,21.576,17.641,27.601,14.176,
                         30.512,12.817,38.988,8.632])
    old_errors = np.array([.075,.167,.425,.177,.330,.152,.193,.318,.221,.760,.516,.531,.101])
    old_order = list(zip(old_redshifts,old_types))
    permutation = [old_order.index((redshift,kind[:2])) for redshift,kind in zip(z,kinds)]
    frozen = json.loads((ROOT/"data/explore_pass12744_round.json").read_text(encoding="utf8"))
    result = []
    for entry in frozen["cmb_anchored_bao"]["rows"]:
        if "pulls" not in entry:
            continue
        prediction = (old_data+old_errors*np.asarray(entry["pulls"]))[permutation]
        delta = prediction-data
        result.append({**{k:entry[k] for k in ("model","lam","beta","f","h","Om")},
                       "old_chi2":entry["chi2"],"chi2":float(delta@cho_solve(precision,delta))})
    return result


def setup_camb():
    model = camb.set_params(H0=100*H_FID,ombh2=OMEGA_B,omch2=OMEGA_C,mnu=.06,omk=0,
                            tau=.054,As=2.1e-9,ns=.965)
    background = camb.get_background(model)
    points = np.linspace(-24,0,1201)
    scale = np.exp(points)
    factor = C_OVER_H100**2/3
    dens = background.get_background_densities(scale,["photon","neutrino","nu"])
    comoving_radiation = factor*(dens["photon"]+dens["neutrino"]+dens["nu"])
    ratio_spline = CubicSpline(points,np.log(comoving_radiation))
    derivative = ratio_spline.derivative()
    photon = factor*dens["photon"][-1]
    omega_nu = factor*dens["nu"][-1]
    derived = background.get_derived_params()

    def radiation(N):
        value = np.exp(ratio_spline(N)-4*N)
        return value,value*(derivative(N)-4)

    return derived,radiation,photon,omega_nu


def integrate(lam,beta,f,bare_cdm,vacuum,radiation,photon,start):
    def terms(N,phi,speed):
        dilution = np.exp(-3*N)
        coupled = f*bare_cdm*dilution*np.exp(beta*phi)
        matter = (OMEGA_B+(1-f)*bare_cdm)*dilution+coupled
        rel,rel_prime = radiation(N)
        potential = vacuum*np.exp(-lam*phi)
        H2 = (matter+rel+potential)/(1-speed**2/6)
        return H2,matter,coupled,potential,rel_prime

    def rhs(N,state):
        phi,speed = state[:2]
        H2,matter,coupled,potential,rel_prime = terms(N,phi,speed)
        dlogH = -1.5*(matter-rel_prime/3)/H2-speed**2/2
        distance = C_OVER_H100*np.exp(-N)/np.sqrt(H2)
        sound = distance/np.sqrt(3*(1+3*OMEGA_B*np.exp(N)/(4*photon)))
        return [speed,-(3+dlogH)*speed+3*(lam*potential-beta*coupled)/H2,distance,sound]

    early_a = np.exp(start)
    early_radiation = radiation(start)[0]*early_a**4
    sound_tail = C_OVER_H100*early_a/np.sqrt(3*early_radiation)
    sol = solve_ivp(rhs,(start,0),(0,0,0,sound_tail),rtol=2e-9,atol=2e-11,dense_output=True)
    assert sol.success
    return sol.sol,terms


def solve_grid(z,data,kinds,precision,camb_data):
    derived,radiation,photon,omega_nu = camb_data
    Nstar = -np.log1p(derived["zstar"])
    Ndrag = -np.log1p(derived["zdrag"])
    theta_target = derived["thetastar"]/100
    vacuum_fid = H_FID**2-OMEGA_B-OMEGA_C-radiation(0)[0]
    regular_start = -19.0
    base,base_terms = integrate(0,0,0,OMEGA_C,vacuum_fid,radiation,photon,regular_start)
    raw_rstar,raw_rdrag = base(Nstar)[3],base(Ndrag)[3]
    base_distance = base(0)[2]-base(Nstar)[2]
    assert abs(raw_rstar/derived["rstar"]-1)<2e-4
    assert abs(raw_rdrag/derived["rdrag"]-1)<2e-4
    assert abs(base_distance/(1000*derived["DAstar"])-1)<2e-5

    def fit(lam,beta,f,start=regular_start,match_last_scattering=False):
        def compute(vacuum,bare):
            sol,terms = integrate(lam,beta,f,bare,vacuum,radiation,photon,start)
            at_star = sol(Nstar)
            rstar = derived["rstar"]*at_star[3]/raw_rstar
            theta = rstar/(sol(0)[2]-at_star[2])
            cdm_at_star = bare*(1-f+f*np.exp(beta*at_star[0]))
            return sol,terms,theta,cdm_at_star

        if match_last_scattering:
            def residual(parameters):
                _,_,theta,at_star = compute(*np.exp(parameters))
                return [theta/theta_target-1,at_star/OMEGA_C-1]
            fit_result = root(residual,np.log([vacuum_fid,OMEGA_C]),tol=1e-9)
            assert max(abs(fit_result.fun))<1e-8
            vacuum,bare = np.exp(fit_result.x)
        else:
            bare = OMEGA_C
            residual = lambda v:compute(v,bare)[2]-theta_target
            low,high = 1e-5,4.
            signs = [residual(low),residual(high)]
            if signs[0]*signs[1]>0:
                return {"lam":lam,"beta":beta,"f_early_cdm":f,"theta_root_bracket":[low,high],
                        "theta_residual_at_bracket":signs}
            vacuum = brentq(residual,low,high,xtol=1e-10)
        sol,terms,theta,at_star = compute(vacuum,bare)
        rdrag = derived["rdrag"]*sol(Ndrag)[3]/raw_rdrag
        phi,speed,dist,_ = sol(-np.log1p(z))
        radial = C_OVER_H100/np.sqrt(terms(-np.log1p(z),phi,speed)[0])/rdrag
        transverse = (sol(0)[2]-dist)/rdrag
        volume = np.cbrt(z*transverse**2*radial)
        prediction = np.select([kinds=="DH_over_rs",kinds=="DM_over_rs",kinds=="DV_over_rs"],
                               [radial,transverse,volume],default=np.nan)
        assert np.all(np.isfinite(prediction))
        residuals = prediction-data
        phi0,speed0 = sol(0)[:2]
        H2,matter,coupled,*_ = terms(0,phi0,speed0)
        return {"lam":lam,"beta":beta,"f_early_cdm":f,"start_log_a":start,
                "h":float(np.sqrt(H2)),"Omega_m":float((matter+omega_nu)/H2),
                "f_today_cdm":float(coupled/(matter-OMEGA_B)),
                "theta_star_relative_residual":float(theta/theta_target-1),"r_drag_Mpc":float(rdrag),
                "omega_c_at_last_scattering":float(at_star),
                "chi2":float(residuals@cho_solve(precision,residuals)),
                "prediction_DESI_order":prediction.tolist()}

    controls = [(0.,0.,0.),(.5,0.,0.),(.9,0.,0.)]
    grid = [(l,b,f) for f in (.5,.8,1.) for b in (.04,.06,.08,.10,.12,.15) for l in (.5,.9,1.3)]
    rows = [fit(*row) for row in controls+grid]
    ordered = sorted((r for r in rows[3:] if "chi2" in r),key=lambda r:r["chi2"])
    selection = [controls[0]]+[(r["lam"],r["beta"],r["f_early_cdm"]) for r in ordered[:3]]
    matched = [fit(*row,match_last_scattering=True) for row in selection]
    starting_controls = [fit(*selection[1],start=n) for n in (-22.,-15.)]
    assert abs(rows[0]["h"]-H_FID)<5e-5
    assert max(abs(r["chi2"]-ordered[0]["chi2"]) for r in starting_controls)<.02
    return {"deep_radiation_grid":rows,"matched_last_scattering_controls":matched,
            "initial_time_controls":starting_controls,
            "CAMB_fiducial_replay":{"rstar_ratio_minus_one":float(raw_rstar/derived["rstar"]-1),
                                    "rdrag_ratio_minus_one":float(raw_rdrag/derived["rdrag"]-1),
                                    "DMstar_ratio_minus_one":float(base_distance/(1000*derived["DAstar"])-1)}}


if __name__ == "__main__":
    z,data,kinds,cov = _source_bao()
    precision = cho_factor(cov)
    report = {"status":"PASS","frozen_predictions_exact_covariance":score_frozen_predictions(z,data,kinds,precision),
              **solve_grid(z,data,kinds,precision,setup_camb())}
    print(json.dumps(report,indent=2))
