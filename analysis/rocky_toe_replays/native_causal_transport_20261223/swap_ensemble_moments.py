"""Exact velocity moments of static SWAP-carrier ensemble weighted by modular vacuum."""
from fractions import Fraction as F
from pathlib import Path
import json
x=json.load(open('prior_ground_count.json'))
P=F(x['rows'][0]['mask_count']*x['rows'][0]['modular_certificate_basis_states_per_mask'],x['total_ground_basis_states'])
mom=[]
for k in range(1,4):
 E=(3*F(7,225)**k+2*F(7,900)**k)/7
 mom.append({'order':2*k,'missing_class':str(E),'mixed_vacuum':str(E*P),'mixed_value':float(E*P)})
r={'missing_ground_probability':str(P),'propagating_carrier_probability':str(P*F(5,7)),'propagating_carrier_probability_numeric':float(P*F(5,7)),'propagating_bands_per_missing_class':5,'localized_bands_per_missing_class':2,'localized_bands_per_face_class':7,'native_speed_sq_moments':mom,'mean_covariance_per_axis':str(P*F(7,900)),'sixth_angular_relative_harmonic':'1/10','scope':'kinematic one-round SWAP ensemble; not coherent Hamiltonian quasiparticle mass or photon pole'}
print(json.dumps(r,indent=2))
