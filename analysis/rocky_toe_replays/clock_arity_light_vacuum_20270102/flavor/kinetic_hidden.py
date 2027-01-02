"""Relative metric necessity and hidden Abelian screening/threshold controls."""
import json,math
from fractions import Fraction as F
import numpy as np
# PDG 2024/2025 nuclear beta value, benchmark only, not compactification fit.
v=F(97367,100000);rel_det=1-v*v;cond=(1+v)/(1-v)
# Extremizer: 2x2 normalized Gram with equal diagonal.
K=np.array([[1,float(v)],[float(v),1]])
rng=np.random.default_rng(13);nchecks=0;worst=0
for delta in [.1,.5,.9,.97367]:
 for _ in range(500):
  A=rng.normal(size=(3,3));U=np.linalg.qr(A)[0];eig=1+delta*rng.uniform(-1,1,3);G=U@np.diag(eig)@U.T
  corr=abs(G[0,2])/math.sqrt(G[0,0]*G[2,2]);assert corr<=delta+1e-13;worst=max(worst,corr/delta);nchecks+=1
# Prior hidden gauge-only fixed R. Charges ±1 spinor16, ±2 singlet, vector neutral.
Rs=79/142+math.sqrt(8506)/1704
matter=[(16,1,4,Rs),(16,-1,4,Rs),(1,2,2,2/3),(1,-2,2,2/3),(9,0,2,149/142-math.sqrt(8506)/213)]
u1=sum(dim*q*q*n for dim,q,n,R in matter)
ana1=sum(dim*q*n for dim,q,n,R in matter);ana3=sum(dim*q**3*n for dim,q,n,R in matter)
mix=sum(q*n*(2 if dim==16 else 1 if dim==9 else 0)for dim,q,n,R in matter)
tau=-3*sum(dim*q*q*n*(R-1)for dim,q,n,R in matter)
assert ana1==ana3==mix==0
print(json.dumps(dict(Vud_benchmark=str(v),min_relative_spectral_deformation=float(v),normalized_2x2_determinant=str(rel_det),normalized_2x2_determinant_numeric=float(rel_det),min_relative_condition=float(cond),extremizer_eigenvalues=np.linalg.eigvalsh(K).tolist(),metric_checks=nchecks,max_sample_fraction_of_bound=worst,hidden_U1_screening_index=u1,hidden_U1_anomalies=[ana1,ana3,mix],hidden_candidate_IR_tau_FF=tau),indent=2))
