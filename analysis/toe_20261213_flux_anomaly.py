"""Exact index/anomaly ledger for a single SU3 flux factor in E6 trinification."""
import itertools as it,json,sys
from collections import Counter
from pathlib import Path
# Rep labels 1,3,-3,8 for singlet,fundamental,conjugate,adjoint.
dim={1:1,3:3,-3:3,8:8};cub={1:0,3:1,-3:-1,8:0}
R27=[(3,-3,1),(1,3,-3),(-3,1,3)]
Rbar=[tuple(-v if abs(v)==3 else v for v in t) for t in R27]
R78=[(8,1,1),(1,8,1),(1,1,8),(3,3,3),(-3,-3,-3)]
def conj(a):return tuple(-v if abs(v)==3 else v for v in a)
def spectrum(branch,b):
 out=Counter()
 for u,v,w in branch:
  n=b*cub[u]
  if n>0:out[(v,w)]+=n
  if n<0:out[conj((v,w))]+=-n
 return out
def anomaly(s):return [sum(n*cub[a]*dim[b] for (a,b),n in s.items()),sum(n*dim[a]*cub[b] for (a,b),n in s.items())]
def trace6(branch):
 # H=diag(1,-1,0) in internal factor, adjoint weights 0,0,2,-2,1,-1,1,-1.
 t6={1:0,3:2,-3:2,8:132}
 return sum(t6[u]*dim[v]*dim[w] for u,v,w in branch)
out={}
for name,branch in [('27',R27),('27bar',Rbar),('78',R78)]:
 s=spectrum(branch,1);out[name]=dict(spectrum={str(k):v for k,v in s.items()},anomaly=anomaly(s),trace_H6=trace6(branch))
assert out['27']['anomaly']==[-1,-1] and out['27bar']['anomaly']==[-1,-1] and out['78']['anomaly']==[6,6]
assert [out[k]['trace_H6'] for k in ['27','27bar','78']]==[12,12,168]
s=Counter({k:6*v for k,v in spectrum(R27,1).items()})+spectrum(R78,1)
assert anomaly(s)==[0,0] and 6*trace6(R27)+trace6(R78)==240
out['minimal_positive_4D_anomaly_cancellation']=dict(spectrum={str(k):v for k,v in s.items()},anomaly=anomaly(s),trace_H6=240)
# Signed total n=n27+n27bar, m=n78: -n+6m=0 and 12n+168m=0 force both zero.
out['signed_constraint_determinant']=-168-72
assert out['signed_constraint_determinant']==-240
print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
