"""Smooth exact FCC cone, common Hodge action and a cubic scalar Ward lift."""
from functools import lru_cache
from itertools import product
import json

import numpy as np
from scipy.linalg import null_space
from scipy.special import expit

from toe_20261130_fcc_lorentzian_regge import STEPS, STEP_INDEX
from toe_20261130_fcc_maxwell_cone import curl_matrix, exterior_square
from toe_20261130_fcc_scalar_cone import BONDS, TIME_SQUARED
from toe_20261130_fcc_scalar_ward_vertex import stencil_and_bare_vertex
from toe_20261130_fcc_shared_graviton_cone import numerics


U = float(TIME_SQUARED)
B = np.array(BONDS)
G = np.eye(3)+np.ones((3,3))
D = np.eye(4,dtype=int)
EDGE_ARRAY = np.array(STEPS)
LOW,HIGH = 1.,2.4


def bond_energy(angle):
    phi = (np.asarray(angle)+np.pi)%(2*np.pi)-np.pi
    x = np.abs(phi)
    s = (x-LOW)/(HIGH-LOW)
    cutoff = np.where(s <= 0,1.,0.)
    slope, curvature = np.zeros_like(s),np.zeros_like(s)
    active = (s > 0) & (s < 1)
    t = s[active]
    z = 1/(1-t)-1/t
    zm = (1/(1-t)**2+1/t**2)/(HIGH-LOW)
    zmm = (2/(1-t)**3-2/t**3)/(HIGH-LOW)**2
    c = expit(-z)
    d = expit(z)*c
    cutoff[active] = c
    slope[active] = -d*zm
    curvature[active] = d*((1-2*c)*zm**2-zmm)
    lattice = 4*np.sin(x/2)**2
    diff = x*x-lattice
    diff1 = 2*x-2*np.sin(x)
    f = lattice+cutoff*diff
    f1 = 2*np.sin(x)+slope*diff+cutoff*diff1
    f2 = 2*np.cos(x)+curvature*diff+2*slope*diff1+cutoff*(2-2*np.cos(x))
    return f,np.sign(phi)*f1,f2


def spatial_jet(p):
    f,f1,f2 = bond_energy(B@p)
    q = np.sum(f)/4
    q1 = f1@B/4
    q2 = (B.T*f2)@B/4
    v = np.sqrt(U*q)
    s = 4*np.sin(v/2)**2
    first = np.sinc(v/np.pi)
    second = U*(v*np.cos(v)-np.sin(v))/(2*v**3) if v>1e-3 else U*(-1/6+v*v/60)
    return s/U, first*q1, first*q2+second*np.outer(q1,q1)


def hodge_at(p,order=None):
    angles = B@p
    values,_,_ = bond_energy(angles)
    denom = 4*np.sin(angles/2)**2
    weights = np.divide(values,denom,out=np.ones_like(values),where=denom>1e-25)
    q = sum(values)/4
    scale = np.sinc(np.sqrt(U*q)/(2*np.pi))**2
    bare = scale*(B.T*weights)@B/4
    phase = np.exp(1j*p)
    return bare*(1+np.outer(phase,phase.conj()))/2


def scalar_and_multiplier(p):
    spatial,dspatial,ddspatial = spatial_jet(p[1:])
    phase = p[0]
    vector = np.r_[-2*np.sin(phase)/U,dspatial]
    matrix = np.zeros((4,4))
    matrix[0,0],matrix[1:,1:] = -2*np.cos(phase)/U,ddspatial
    k = spatial-4*np.sin(phase/2)**2/U
    shell = 2*np.arcsin(np.sqrt(U*spatial)/2)
    a = 1/np.sinc(shell/np.pi)
    slope = (np.sin(shell)-shell*np.cos(shell))/(2*np.sin(shell)**3) if shell>1e-3 else 1/6
    return k,vector,matrix,a,np.r_[0,U*slope*dspatial]


@lru_cache(maxsize=1)
def bare_stencil():
    _,bare = stencil_and_bare_vertex()
    return [(np.array(list(row))[:,:4],np.array(list(row))[:,4:],np.array(list(row.values()),dtype=float))
            for row in bare]


def bare_scalar_vertex(p,total):
    values,jacobian = [],[]
    for incoming,summed,weights in bare_stencil():
        terms = weights*np.exp(1j*(incoming@p+summed@total))
        values.append(sum(terms))
        jacobian.append(1j*terms@summed)
    return np.array(values),np.array(jacobian)


def ward_vertex(p,q):
    """Evaluate the smooth cubic Ward lift where all total angles are nonzero.

    The divided differences extend smoothly to zero total angles by derivatives.
    """
    z = p+q
    assert min(abs(np.expm1(1j*z))) > 1e-8
    kp,kp1,_,ap,_ = scalar_and_multiplier(p)
    cache = {}

    def target(total, defect=True):
        key = (tuple(total),defect)
        if key in cache:
            return cache[key]
        k,k1,k2,a,a1 = scalar_and_multiplier(total-p)
        base = kp*k1+k*kp1
        factor = (ap+a)/2
        rhs = -1j*factor*base
        jet = -1j*(factor*(kp*k2+np.outer(kp1,k1))+np.outer(base,a1)/2)
        if defect:
            u0,j0 = bare_scalar_vertex(p,total)
            phase = np.exp(1j*EDGE_ARRAY@total)
            rhs -= ((phase-1)*u0)@EDGE_ARRAY
            jet -= EDGE_ARRAY.T@((phase-1)[:,None]*j0+(1j*phase*u0)[:,None]*EDGE_ARRAY)
        cache[key] = (rhs,jet)
        return rhs,jet

    def first(i,total):
        p1 = total.copy()
        p1[:i] = 0
        p0 = p1.copy()
        p0[i] = 0
        if abs(p1[i]) < 1e-12:
            return target(p0)[1][:,i]/1j
        return (target(p1)[0]-target(p0)[0])/np.expm1(1j*p1[i])

    b = np.expm1(1j*z)
    jacobian = target(np.zeros(4))[1]/1j
    np.testing.assert_allclose(jacobian,jacobian.T,atol=1e-11)
    v = np.zeros(15,dtype=complex)
    character = np.exp(1j*z)

    def append(i,j,value):
        if i==j:
            v[STEP_INDEX[tuple(D[i])]] += 2*value
        else:
            v[STEP_INDEX[tuple(D[i]+D[j])]] += value
            v[STEP_INDEX[tuple(D[i])]] -= character[j]*value
            v[STEP_INDEX[tuple(D[j])]] -= character[i]*value

    for i in range(4):
        for j in range(i,4):
            append(i,j,jacobian[i,j]/(2 if i==j else 1))
    for i,j in product(range(4),repeat=2):
        p1 = z.copy()
        p1[:j] = 0
        p0 = p1.copy()
        p0[j] = 0
        quadratic = (first(i,p1)-first(i,p0))/b[j]
        for k in range(4):
            append(j,k,b[i]*quadratic[k]/2)
            append(i,k,b[j]*quadratic[k]/2)
            append(i,j,-b[k]*quadratic[k]/2)
    bare,_ = bare_scalar_vertex(p,z)
    return bare+v,target(z,defect=False)[0]


def collision_and_ward():
    scale = 2*np.arctan(.1)
    incoming = [scale*np.array([2,1,0]),scale*np.array([2,3,4])]
    momenta = incoming+[np.roll(p,1) for p in incoming]
    hard,charges = [],[]
    for p in momenta:
        assert max(abs(B@p)) < LOW
        angle = np.sqrt(U*(p@np.linalg.solve(G,p)))
        four = np.r_[angle,p]
        k,d,_,a,_ = scalar_and_multiplier(four)
        assert abs(k)<1e-12
        charge = a*np.block([[-U,np.zeros(3)],[np.zeros((3,1)),G]])@d/2
        np.testing.assert_allclose(four,charge,atol=1e-13)
        hard.append(four)
        charges.append(charge)
    balance = np.linalg.norm(charges[0]+charges[1]-charges[2]-charges[3])
    assert balance<1e-13
    rows = []
    for p,q in [(hard[0],hard[1]),(np.array([.32,.20,-.13,.04]),np.array([-.27,.31,.17,-.25])),
                (np.array([.11,2.01,.74,.53]),np.array([.19,-.24,-.31,.84]))]:
        v,target = ward_vertex(p,q)
        second,_ = ward_vertex(q,p)
        symmetric = (v+second)/2
        divergence = (np.expm1(1j*EDGE_ARRAY@(p+q))*symmetric)@EDGE_ARRAY
        residual = np.linalg.norm(divergence-target)
        assert residual < 1e-10
        rows.append({"edge_ward_residual":float(residual),"ward_target_norm":float(np.linalg.norm(target))})
    p,q = np.array([.32,.20,-.13,.04]),np.array([-.27,.31,.17,-.25])
    corrections = []
    for scale in [.5,.25,.125]:
        first,_ = ward_vertex(scale*p,scale*q)
        second,_ = ward_vertex(scale*q,scale*p)
        bare,_ = bare_scalar_vertex(scale*p,scale*(p+q))
        corrections.append(float(np.linalg.norm((first+second)/2-bare)))
    assert all(14 < a/b < 18 for a,b in zip(corrections,corrections[1:]))
    return {"physical_charge_balance":float(balance),"cubic_ward_controls":rows,
            "correction_norms_at_scales_half_quarter_eighth":corrections}


def matched_branches():
    gravity = numerics(hodge_at)
    maximum_photon,maximum_gravity = 0.,0.
    for p in [np.array([.4,-.62,.7]),np.array([2.1,.72,-.93]),np.array([np.pi,0,np.pi])]:
        s = U*spatial_jet(p)[0]
        h = hodge_at(p)
        delta = np.exp(1j*p)-1
        curl = curl_matrix(delta)
        defect = curl.conj().T@exterior_square(h)@curl - s*h/U+np.outer(h@delta,(h@delta).conj())
        maximum_photon = max(maximum_photon,np.max(np.abs(defect)))
        phase = 2*np.arcsin(np.sqrt(s)/2)
        kernel,gauge = gravity(np.r_[phase,p],3)
        basis = null_space(gauge.conj().T)
        values = np.sort(np.abs(np.linalg.eigvalsh(basis.conj().T@kernel@basis)))
        assert values[2]>1e-4
        maximum_gravity = max(maximum_gravity,values[1])
    assert max(maximum_photon,maximum_gravity) < 2e-10
    return {"photon_symbol_residual":float(maximum_photon),"graviton_pole_residual":float(maximum_gravity)}


def fourier_axis_control():
    grid = np.linspace(-np.pi,np.pi,2**15,endpoint=False)
    smooth = bond_energy(grid)[0]
    q = .75*smooth
    spatial = 4*np.sin(np.sqrt(U*q)/2)**2/U
    unsmoothed = 4*np.sin(np.sqrt(.75*U)*grid/2)**2/U
    spectrum = np.abs(np.fft.fft(spatial)/len(grid))
    folded = np.abs(np.fft.fft(unsmoothed)/len(grid))
    rows = [{"mode_band":n,"smooth_max":float(max(spectrum[n:2*n])),
             "sharp_fold_max":float(max(folded[n:2*n]))} for n in (16,32,64,128,256)]
    assert rows[-1]["smooth_max"] < rows[-1]["sharp_fold_max"]/1000
    return rows


if __name__ == "__main__":
    print(json.dumps({"status":"PASS","exact_bond_cutoff":LOW,"smooth_folding_cutoff":HIGH,
                      "stability_upper_bound":"3*pi^2/128", "collisions":collision_and_ward(),
                      "common_branches":matched_branches(),"axis_fourier_decay":fourier_axis_control()},indent=2))
