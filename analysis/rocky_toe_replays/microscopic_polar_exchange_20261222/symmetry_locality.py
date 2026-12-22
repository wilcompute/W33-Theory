"""Exact obstruction numbers for bounded-degree faithful covariance."""
from sympy import primerange,factorint
import json
R=[]
for ell_ in primerange(3,32):
 ell=int(ell_);N=2**ell-1;ps=[int(p) for p in factorint(N)]
 assert all(p>ell and (p-1)%ell==0 for p in ps)
 R.append({'ambient_polar_rank':ell+2,'fixed_reference_hyperplane_dimension':ell,'Singer_order':N,'prime_divisors':ps,'minimum_required_degree_at_least':max(ps)})
print(json.dumps(R,indent=2))
