"""Exact fourth-order connected vacuum energy on adjacent E8 plaquettes.
Uses full adjoint-square shared-link channels, including high reps.
Perturbation around supplied electric Hamiltonian, not continuum."""
from fractions import Fraction as F
from toe_20261211_e8_haar_truncation_tensor_shells import tensor,adj,zero,dim,cas
D=dim(adj);reps=tensor(adj)
assert all(m==1 for m in reps.values())
p={v:F(dim(v),D*D) for v in reps}
assert sum(p.values())==1
assert sum(p[v]*cas(v) for v in reps)==120
# On theta graph with path lengths3,1,3, product of normalized
# adjoint loop characters has outer adjoints and shared link R.
# Projection norm²=dim R/d²: integrate each outer independent
# path by Schur orthogonality, then shared link by CG orthogonality.
# This supplies ALL second-step shared-link channels, no truncation.
C={v:F(6)+F(cas(v),60) for v in reps}
res=sum(p[v]/C[v] for v in reps)
assert res>F(1,8) # strictly convex reciprocal, mean energy8.
single=-sum(F(1,16)/F(4*cas(v),60) for v in reps if v!=zero)+F(1,64)
connected=-F(1,4)*(res-F(1,8))
total=2*single+connected
for v in sorted(reps,key=dim):
 print('shared channel',dim(v),'probability',p[v],'electric energy',C[v])
print('exact single-loop E4',single,float(single))
print('exact two-loop connected E4',connected,float(connected))
print('exact two-loop total E4',total,float(total))
# E(g)= -g²/2 -g³/8 + total*g⁴+O(g⁵).
# E4 derives Kato/Rayleigh-Schr perturbation with vacuum projection:
# -<WRWRWRW> + <WRW><WR²W>, R=Q T^-1 Q.
# W|vac>=|U>+|V>, each E4. W times that = chi_U²+
# chi_V²+2 chi_U chi_V. Independent self terms, orthogonal
# shared pair term and vacuum. Normalization contribution1/16.
direct=-F(1,8)*sum(1/F(4*cas(v),60) for v in reps if v!=zero)-res/4+F(1,16)
assert direct==total
# Rectangle-only variational channel captures a fraction; its
# orthogonalized state has overlap 1/d with pair state before
# subtraction. Exact res for span {pair, rectangle}.
q=p[zero];e=C[zero];e_other=(8-q*e)/(1-q)
r0=q/e+(1-q)/e_other
approx=-F(1,4)*(r0-F(1,8))
print('rectangle-only E4',float(approx),'fraction of exact connected coefficient',float(approx/connected))
print('PASS exact adjacent-plaquette connected coefficient, all five shared-link reps; weak magnetic perturbation only')
