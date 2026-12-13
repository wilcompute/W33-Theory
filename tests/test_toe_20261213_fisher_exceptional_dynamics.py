"""Focused result regressions for Fisher curvature and exceptional dynamics."""
from pathlib import Path
import json
from fractions import Fraction as F
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
def get(s):return json.loads((ROOT/'data'/('toe_20261213_'+s+'.json')).read_text())
def test_full_fisher():
 a=get('Fisher_curvature_Ward')
 c=F(31829023079,5064969690)
 assert a['exact_rank']==35 and abs(a['exact_Fisher_eigenvalue']-float(c))<1e-12
 assert len(a['sample_eigenvalues'])==35
 assert max(abs(np.array(a['sample_eigenvalues'])/float(c)-1))<.08
 assert all(r['sectional_curvature']<0 for r in a['sectional_curvatures'] if r['commutator_norm']>0)
def test_staggered_ward():
 a=get('staggered_spin2_Ward')
 assert a['unique_spatial_zero_mod_reciprocal'] and a['euclidean_rank']==6
 assert a['ward_max_residual']<1e-10 and a['native_cartesian_leading_speed_squared_eigenvalues']==[1,4,4]
def test_mass_deformed_E6():
 a=get('E6_mass_deformed_vacuum')
 assert a['full_superpotential_Hessian_rank']==28 and a['gauge_orbit_dimension']==26
 assert a['physical_Fflat_tangent_dimension']==0 and a['stabilizer_dimension']==52
 assert sum(a['Hessian_eigenvalues'].values())==54 and a['Hessian_eigenvalues']['0']==26
def test_magnetic_vacua_and_seesaw():
 a=get('magnetic_C3_Wilson_vacuum');b=get('magnetic_seesaw_parity')
 assert a['C3_invariant_Higgs_dimension']==6 and a['validation_error']<5e-6
 assert all(r['hierarchy_hits']==0 for r in a['rows'])
 assert b['rows'][0]['Dirac_ratios'][-1]<1e-7
 assert b['rows'][0]['seesaw_ratios'][-1]<1e-7
 for r in b['rows'][1:]:
  assert 7<r['light_Dirac_over_delta_squared']<8
  assert 100<r['light_seesaw_over_delta_fourth']<125
def test_bounded_radial_vacuum():
 a=get('bounded_magnetic_radial_vacuum');s=a['shape_optimizations']
 assert s['concentrated']['Yukawa_ratios'][-1]<1e-6
 assert s['a0']['a0_energy']<s['concentrated']['a0_energy']
 assert s['threshold']['critical_a']>s['concentrated']['critical_a']
 assert all(r['Yukawa_ratios'][1]>.7 for r in a['radial_potential_rows'] if r['Yukawa_ratios'])
 assert a['validation_max_moment_error']<.001
def test_memory_scaling():
 a=get('cycle_memory_scaling')
 assert [r['exact_auxiliary_rank'] for r in a['rows'] if r['U']==0]==[4,8,16,22,34]
 assert [r['exact_auxiliary_rank'] for r in a['rows'] if r['U']==1]==[5,11,22,32,49]
 assert [r['exact_auxiliary_rank'] for r in a['rows'] if r['U']==3]==[5,11,22,32,49]
def test_distributed_energy():
 a=get('distributed_metric_energy_current');J=np.array(a['current_matrix'])
 assert a['physical_dimension']==2376 and a['metric_qubits']==2
 assert a['total_energy_residual']<1e-10 and a['continuity_residual']<1e-7
 assert a['gauge_residual']<1e-10 and a['antisymmetry_residual']<1e-10
 assert np.max(abs(J+J.T))<1e-12
 assert np.max(abs(J.sum(1)-a['local_energy_derivative']))<1e-7
