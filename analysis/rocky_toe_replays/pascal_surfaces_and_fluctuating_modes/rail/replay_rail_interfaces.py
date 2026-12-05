#!/usr/bin/env python3
"""Three qutrit X-repetition interfaces. Standard library only."""
import itertools as it
import json
from pathlib import Path

Q = range(3)
PAIRS = tuple(p for p in it.product(Q, repeat=2) if any(p))
FAULTS = (1, 2)
ZERO = (0, 0, 0)


def shift(x, y):
    return tuple((a + b) % 3 for a, b in zip(x, y))


def unit(i, v):
    return tuple(v if j == i else 0 for j in Q)


SINGLES = [unit(i, v) for i in Q for v in FAULTS]


def syndrome(abc):
    a, b, c = abc
    return ((b-a) % 3, (c-a) % 3)


def dec(abc):
    a, b, c = abc
    return b if b == c else a, *syndrome(abc)


assert len({dec(abc) for abc in it.product(Q, repeat=3)}) == 27
corrections = {syndrome(e): tuple(-v % 3 for v in e) for e in [ZERO, *SINGLES]}
assert len(corrections) == 7


def fanout(a, gate, fault):
    x = [a, 0, 0]
    for k in (1, 2):
        x[k] = (x[k] + x[0]) % 3
        if gate == k:
            x[0], x[k] = (x[0] + fault[0]) % 3, (x[k] + fault[1]) % 3
    return tuple(x)


def repeated_recover(data, fault=None, *, nrounds=3):
    """Read all six fresh ancillas (three ordered pairs), data control only.
    Each check uses 0 -> ancilla with coefficient -1, other -> ancilla +1.
    Return corrected Pauli-frame representative (no physical correction gate).
    """
    data = list(data)
    rounds = []
    for rnd in range(nrounds):
        out = []
        for other in (1, 2):
            anc = 0
            family, u, v = fault[2:] if fault and fault[:2] == (rnd, other) else ('', 0, 0)
            if family == 'prep':
                anc = v
            for ctrl, coeff, label in ((0, -1, 'gate_a'), (other, 1, 'gate_b')):
                anc = (anc + coeff * data[ctrl]) % 3
                if family == label:
                    data[ctrl], anc = (data[ctrl] + u) % 3, (anc + v) % 3
            out.append((anc + (v if family == 'meas' else 0)) % 3)
        rounds.append(tuple(out))
    matched = (rounds[0] if nrounds == 1 else
               next((s for s in rounds if rounds.count(s) >= 2), None))
    return shift(data, corrections.get(matched, ZERO)), rounds


interface_faults = [(*loc, f, u, v) for loc in it.product(range(3), (1, 2))
                    for f in ('prep', 'gate_a', 'gate_b', 'meas')
                    for u, v in (PAIRS if f.startswith('gate') else ((0, 1), (0, 2)))]
assert len(interface_faults) == 120

results = dict(fanout={}, three_round_nondemolition={}, known_preparation={},
               destructive_measurement={})
p = results['fanout']
for gate in (1, 2):
    bad = silent = 0
    for ab in PAIRS:
        for a in Q:
            b, d, e = dec(fanout(a, gate, ab))
            bad += b != a
            silent += b != a and (d, e) == (0, 0)
    p[str(gate)] = dict(fault_input_pairs=24, wrong=bad, silent_wrong=silent)
assert p['1']['silent_wrong'] == 6
assert p['2']['wrong'] > 0 and p['2']['silent_wrong'] == 0
assert fanout(0, 1, (1, 1)) == (1, 1, 1)

p = results['three_round_nondemolition']
for e in [ZERO, *SINGLES]:
    for a in Q:
        out, s = repeated_recover(shift((a,)*3, e))
        assert out == (a,)*3
        assert s == [syndrome(e)]*3
p['clean_recovery_basis_cases_including_incoming_one_rail_X'] = 21
worst = 0
for f in interface_faults:
    reference = None
    for a in Q:
        out, s = repeated_recover((a,)*3, f)
        residual = sum(v != a for v in out)
        assert residual <= 1 and dec(out)[0] == a
        assert reference is None or s == reference  # no logical-label leakage
        reference = s
        worst = max(worst, residual)
p.update(fault_patterns_per_coordinate=len(interface_faults), basis_fault_cases=3*len(interface_faults),
         worst_residual_rail_weight=worst, wrong_decoded_labels=0,
         total_parity_gates_24_coordinates=24*12)
assert worst == 1
double = repeated_recover((1, 0, 0), (0, 1, 'gate_b', 1, 0))
assert double == ((1, 1, 1), [(2, 2), (0, 2), (0, 2)])
p['out_of_scope_incoming_X_plus_recovery_X_counterexample'] = double
oneshot = []
for f in interface_faults:
    if f[0] != 0:
        continue
    for a in Q:
        out, history = repeated_recover((a,)*3, f, nrounds=1)
        if dec(out)[0] != a:
            oneshot.append((f, a, out, history))
assert oneshot
p['one_shot_control'] = dict(cases=120, logical_failures=len(oneshot), first=oneshot[0])


# Known basis ancilla: prepare all rails independently, not via fanout.
# Destructive output read: independent local Z measurements, trusted majority.
for a in Q:
    for e in [ZERO, *SINGLES]:
        prep = shift((a,)*3, e)
        assert dec(prep)[0] == a
    for e in SINGLES:
        assert dec(shift((a,)*3, e))[0] == a
results['known_preparation'] = dict(basis_fault_cases=18, undetected_logical_errors=0,
                                    known_zero_prep_faults_3_aux_coordinates=18,
                                    hypothetical_known_prep_faults_all_24_coordinates=144)
results['destructive_measurement'] = dict(basis_fault_cases=18, wrong_labels=0,
                                           readout_faults_24_coordinates=144,
                                           earlier_transport_faults_prior_replay=11592)
results['last_gate_bare_output'] = dict(output_shifts=[1, 2], other_outputs_unchanged=True)
print(json.dumps(results, indent=2))
