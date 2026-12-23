"""Tree-level propagator sum rules and contact/diagonal separation on actual fibre."""
import json, math
from pathlib import Path
data=json.loads(Path(__file__).with_name('mixed_closed_villain.json').read_text())
N=data['fiber_vertices']; rows=[]
for t,g in data['green_diagonal'].items():
 G=g['diagonal']+g['analytic_remainder_bound']
 rows.append({'site_type':t,'fraction_total_squared_couplings_in_diagonal':1/N,'relative_to_diagonal_total_squared_couplings':N-1,'contact_coefficient_in_units_g_sq_over_m_sq':G,'contact_to_photon_ratio_coefficient':N*G,'max_p_over_m_certifying_1pct':math.sqrt(.01/(N*G))})
# One-loop running illustration, equally charged light Dirac fermions;
# beta(g)=nf g³/(12pi²), inverse g² grows in IR.
rg=[]
for light in [1,3,27,N]:
 rg.append({'light_Dirac_species':light,'diagonal_loop_charge_sq_sum_over_local_g_sq':light/N,'relative_inverse_coupling_shift_per_ln_scale_for_g1':light/(6*math.pi**2*N)})
print(json.dumps({'N':N,'contact':rows,'one_loop_comparators':rg,'scope':'tree-level Gaussian propagator and supplied light Dirac species count, not observed alpha'},indent=2))
