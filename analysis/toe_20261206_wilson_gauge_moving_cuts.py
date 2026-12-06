"""Gauge-invariant moving circuit cuts for a Wilson plaquette with quantum links."""
from dataclasses import dataclass
from itertools import combinations, product
import json

import numpy as np


PAULI_X = np.array([[0, 1], [1, 0]])
PAULI_Y = np.array([[0, -1j], [1j, 0]])
PAULI_Z = np.diag([1, -1])
LINKS = 4


def charge(bits, site):
    return ((bits >> (2*site)) & 3).bit_count()-1


def gauss(bits, flux):
    return tuple(flux[i]-flux[(i-1)%LINKS]-charge(bits,i) for i in range(LINKS))


def hop(bits, start, end):
    if not (bits >> start) & 1:
        return None
    removed = bits ^ (1 << start)
    if (removed >> end) & 1:
        return None
    sign = (-1)**((bits & ((1 << start)-1)).bit_count()
                  +(removed & ((1 << end)-1)).bit_count())
    return removed | (1 << end), sign


@dataclass
class Term:
    name: str
    support: frozenset
    matrix: np.ndarray


def plaquette():
    matter = [sum(1 << i for i in subset) for subset in combinations(range(8), 4)]
    full = [(bits,flux) for bits in matter for flux in product((-1,0,1),repeat=4)]
    states = [trial for trial in full if not any(gauss(*trial))]
    positions = {state:i for i,state in enumerate(states)}
    assert len(full)==5670 and len(positions)>32
    tx = (-PAULI_Z-1j*PAULI_X)/2
    ty = (-PAULI_Z-1j*PAULI_Y)/2
    orbitals = [tx,ty,tx.conj().T,ty.conj().T]

    def hopping(state, edge):
        bits,flux = state
        if flux[edge]==-1:
            return
        fixed = list(flux)
        fixed[edge] -= 1
        other = (edge+1)%LINKS
        for a,b in product(range(2),repeat=2):
            move = hop(bits,2*edge+b,2*other+a)
            if move is not None and orbitals[edge][a,b]!=0:
                after,sign = move
                yield (after,tuple(fixed)),sign*orbitals[edge][a,b]

    def circulation(state):
        bits,flux = state
        if max(flux)<1:
            yield (bits,tuple(e+1 for e in flux)), -.38

    def gauge_term(name, support, transitions):
        # Check the Gauss commutator on every allowed full-space transition,
        # including nonphysical charge sectors, before restricting to G=0.
        count = 0
        for state in full:
            for target,_ in transitions(state):
                assert gauss(*target)==gauss(*state)
                count += 1
        edge_matrix = np.zeros((len(states),len(states)),complex)
        for state,index in positions.items():
            for target,value in transitions(state):
                edge_matrix[positions[target],index] += value
        return Term(name,frozenset(support),edge_matrix+edge_matrix.conj().T),count

    terms = {}
    counts = {}
    for i in range(4):
        name = f"hop{i}"
        terms[name],counts[name] = gauge_term(name,{i,(i+1)%4,i+4},lambda s,i=i: hopping(s,i))
        potential = [.18,-.13,-.36,.05][i]
        site_energy = [.73*(((bits>>(2*i))&1)-((bits>>(2*i+1))&1))
                       +.21*charge(bits,i)**2+potential*charge(bits,i) for bits,_ in states]
        electric_energy = [.64*flux[i]**2 for _,flux in states]
        terms[f"onsite{i}"] = Term(f"onsite{i}",frozenset({i}),np.diag(site_energy))
        terms[f"electric{i}"] = Term(f"electric{i}",frozenset({i+4}),np.diag(electric_energy))
    terms["plaquette"],counts["plaquette"] = gauge_term("plaquette",range(4,8),circulation)
    charge_left = np.array([charge(bits,0)+charge(bits,1) for bits,_ in states])
    flux_out = np.array([flux[1] for _,flux in states])
    flux_in = np.array([flux[3] for _,flux in states])
    np.testing.assert_array_equal(charge_left,flux_out-flux_in)
    initial = np.zeros(len(states),complex)
    initial[positions[(sum(1 << i for i in [0,2,5,6]),(0,0,0,0))]] = 1
    return terms,counts,initial,charge_left,flux_out,flux_in


def unitary(term,time):
    energy,vec = np.linalg.eigh(term.matrix)
    return (vec*np.exp(-1j*time*energy))@vec.conj().T,energy,vec


def integrated_current(term,time,observable,energy,vec):
    # Integrate the independently constructed commutator in the gate's
    # energy eigenbasis; no charge increments are used to form the current.
    current = 1j*term.matrix*(observable[None,:]-observable[:,None])
    delta = energy[:,None]-energy[None,:]
    phases = 1j*delta
    integral = np.divide(np.expm1(time*phases),phases,out=np.full_like(phases,time),
                         where=abs(delta)>1e-12)
    return vec@((vec.conj().T@current@vec)*integral)@vec.conj().T


def time_refinement(terms,order,initial,observable):
    duration = 1.02
    h = sum((term.matrix for term in terms.values()),np.zeros_like(next(iter(terms.values())).matrix))
    energies,eigenvectors = np.linalg.eigh(h)
    exact = (eigenvectors*np.exp(-1j*duration*energies))@(eigenvectors.conj().T@initial)
    spectrum = {name:np.linalg.eigh(term.matrix) for name,term in terms.items()}

    def step(state,names,dt):
        for name in names:
            energies,vectors = spectrum[name]
            state = vectors@(np.exp(-1j*dt*energies)*(vectors.conj().T@state))
        return state

    rows = []
    for count in [3,6,12]:
        first,second = initial.copy(),initial.copy()
        for _ in range(count):
            first = step(first,order,duration/count)
            second = step(second,order+order[::-1],duration/(2*count))
        rows.append({"steps":count,"ordered_state_error":float(np.linalg.norm(first-exact)),
                     "symmetric_state_error":float(np.linalg.norm(second-exact)),
                     "symmetric_charge_error":float(abs(np.vdot(second,observable*second)
                                                         -np.vdot(exact,observable*exact)))})
    for a,b in zip(rows,rows[1:]):
        assert a["ordered_state_error"]/b["ordered_state_error"]>1.7
        assert a["symmetric_state_error"]/b["symmetric_state_error"]>3.6
    return {"static_hamiltonian_exact_region_charge":float(np.vdot(exact,observable*exact).real),
            "replays":rows}


def cut_transport():
    terms,counts,initial,q,e_out,e_in = plaquette()
    flat = np.diag(q)
    order = [*([f"onsite{i}" for i in range(4)]+[f"electric{i}" for i in range(4)]),
             "hop0","hop2","hop1","hop3","plaquette"]
    gates,currents,charges = {},{},{}
    time = .34
    defects = []
    for name,term in terms.items():
        u,energy,vec = unitary(term,time)
        gates[name] = u
        current = integrated_current(term,time,q,energy,vec)
        charges[name] = u.conj().T@flat@u-flat
        currents[name] = current
        eq = u.conj().T@np.diag(e_out-e_in)@u-np.diag(e_out-e_in)
        defects.append(float(max(np.max(abs(current-charges[name])),np.max(abs(current-eq)))))
        assert np.max(abs(u.conj().T@u-np.eye(len(q))))<1e-12
    assert max(defects)<1e-12
    mag = gates["plaquette"]
    mag_loop = [mag.conj().T@np.diag(e)@mag-np.diag(e) for e in [e_out,e_in]]
    np.testing.assert_allclose(*mag_loop,atol=1e-12)
    assert np.linalg.norm(mag_loop[0])>.1
    for name in ["hop0","hop2","plaquette"]:
        assert np.max(abs(currents[name]))<1e-13

    events = order*3
    parents = [set(j for j in range(i) if terms[name].support & terms[events[j]].support)
               for i,name in enumerate(events)]

    def execute(preference,target):
        done = set()
        state = initial.copy()
        path = []
        integrated = 0.
        defect = 0.
        while done!=target:
            ready = sorted(i for i in target-done if parents[i]<=done)
            assert ready
            index = preference(ready)
            name = events[index]
            integrated += np.vdot(state,currents[name]@state).real
            state = gates[name]@state
            defect = max(defect,float(abs(integrated-np.vdot(state,q*state).real)))
            done.add(index)
            path.append(index)
        return state,integrated,defect,path

    full_cut = set(range(len(events)))
    # Complete hop1 in the second period while leaving hop3 unopened.
    uneven = set(range(len(order)))|{len(order)+i for i in [0,1,2,3,4,5,6,8,9,10]}
    schedules = []
    for cut in [uneven,full_cut]:
        first,second = [execute(fn,cut) for fn in [min,max]]
        assert first[-1]!=second[-1]
        np.testing.assert_allclose(first[0],second[0],atol=1e-12)
        np.testing.assert_allclose(first[1],second[1],atol=1e-12)
        assert abs(first[1])>1e-4
        transports = []
        for path in [first[-1],second[-1]]:
            transport = np.eye(len(q),dtype=complex)
            for event in path:
                transport = gates[events[event]]@transport
            transports.append(transport)
        np.testing.assert_allclose(*transports,atol=1e-12)
        schedules.append({"events":len(cut),"integrated_charge_flux":float(first[1]),
                          "path_difference":float(np.linalg.norm(first[0]-second[0])),
                          "full_sector_transport_max_difference":float(
                              np.max(abs(transports[0]-transports[1]))),
                          "ledger_max_defect":max(first[2],second[2])})

    # The change in Q_left across hop1 equals the change of the site-1
    # charge alone, since site 0 is outside this gate's support.
    moved = charges["hop1"]
    remote = gates["hop3"]
    assert np.max(abs(moved@remote-remote@moved))<1e-12
    connected = gates["hop0"]
    connected_commutator = np.linalg.norm(moved@connected-connected@moved)
    assert connected_commutator>1e-3

    # Same state in each run, so the change here comes from real-time dynamics.
    ablations = []
    for suppressed in ["none","electric","plaquette"]:
        state = initial.copy()
        for name in events:
            if not name.startswith(suppressed):
                state = gates[name]@state
        ablations.append({"removed_gates":suppressed,"region_charge":float(np.vdot(state,q*state).real)})
    assert abs(ablations[0]["region_charge"]-ablations[1]["region_charge"])>1e-4
    assert abs(ablations[0]["region_charge"]-ablations[2]["region_charge"])>1e-4
    return {"matter_orbitals":8,"integer_link_fields":4,"physical_sector_dimension":len(q),
            "full_space_gauss_transition_checks":counts,"cut_replays":schedules,
            "integrated_current_operator_max_defect":max(defects),
            "circulating_boundary_flux_operator_norm":float(np.linalg.norm(mag_loop[0],2)),
            "causal_connected_control_commutator_norm":float(connected_commutator),
            "same_initial_state_ablations":ablations,
            "comparison_with_continuous_time":time_refinement(terms,order,initial,q)}


if __name__ == "__main__":
    print(json.dumps(cut_transport(),indent=2))
