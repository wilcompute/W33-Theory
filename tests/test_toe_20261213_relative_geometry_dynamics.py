"""Focused regressions for the dynamical relative-geometry research pass."""
from pathlib import Path
from fractions import Fraction as F
import json,numpy as np
ROOT=Path(__file__).resolve().parents[1]
def get(stem):return json.loads((ROOT/'data'/f'toe_20261213_{stem}.json').read_text())
def test_Ward_and_nodal_obstruction():
 a=get('Ward_bimetric_comparator');b=get('BCC_Ward_nodal_obstruction')
 assert a['physical_polarizations']==2 and a['pure_embedding_TT_residual_rank']==2
 assert a['max_Ward_residual']<1e-12 and a['max_conserved_source_exchange_residual']<1e-10
 assert b['generic_nodal_line_Jacobian_rank']==2 and b['intersection_Jacobian_rank']==0
 assert b['projected_forward_common_phase_zero_index']==4
def test_exact_loop_information_metric():
 a=get('native_loop_information_metric');b=get('order10_exact_shear')
 I=2*F(b['mean_loop_tensor_norm_squared'])/35
 assert F(a['exact_Fisher_information'])==I==F(31829023079,2532484845)
 assert F(a['scalar_gradient_energy_coefficient'])==21*I/4
 assert abs(a['sample_Fisher']-float(I))<3*a['standard_error']
 for x in a['rows']:
  assert x['KL']>=-1e-14
  if x['s']==x['r']:assert abs(x['KL'])<1e-14
  else:assert abs(x['ratio_to_sample_Fisher']-1)<.005
def test_cubic_and_Fflat():
 a=get('E6_cubic_channels');b=get('E6_Fflat_adjoint_condensation')
 assert a['cubic_monomials_by_singlet_count']=={'0':32,'3':1,'1':12}
 assert a['family_determinant']=='f0*f1*f2'
 assert [x['adjoint_Hessian_rank'] for x in a['mass_rows']]==[24,8,16,24]
 assert b['toric_family_complex_dimension']==5
 assert all(x['full_Hessian_rank']==10 and x['F_flat_tangent_dimension']==17 for x in b['rows'])
 assert all(x['compact_centralizer_D_flat'] for x in b['rows'])
def test_relative_Wilson_and_metric():
 a=get('relative_Wilson_products');b=get('magnetic_metric_deformation')
 assert a['rows'][0]['rank']==6 and all(x['rank']==9 for x in a['rows'][1:])
 assert max(x['projection_residual'] for x in a['rows'])<1e-7
 assert abs(a['small_shift_singular_value_over_delta'][0]-4.54)<.01
 assert b['rows'][-1]['singular_value_ratio']<.7
 assert max(x['trace_residual'] for x in b['rows'])<1e-7
def test_interacting_memory():
 a=get('interacting_quantum_memory')
 assert a['exact_auxiliary_rank_U_zero']==4 and a['exact_auxiliary_rank_all_nonzero_U']==5
 assert a['reachable_minor']=='4*U'
 assert [x['auxiliary_dimension'] for x in a['rows']]==[4,5,5,5]
 assert max(x['max_reconstruction_error'] for x in a['rows'])<1e-10
def test_two_fermion_gauge_energy_and_erasure():
 a=get('H27_two_fermion_energy')
 assert a['physical_dimension']==74358 and a['mobile_fermions']==2
 rows=a['energy_rows']
 assert 3.9<rows[0]['total_energy_drift']/rows[1]['total_energy_drift']<4.1
 assert all(x['gauge_residual']<1e-12 and x['antisymmetry_residual']<1e-12 for x in rows)
 assert max(a['metric_recovery_residuals'])<1e-12
 assert abs(a['two_carrier_environment_trace_distance']-1)<1e-12

def test_full_E6_moment_map():
 a=get('E6_full_moment_map')
 assert a['full_infinitesimal_cubic_stabilizer_dimension']==78
 assert all(F(x['witness_moment'])!=0 and x['vectorlike_full_moment_zero'] for x in a['rows'])
