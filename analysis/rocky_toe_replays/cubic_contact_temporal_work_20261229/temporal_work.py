"""Combine the exact quantum-switch Choi Flag with finite bath resource law."""
from math import log, exp, lgamma
import json,pathlib
P=pathlib.Path(__file__).parent
h=lambda p: -p*log(p)-(1-p)*log(1-p)
def pcharge(n,beta,E,R):
 p=1/(1+exp(beta));out=0
 for m in range(n+1):
  prob=exp(lgamma(n+1)-lgamma(m+1)-lgamma(n-m+1)+m*log(p)+(n-m)*log(1-p))
  if m<E:continue
  ratio=1.
  for j in range(E):ratio*= (m-j)/(n-m+j+1)
  out+=prob*min(1,R*ratio)
 return out
# state has nine orthogonal Bell branches with independent pure flag vectors:
# global spectrum uniform on 9 dimensions of 18. Tracing both Bell indices
# down to one data qutrit leaves I_3/3 times control spectrum (2/3,1/3).
# flag +/- projection dephases branch records, four branches random.
Fglobal=log(2)
Flocal=log(2)-h(1/3)
Fmeasured=log(2)-(4/9)*h(3/4)
Fplus=log(9)+5/6*log(1/6)+1/6*log(1/24)
Fminus=log(9/4)
assert abs(Fmeasured-(Fglobal-h(1/3)+2/3*Fplus+1/3*Fminus))<1e-12
out={"global_rank_deficit_nats":Fglobal,"local_flag_and_carrier_nats":Flocal,"dephased_joint_nats":Fmeasured,"minus_branch_nats":Fminus,"plus_branch_nats":Fplus,"p_minus":1/3,
"battery_gap1_beta1":[{"n":n,"full":pcharge(n,1,1,2),"minus_conditional":pcharge(n,1,1,9/4),"uninformed":pcharge(n,1,1,1)} for n in [8,64,512,4096]]}
print(json.dumps(out,indent=2));(P/'temporal_work.json').write_text(json.dumps(out,indent=2)+'\n')
