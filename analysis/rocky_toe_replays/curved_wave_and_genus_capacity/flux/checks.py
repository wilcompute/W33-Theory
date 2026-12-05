"""Directed log-tilt identity and comparison with independent exact L2 replays."""
from fractions import Fraction
from compare import load,infer
from pathlib import Path
import numpy as np
# A bias with exp(b) rationals checks the two opposite acceptance flows,
# including a bottleneck for rejection. q is the grow proposal weight times old mass.
for p,q,B,C in [(2,8,1,6),(7,3,2,3),(18,1,5,1),(1,18,1,5)]:
    f=Fraction(q*B)*min(1,Fraction(p*C,q*B))
    b=Fraction(p*C)*min(1,Fraction(q*B,p*C))
    assert f==b
print('opposite lifted edge acceptance flows identical after exact tilt')
truth={
'straight':[[1.9172652351532442,5.349091872914368],[.9088771992476558,3.308114183145721],[.8429660321279648,3.1677405138397514],[.835661743776663,3.154367829955184]],
'bend':[[.8152190593564931,3.908856673090195],[.8467306929329164,3.1841930270344365],[.8370145310692186,3.1528018070190096],[.83510601435471,3.1525944535317096]]}
for s,t in truth.items():
    q=[r for r in load('exact.jsonl') if r['source']==s]
    v,c,_=infer(q)
    residual=(v-np.asarray(t))/np.sqrt(np.diag(c).reshape(4,2))
    print(s,'max exact-transfer discrepancy',np.max(abs(residual)),'late',residual[-1])
    assert np.max(abs(residual))<3
