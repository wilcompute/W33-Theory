"""Focused result regression for common dispersion, exceptional vacuum and memory."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
def get(s):return json.loads((ROOT/'data'/('toe_20261213_'+s+'.json')).read_text())
def test_spin2_and_common_speed():
 a=get('four_direction_spin2');b=get('common_speed_gauge_curvature');c=get('Fisher_traceless_Ward_nogo')
 assert a['physical_polarizations']==2 and a['unique_spatial_zero']
 assert a['leading_cartesian_speed_squared']==[1,1,1]
 assert a['max_Ward_error']<1e-10 and a['max_dispersion_error']<1e-12
 assert b['free_D_squared_error']<1e-12 and b['gauge_covariance_residual']<1e-10
 assert b['continuum_Dirac_tastes']==4 and b['interacting_D_squared_minus_scalar_Frobenius']>1
 assert c['parity_even_two_derivative_Ward_solution']==['0','0'] and c['TT_rank']==2
def test_E6_351_singlets():
 a=get('E6_351_SM_stabilizer');b=get('E6_dual_SM_completion')
 assert (a['SM_generators'],a['SM_singlets_27'],a['SM_singlets_351prime'])==(12,2,5)
 assert b['SM_adjoint_singlet_dimension']==5 and b['rows'][1]['dimension']==12
def test_E6_chiral_kernel():
 a=get('E6_chiral_351_mass_kernel')
 assert a['matter_mass_rank']==12 and a['massless_dimension']==15
 assert a['exact_one_chiral_SM_family']
 assert a['gravitational_hypercharge_anomaly']==a['cubic_hypercharge_anomaly']==0
def test_pure_351_Fflat():
 a=get('E6_351_Fflat_test');b=get('E6_351_Fflat_circle')
 assert a['minimum_stabilizer']==21 and b['exact_stabilizer_dimension']==21
 assert b['exact_matter_mass_rank']==11
def test_coupled_FD_SM():
 a=get('E6_coupled_FD_SM')
 assert a['exact_SM_FD_flat'] and a['stabilizer_dimension']==12
 assert a['matter_mass_rank']==12 and a['matter_massless_dimension']==15
 assert a['hypercharge_weights']=={'1':6,'-3':2,'6':1,'-4':3,'2':3}
def test_higgs_hessian():
 a=get('E6_SM_full_Hessian');b=get('E6_SM_massless_Higgs_weights')
 assert all(r['full_Hessian_rank']==679 and r['physical_Fflat_tangent_dimension']==11 for r in a['rows'])
 assert b['physical_dimension']==11 and b['physical_hypercharge_multiplicities']=={'0':11}
 assert len(b['physical_weight_multiplicities'])==9
def test_norm_sextic():
 a=get('norm_sextic_magnetic_localization')
 assert abs(a['best_beta']-3.3757154)<1e-5 and a['validation_error']<1e-5
 assert all(r['coherent_ratios'][1]<1e-10 and r['max'][1]<1e-6 and r['max'][3]<1e-6 for r in a['rows'])
def test_dyadic_memory():
 a=get('dyadic_memory_theorem')
 assert [r['free_auxiliary_rank'] for r in a['dyadic_rows']]==[4,16,58,214,814,3166]
 assert all(r['exact_auxiliary_rank']==86 for r in a['exact_krylov_checks'] if r['n']==16 and r['U']!=0)
def test_metric_erasure():
 a=get('metric_erasure_transparency')
 assert a['correctable_subsets_by_size']==[1,4,0,0,0]
 assert a['transparent_single_erasure_XZ'] and a['weight_two_Z_on_12']
 assert all(r['correctable']==(len(r['erased'])==1) for r in a['erasure_rows'])
