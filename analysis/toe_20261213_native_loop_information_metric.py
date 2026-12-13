"""Native loop information metric: positive relative stiffness and uniform-strain degeneracy."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_order10_metric_momentum.py').read_text().split('base=coeff(w1[edges])')[0])
from fractions import Fraction as F
from scipy.special import logsumexp
import json
# Exact Fisher information from previous weighted census, W(E8) isotropy.
mean_norm=F(222803161553,1012993938);I=2*mean_norm/35
score=np.sum(w1[edges],axis=1);center=score-score.mean()
sample=float(np.mean(center**2));se=float(np.std(center**2,ddof=1)/np.sqrt(Nsample))
assert abs(sample-float(I))<5*se
# Positive conductance probability on the exact local nine-cycle loop ensemble.
# Normalization makes comparison of two geometries independent of the
# unnormalized determinant's negative shear curvature.
def logprob(s):
 from scipy.linalg import expm
 w=1+lift(expm(s*F0)-np.eye(9))
 assert w.min()>0
 logw=np.log(w[edges]).sum(axis=1);return logw-logsumexp(logw)
def KL(p,q):return float(np.exp(p)@(p-q))
rows=[]
for s,r in [(0,0),(.001,0),(.005,0),(.01,0),(.02,0),(.005,-.005),(.015,.005),(.02,.02)]:
 p,q=logprob(s),logprob(r);v=KL(p,q);assert v>=-1e-15
 rows.append(dict(s=s,r=r,KL=v,quadratic_prediction=float(I)*(s-r)**2/2,
 ratio_to_sample_Fisher=None if s==r else v/(sample*(s-r)**2/2)))
# Exact relative information cost vanishes for any identical distributions;
# homogeneous configuration on all vertices has zero nearest-neighbor cost.
# For scalar shear amplitude and unordered crystal edges, longwave gradient
# energy density = (21/4) I |grad s|² with averaged native second moment 21P.
out=dict(exact_Fisher_information=str(I),Fisher_decimal=float(I),exact_KL_relative_quadratic_coefficient=str(I/2),sample_Fisher=sample,standard_error=se,
 rows=rows,scalar_gradient_energy_coefficient=str(21*I/4),
 scope='Positive relative KL of supplied normalized native ten-loop weights, exact Fisher coefficient from census, 120000-loop numerical validation. This is a new proposed information-geometric action, not the previously derived log determinant and not an established physical law. Common homogeneous strain costs zero in relative or neighboring-distribution action. Full metric covariance, nonlinear spacetime dynamics and spin-two constraints remain unproved.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_native_loop_information_metric.json').write_text(json.dumps(out,indent=2))
