"""Exact rational axis filter, norm bounds and source-residue mismatch."""
import sympy as s,json,math
rows=[]
m=s.symbols('m')
for j in range(1,8):
 pts=[(i,-1 if i==-j else 1 if i==j else 0) for i in range(-j,j+1)]
 poly=s.factor(s.interpolate(pts,m));assert s.degree(poly,m)==2*j-1
 even=s.factor(s.interpolate([(i,abs(int(v))) for i,v in pts],m));assert s.degree(even,m)==2*j
 # Exact normalization of helicity polynomial on J eigenvalues
 target=m*s.prod(m*m-i*i for i in range(1,j))/(j*s.prod(j*j-i*i for i in range(1,j)))
 assert s.expand(poly-target)==0
 rows.append({'spin':j,'odd_filter_polynomial_on_axis':str(poly),'even_projector_polynomial_on_axis':str(even),'minimal_odd_degree':2*j-1,'minimal_even_degree':2*j,'canonical_curvature_energy_ir_power':-(2*j-2),'local_curvature_static_susceptibility_ir_power':2*j-2,'local_curvature_positive_frequency_residue_ir_power':2*j-1,'min_local_energy_norm_for_unit_speed':[{'L':L,'lower_bound':(2*math.sin(math.pi/L))**(-(2*j-2))} for L in [8,16,32,64,256]]})
print(json.dumps(rows,indent=2))
