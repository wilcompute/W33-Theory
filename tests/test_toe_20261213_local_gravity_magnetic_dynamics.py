"""Focused regressions for order-ten local gravity and magnetic/dynamical comparators."""
from pathlib import Path
from fractions import Fraction as F
import json,numpy as np
ROOT=Path(__file__).resolve().parents[1]
def get(name):return json.loads((ROOT/'data'/f'toe_20261213_{name}.json').read_text(encoding='utf-8'))
def test_exact_local_census_and_shear():
 a=get('order10_census');b=get('order10_exact_shear')
 assert a['half_path_count']==84**5 and a['half_path_orbits']==30791
 assert a['rooted_order10_local_nine_cycle_walks']==22691064211200
 assert a['exterior_trace_order10_per_vertex']==b['local_trace_order10']==204219577900800
 c=F(10,8)+(F(b['mean_loop_tensor_norm_squared'])-10*F(1715,72))/35
 assert c==F(b['mean_loop_shear_coefficient'])==F(3690302579,5064969690)
 assert c*b['local_trace_order10']==F(b['total_trace_shear_coefficient'])==148792999985280
def test_all_short_holonomy_classes():
 ns={'__file__':str(ROOT/'analysis'/'toe_20261212_covariant_simplex_spectrum.py')}
 exec((ROOT/'analysis'/'toe_20261212_covariant_simplex_spectrum.py').read_text().split('\nI9=')[0],ns)
 X,R,perms=ns['X'],ns['R'],ns['perms'];a=get('local_holonomy_classes')
 seen=set()
 for w in a['witnesses']:
  v=0;z=np.zeros(9,int);M=np.eye(9,dtype=np.int64)
  for r in w['roots']:
   assert X[v,r]
   z+=X[v,r]*R[r];M=(9*np.eye(9,dtype=np.int64)-np.outer(R[r],R[r]))@M;v=int(perms[r,v])
  p=np.argmax(M,axis=0);assert v==0 and not z.any()
  assert np.array_equal(M,9**w['length']*np.eye(9,dtype=np.int64)[:,p])
  rem=set(range(9));parts=[]
  while rem:
   j=min(rem);k=0
   while j in rem:rem.remove(j);j=int(p[j]);k+=1
   parts.append(k)
  typ=tuple(sorted(parts,reverse=True));assert typ==tuple(w['cycle_type']) and w['length']<=9
  seen.add(typ)
 assert len(seen)==29 and (9,) not in seen and a['missing_classes']==[[9]]
def test_metric_momentum():
 a=get('order10_metric_momentum')
 assert a['sample_count']==120000
 assert abs(a['homogeneous_sample_mean']-a['homogeneous_exact'])<3*a['homogeneous_standard_error']
 for x in a['finite_q_rows']:
  assert x['force_balance_residual']<1e-6 and x['divided_by_q_squared']>5*x['standard_error_over_q_squared']
def test_magnetic_vacuum_comparators():
 a=get('magnetic_higgs_vacuum');b=get('magnetic_two_sector_vacua')
 assert a['charge2_basis_rank']==12 and a['charge4_product_rank']==48
 assert abs(a['best_quartic']-a['validation_quartic'])<1e-6
 assert a['relative_singular_values_min'][2]>.57
 assert all(row['hierarchy_hits']==0 for row in b['rows'])
def test_centralizer_and_intertwiner():
 a=get('trinification_magnetic_intertwiner');b=get('E6_H27_centralizer')
 assert a['common_intertwiner_rank']==27 and a['E6_Schrodinger_copies']==9
 assert b['exact_centralizer_dimension']==8 and F(b['Killing_determinant'])!=0
 assert b['multiplicity_rep_Casimir_eigenvalues']=={'1':8,'0':1}
 assert b['singlet_cubic_unnormalized']=='f0*f1*f2'
def test_perfect_memory_and_quantum_links():
 a=get('joint_perfect_memory');b=get('H27_quantum_links_metric')
 assert a['native_two_eliminated_mode_squared_frequencies']==[84,86]
 assert a['boundary_memory_residue_eigenvalues']==[101,65]
 assert max(r['joint_schur_error'] for r in a['joint_space_time_refinement'])<1e-12
 assert b['pure_gauge_invariant_dimension']==2835 and b['physical_dimension_with_mobile_location_and_metric']==314928
 for r in b['rows']:
  assert abs(r['normalization']-1)<1e-12 and r['gauge_residual']<1e-12 and r['metric_erasure_recovery_residual']<1e-12
