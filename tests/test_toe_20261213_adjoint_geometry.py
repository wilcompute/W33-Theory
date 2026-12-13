"""Focused output regressions for the 2026-12-13 adjoint/geometry research pass."""
import json,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(n):return json.loads((ROOT/'data'/('toe_20261213_'+n+'.json')).read_text())
def test_adjoint_zero_branch():
 a=load('E6_adjoint_exact_vacuum');b=load('E6_adjoint_Hessian_splitting')
 assert a['exact_FD_flat'] and a['stabilizer_dimension']==12 and a['matter_mass_rank']==12
 assert [r['physical_massless_dimension'] for r in b['rows']]==[11,21]
def test_exact_doublet_split():
 a=load('E6_exact_doublet_triplet_split')
 assert a['full_Hessian_rank']==753 and a['physical_massless_dimension']==15
 assert a['exact_doublet_pair'] and a['all_color_triplet_Higgs_massive']
 assert abs(a['lambda27_numeric']-math.sqrt(33223801/12525975))<1e-12
def test_spectral_rank():
 a=load('E6_split_prime_certificate');b,c=a['rows']
 assert a['split_prime']==10559 and b['full_Hessian_rank']==753
 assert c['full_Hessian_rank']==764 and c['physical_massless_dimension']==4
 assert set(c['physical_weights'])=={'(0, 0, 1, 3)','(0, 0, 1, -3)','(0, 0, -1, 3)','(0, 0, -1, -3)'}
def test_shifted_cartan():
 a=load('shifted_Cartan_Wilson')
 assert a['TT_rank']==2 and a['shifted_Leibniz'] and a['exterior_nilpotency']
 assert a['nonlinear_Bianchi_residual']<1e-12 and a['affine_gauge_covariance_residual']<1e-12
 assert a['Wilson_components']==4 and a['Wilson_unique_zero'] and a['Wilson_dispersion_matches_through_order4']
def test_native_top_form():
 a=load('native_top_form_trace')
 assert a['top_form_closure'] and abs(a['integrated_FF'])<1e-10 and a['local_FF_norm']>1
 assert a['compensator_gauge_residual']<1e-10 and abs(a['compensator_action'])>0.1
def test_gauge_wilson():
 a=load('gauge_covariant_Wilson')
 assert a['free_zero_multiplicity']==12 and a['free_spectrum_residual']<1e-12
 assert a['gauge_covariance_residual']<1e-12 and a['flat_link_spectrum_difference']<1e-12
def test_three_center_chain():
 a=load('three_center_flavor_chain')
 for r in a['rows'][:4]:
  assert .51<r['up_middle_over_epsilon']<.54 and .21<r['up_light_over_epsilon2']<.23
  assert r['up'][2]>0 and r['down'][2]>0
def test_protected_causal_memory():
 a=load('protected_causal_memory')
 assert a['numerical_memory_Krylov_dimension']==18 and a['all_single_loss_pairs']==16
 assert max(r['both_opposite_norm'] for r in a['path_order_rows'][:4])<1e-12
 assert a['path_order_rows'][4]['both_opposite_norm']>0
 assert max(r['absolute_error'] for r in a['memory_kernel_rows'])<1e-10
 assert a['max_logical_intertwiner_residual']<1e-12 and a['metric_ZZ_expectation_residual']<1e-12
if __name__=='__main__':
 for name,fun in list(globals().items()):
  if name.startswith('test_'):fun();print(name,'PASS')
