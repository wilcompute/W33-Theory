"""Local mesh Ward completion, a scalar Pachner cycle and a null cap pullback."""
from itertools import combinations
import json
from math import cos, exp, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad
import sympy as sp

from toe_20261203_quartic_pachner_corner import stiffness


def cell_data(length, mass):
    if mass==0:
        a,b = 1/length,-1/length
    else:
        a = mass/np.tanh(mass*length)
        b = -mass/np.sinh(mass*length)
    return np.array([[a,b],[b,a]])


def unequal_mesh():
    lengths = np.array([.6,1.4,.8,1.3,.91,1.2,.73])
    n = len(lengths)
    xi = np.array([.42,-.15,.7,.04,-.25,.14,-.3])
    eta = np.roll(xi,2)
    results = []
    for mass in [0.,.4,1.17]:
        step = 1e-5
        h = np.array([1,-2,1,3,1,2,-1],dtype=float)/13
        def ward_jet(grid,parameter):
            stiffness_grid, variation, rotation = [np.zeros((n,n)) for _ in range(3)]
            difference = np.roll(parameter,-1)-parameter
            for i,length in enumerate(grid):
                j = (i+1)%n
                local = cell_data(length,mass)
                a,b = local[0]
                slots = np.ix_([i,j],[i,j])
                stiffness_grid[slots] += local
                variation[slots] -= difference[i]*np.array([[b*b,a*b],[a*b,b*b]])
                rotation[slots] += np.array([[-parameter[i]*a,-parameter[i]*b],
                                             [parameter[j]*b,parameter[j]*a]])/2
            return stiffness_grid,variation,rotation
        k,dk,action_on_scalar = ward_jet(lengths,xi)
        residual = dk+action_on_scalar.T@k+k@action_on_scalar
        assert np.linalg.norm(residual)<1e-13
        center = ward_jet(np.ones(n),xi)
        plus,minus = ward_jet(1+step*h,xi),ward_jet(1-step*h,xi)
        k0,_,d0 = center
        k1,dk1,d1 = [(a-b)/(2*step) for a,b in zip(plus,minus)]
        mixed = dk1+d1.T@k0+k0@d1+d0.T@k1+k1@d0
        bare_mixed = dk1+d0.T@k1+k1@d0
        assert np.linalg.norm(mixed)<1e-8 and np.linalg.norm(bare_mixed)>.01
        # One Euclidean harmonic kernel per interval, including measure.
        t1,t2 = lengths[:2]
        left,right = cell_data(t1,mass),cell_data(t2,mass)
        pivot = left[1,1]+right[0,0]
        coupling = np.array([left[0,1],right[0,1]])
        fused = np.diag([left[0,0],right[1,1]])-np.outer(coupling,coupling)/pivot
        np.testing.assert_allclose(fused,cell_data(t1+t2,mass),atol=2e-13)
        prefactor = lambda t: 1/sqrt(2*pi*t) if mass==0 else sqrt(mass/(2*pi*np.sinh(mass*t)))
        normal = prefactor(t1)*prefactor(t2)*sqrt(2*pi/pivot)
        np.testing.assert_allclose(normal,prefactor(t1+t2),atol=1e-13)
        variation_x,variation_y = np.roll(xi,-1)-xi,np.roll(eta,-1)-eta
        der_x = (ward_jet(lengths+step*variation_x,eta)[2]-
                 ward_jet(lengths-step*variation_x,eta)[2])/(2*step)
        der_y = (ward_jet(lengths+step*variation_y,xi)[2]-
                 ward_jet(lengths-step*variation_y,xi)[2])/(2*step)
        rotation_y = ward_jet(lengths,eta)[2]
        vertical = der_x-der_y+rotation_y@action_on_scalar-action_on_scalar@rotation_y
        vertical_defect = np.linalg.norm(vertical.T@k+k@vertical)
        assert np.linalg.norm(vertical)>.01 and vertical_defect<1e-8
        results.append({"mass":mass,"all_order_ward_residual":float(np.linalg.norm(residual)),
                        "quartic_fixed_generator_residual":float(np.linalg.norm(bare_mixed)),
                        "quartic_field_dependent_residual":float(np.linalg.norm(mixed)),
                        "gaussian_measure_ratio":normal/prefactor(t1+t2),
                        "field_dependent_commutator_norm":float(np.linalg.norm(vertical)),
                        "commutator_free_form_defect":float(vertical_defect)})
    return results


def pachner_cycle():
    points = sp.Matrix([[t**j for j in range(1,5)] for t in range(7)])
    affine = sp.ones(7,1).row_join(points)
    facets = list(combinations(range(7),5))
    tests = []
    for facet in facets:
        rest = sorted(set(range(7))-set(facet))
        interpolate = affine[rest,:]@affine[list(facet),:].inv()
        tests.append([[sp.Integer(int(i==r))-sum(interpolate[j,k]*int(i==v)
                      for k,v in enumerate(facet)) for i in range(7)] for j,r in enumerate(rest)])
    rng = np.random.default_rng(899)
    tri = set()
    for height in rng.integers(-100,101,size=(420,7)):
        found = []
        for facet,rows in zip(facets,tests):
            gaps = [sum(c*int(v) for c,v in zip(row,height)) for row in rows]
            if any(gap==0 for gap in gaps):
                break
            if min(gaps)>0:
                found.append(facet)
        else:
            tri.add(tuple(found))
    meshes = sorted(tri)
    graph = {i:set() for i in range(len(meshes))}
    for i,j in combinations(graph,2):
        left,right = set(meshes[i])-set(meshes[j]),set(meshes[j])-set(meshes[i])
        if len(left)==len(right)==3 and len(set().union(*left,*right))==6:
            graph[i].add(j)
            graph[j].add(i)
    # Find one closed sequence of strict 3-3 moves.
    cycle = None
    for start,next_set in graph.items():
        if cycle is not None:
            break
        for end in sorted(next_set):
            paths,seen = [[start]],{start}
            while paths:
                path = paths.pop(0)
                if path[-1]==end:
                    cycle = [*path,start]
                    break
                for neighbor in sorted(graph[path[-1]]-seen):
                    if path[-1]==start and neighbor==end:
                        continue
                    seen.add(neighbor)
                    paths.append([*path,neighbor])
            if cycle is not None:
                break
    assert cycle is not None and len(cycle)>3
    total = sp.zeros(7)
    ranks = []
    for i,j in zip(cycle,cycle[1:]):
        left,right = set(meshes[i])-set(meshes[j]),set(meshes[j])-set(meshes[i])
        correction = stiffness(points,list(left))-stiffness(points,list(right))
        assert correction@affine==sp.zeros(7,5)
        assert correction.rank()==1
        total += correction
        ranks.append(correction.rank())
    assert total==sp.zeros(7)
    return {"sampled_regular_triangulations":len(meshes),"cycle_moves":len(ranks),
            "correction_ranks":ranks,"cycle_sum_exactly_zero":True}


def spatial_range():
    """Check the first complex pole of the exact time-link kernel."""
    coupling, mass, length = 1., .4, 2.
    first_pole = np.arccosh(1+(mass**2+(pi/length)**2)/(2*coupling))
    residue_amplitude = -pi**2/(coupling*length**3*np.sinh(first_pole))

    def kernel(momentum):
        frequency = sqrt(mass**2+2*coupling*(1-cos(momentum)))
        return -frequency/np.sinh(length*frequency)

    rows = []
    for distance in [4,6,8,10]:
        coefficient = quad(kernel,0,pi,weight="cos",wvar=distance,epsabs=1e-14)[0]/pi
        leading_pole = residue_amplitude*exp(-first_pole*distance)
        rows.append({"distance":distance,"coefficient":coefficient,
                     "ratio_to_leading_pole":coefficient/leading_pole})
    assert abs(rows[-1]["ratio_to_leading_pole"]-1)<1e-3
    return {"time_link_length":length,"mass":mass,"spatial_coupling":coupling,
            "first_pole_strip_width":float(first_pole),"coefficients":rows}


def null_cap():
    # Fix the endpoint using the linearized focusing Green kernel.
    # A tied cap boost gives dp wedge d(q + mu_C); retain its dz part.
    a,c,r,b = sp.symbols("a c r b",real=True,nonzero=True)
    # z=(z1,z2), q=(area), p=(boost), mu_C=a*q+b*z2.
    omega = sp.Matrix([[0,r,c,0],[-r,0,0,-b],[-c,0,0,-(1+a)],[0,b,1+a,0]])
    changed = sp.factor(omega.inv()[0,1])
    assert sp.simplify(changed+1/(r-c*b/(1+a)))==0
    # Constant background shear gives the Green kernel of the
    # positive focusing potential m^2/2 (A.31).
    m,endpoint = .73,1.
    rate = m/sqrt(2)
    def green_functional(w):
        return -m*(cos(rate*(endpoint-w))*cos(rate*w)+
                   sin(rate*(endpoint-w))*sin(rate*w))
    def support(x):
        return (1-x*x)**3
    rows = []
    for width in [.05,.0125,.003125,.00078125]:
        cap = sqrt(width)*quad(lambda x:green_functional(.6+width*x)*support(x),-1,1)[0]
        smooth_mix = sqrt(width)*quad(lambda x:exp(.6+width*x)*support(x),-1,1)[0]
        rows.append({"width":width,"cap_smearing":cap,"finite_rank_control":cap*smooth_mix,
                     "ratio_to_inverse_width_contact":abs(cap*smooth_mix)*width})
    assert rows[-1]["ratio_to_inverse_width_contact"]<1e-5
    np.testing.assert_allclose(rows[-2]["ratio_to_inverse_width_contact"]/
                               rows[-1]["ratio_to_inverse_width_contact"],16,rtol=1e-4)
    return {"tied_cap_inverse_entry":str(changed),"packet_scaling":rows}


if __name__=="__main__":
    print(json.dumps({"status":"PASS","local_mesh_ward":unequal_mesh(),
                      "scalar_pachner_cycle":pachner_cycle(),"null_cap":null_cap(),
                      "perfect_time_link_spatial_range":spatial_range()},indent=2))
