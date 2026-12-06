"""Exact causal and symplectic tests on moving cuts of characteristic lattices."""
from itertools import combinations
import json

import numpy as np
import sympy as sp


TARGET_CUT = [0,1,2,3,3,2,1,0,1,2,2,1]


def add_edge(form, past, future, coefficient):
    form[past, future] += coefficient
    form[future, past] -= coefficient


def cut_form(cut, coupling):
    n = len(cut)
    form = sp.zeros(2*n)
    for i in range(n):
        add_edge(form, 2*i, 2*i+1, 1)
        j = (i+1)%n
        difference = cut[i]-cut[j]
        assert abs(difference)<=1
        if difference==1:
            add_edge(form, 2*i, 2*j+1, -coupling)
        elif difference==-1:
            add_edge(form, 2*j, 2*i+1, -coupling)
    return form


def legal_sites(cut, target):
    n = len(cut)
    return [i for i in range(n) if cut[i]<target[i] and
            min(cut[(i-1)%n],cut[(i+1)%n])>=cut[i]]


def two_color_square(coupling):
    target = TARGET_CUT
    n = len(target)
    first_form = cut_form([0]*n,coupling)
    identity = sp.eye(2*n)
    initial_poisson = first_form.inv()

    def evolve(method):
        cut = [0]*n
        rows = [identity[at,:] for at in range(2*n)]
        schedule = []
        while cut!=target:
            choices = legal_sites(cut,target)
            assert choices
            i = method(choices)
            j,k = (i-1)%n,(i+1)%n
            left,right = [rows[2*a+cut[i]+1-cut[a]] for a in [j,k]]
            next_mode = coupling*(left+right)-rows[2*i]
            rows[2*i],rows[2*i+1] = rows[2*i+1],next_mode
            cut[i] += 1
            schedule.append(i)
            transfer = sp.Matrix.vstack(*rows)
            sigma = cut_form(cut,coupling)
            assert transfer.T@sigma@transfer == first_form
        return transfer,schedule

    left, left_schedule = evolve(min)
    right, right_schedule = evolve(max)
    assert left == right and left_schedule != right_schedule
    layers = [[identity[2*i+j,:] for i in range(n)] for j in range(2)]
    for time in range(2,7):
        before,current = layers[-2:]
        layers.append([coupling*(current[(x-1)%n]+current[(x+1)%n])-before[x]
                       for x in range(n)])
    assert left == sp.Matrix.vstack(*(layers[t+j][x] for x,t in enumerate(target) for j in [0,1]))

    points = [(t,x) for t,layer in enumerate(layers) for x in range(n)]
    samples = sp.Matrix.vstack(*(layers[t][x] for t,x in points))
    brackets = samples@initial_poisson@samples.T
    outside,inside_nonzero = 0,0
    for (i,(t,x)),(j,(u,y)) in combinations(enumerate(points),2):
        distance = min(abs(x-y),n-abs(x-y))
        if distance>=abs(t-u):
            assert brackets[i,j]==0
            outside += 1
        elif brackets[i,j]:
            inside_nonzero += 1
        if (t+x-u-y)%2==0:
            assert brackets[i,j]==0  # individual parity is isotropic
    assert inside_nonzero>0

    final_form = cut_form(target,coupling)
    for parity in [0,1]:
        part = [2*i+j for i,t in enumerate(target) for j in [0,1] if (i+t+j)%2==parity]
        assert final_form.extract(part,part)==sp.zeros(n)
    adjacency = sp.zeros(n)
    for i in range(n):
        adjacency[i,(i-1)%n] = adjacency[i,(i+1)%n] = 1
    shift = sp.BlockMatrix([[sp.zeros(n),sp.eye(n)],[-sp.eye(n),coupling*adjacency]]).as_explicit()
    energy = sp.BlockMatrix([[sp.eye(n),-coupling*adjacency/2],
                             [-coupling*adjacency/2,sp.eye(n)]]).as_explicit()
    assert shift.T@energy@shift==energy
    assert 0<coupling<1   # energy eigenvalues are 1 +/- r*cos(k)
    return {"coupling":str(coupling),"sites":n,"canonical_pairs":n,
            "moving_cut_rank":final_form.rank(),"legal_local_moves":len(left_schedule),
            "commuted_schedules_agree":True,"zero_brackets_on_or_outside_light_front":outside,
            "nonzero_interior_brackets":inside_nonzero,"each_checkerboard_is_lagrangian":True,
            "conserved_quadratic_energy_minimum_eigenvalue":str(1-coupling)}


def nonlinear_square():
    n = len(TARGET_CUT)
    r,g = .6,.12
    initial = np.c_[.31*np.sin(2*np.pi*np.arange(n)/n),
                    .23*np.cos(4*np.pi*np.arange(n)/n)].ravel()
    first_form = np.array(cut_form([0]*n,r),float)
    poisson = np.linalg.inv(first_form)

    def advance(previous, current, left, right):
        value = r*(left[0]+right[0])-previous[0]-g*current[0]**3
        derivative = r*(left[1]+right[1])-previous[1]-3*g*current[0]**2*current[1]
        return value,derivative

    def follow(selector):
        pairs = list(zip(initial,np.eye(2*n)))
        cut = [0]*n
        worst = 0.
        while cut!=TARGET_CUT:
            site = selector(legal_sites(cut,TARGET_CUT))
            neighbors = [(site-1)%n,(site+1)%n]
            a,b = [pairs[2*i+cut[site]+1-cut[i]] for i in neighbors]
            result = advance(pairs[2*site],pairs[2*site+1],a,b)
            pairs[2*site],pairs[2*site+1] = pairs[2*site+1],result
            cut[site] += 1
            tangent = np.stack([p[1] for p in pairs])
            form = np.array(cut_form(cut,r),float)
            worst = max(worst,float(np.max(abs(tangent.T@form@tangent-first_form))))
        return pairs,worst

    left,error_left = follow(min)
    right,error_right = follow(max)
    np.testing.assert_allclose([y for y,_ in left],[y for y,_ in right],atol=1e-14)
    np.testing.assert_allclose([dy for _,dy in left],[dy for _,dy in right],atol=1e-14)
    initial_pairs = list(zip(initial,np.eye(2*n)))
    layers = [[initial_pairs[2*i+t] for i in range(n)] for t in [0,1]]
    for time in range(2,7):
        before,current = layers[-2:]
        layers.append([advance(before[i],current[i],current[(i-1)%n],current[(i+1)%n])
                       for i in range(n)])
    target = [layers[time+t][i] for i,time in enumerate(TARGET_CUT) for t in [0,1]]
    np.testing.assert_allclose([y for y,_ in left],[y for y,_ in target],atol=1e-14)
    np.testing.assert_allclose([dy for _,dy in left],[dy for _,dy in target],atol=1e-14)
    tangent = np.stack([deriv for layer in layers for _,deriv in layer])
    brackets = tangent@poisson@tangent.T
    coords = [(t,i) for t in range(len(layers)) for i in range(n)]
    outside = [abs(brackets[a,b]) for (a,(t,i)),(b,(u,j)) in combinations(enumerate(coords),2)
               if min(abs(i-j),n-abs(i-j))>=abs(t-u)]
    assert max(outside)<1e-12 and max(error_left,error_right)<1e-12
    return {"quadratic_link_coupling":r,"onsite_quartic_coupling":g,
            "moving_cut_tangent_symplectic_defect":max(error_left,error_right),
            "maximum_on_or_outside_light_front_bracket":float(max(outside)),
            "independent_schedules_match":True}


def corner_comparator(coupling):
    # Old staircase: t(x) alternates zero, one. Move one valley to t=2.
    rows = []
    for half_period in [5,6,7,8,9]:
        n = 2*half_period
        old_time = [i%2 for i in range(n)]
        new_time = old_time.copy()
        new_time[0] = 2

        def staircase_form(times):
            form = sp.zeros(n)
            for i,t in enumerate(times):
                j = (i+1)%n
                direction = times[j]-t
                assert abs(direction)==1
                add_edge(form,i,j,direction)
            return form

        old,new = staircase_form(old_time),staircase_form(new_time)
        transfer = sp.eye(n)
        transfer[0,0] = -1
        transfer[0,1] = transfer[0,n-1] = coupling
        assert transfer.T@new@transfer == old and abs(transfer.det()) == 1
        nulls = n-old.rank()
        assert nulls == (0 if half_period%2 else 2)
        row = {"vertices":n,"slice_null_modes":nulls}
        if not nulls:
            inverse = old.inv()
            distant = [(j,inverse[0,j]) for j in range(n) if min(j,n-j)>1 and inverse[0,j]]
            assert distant and all(abs(weight)==sp.Rational(1,2) for _,weight in distant)
            row["exact_spacelike_brackets_from_vertex_zero"] = [
                {"distance":min(j,n-j),"bracket":str(weight)} for j,weight in distant]
        rows.append(row)
    return rows


if __name__ == "__main__":
    print(json.dumps({"causal_square_cut": [two_color_square(r) for r in [sp.Rational(3,5),sp.Rational(9,10)]],
                      "isolated_checkerboard_cut":corner_comparator(sp.Rational(3,5)),
                      "nonlinear_moving_cut":nonlinear_square()},indent=2))
