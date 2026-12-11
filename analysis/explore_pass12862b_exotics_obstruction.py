r"""Pass 12862b -- can singlet vevs (e.g. along anomalous-U(1) D-flat directions) remove the exotics of the scanned
three-generation Z3 / Z3xZ3 trinification models?  Mass terms need vector-like pairs under the gauge group that stays unbroken;
singlet vevs (SU(3)^3 singlets) leave SU(3)^3 unbroken, so any exotic content with net SU(3)^3 chirality is protected.
Read the net chirality left after removing 3 x 27 from the saved scans (passes 12859b, 12860b, 12861b)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
L = lambda f: json.load(open(os.path.join(ROOT, 'data', f)))
res = {}
res['Z3_two_WL_W2_13'] = L('explore_pass12859b_orbifold_generations_tetracode.json')['net_chiral_after_removing_3_x_27']
res['Z3_three_WL_survivors'] = L('explore_pass12860b_third_wilson_line.json')['SU3^3_survivors']
res['Z3xZ3_hits'] = [h['other_chiral'] for h in L('explore_pass12861b_z3z3_scan.json')['examples']]
nonzero = [bool(res['Z3_two_WL_W2_13'])] + [any(k not in ('(1, 3, -3)', '(3, -3, 1)', '(3, 1, -3)') for k in v) for v in res['Z3_three_WL_survivors'].values()] + [bool(x) for x in res['Z3xZ3_hits']]
res['every_model_has_net_chiral_exotics'] = all(nonzero)
res['conclusion'] = ('singlet vevs cannot lift exotics that are chiral under the unbroken SU(3)^3; removing them requires breaking '
                     'trinification itself (e.g. by bifundamental vevs), so in all scanned Z3 / Z3xZ3 models the clean spectrum is '
                     'unreachable at the trinification stage')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12862b_exotics_obstruction.json'), 'w'), indent=1)
