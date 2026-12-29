"""Exact projective gauge-code geometry in a 27-dimensional mixed register."""
import itertools as it,json,pathlib,math
from fractions import Fraction as F
P=pathlib.Path(__file__).parent
labels=list(it.product(range(3),repeat=2))
directions=[(1,0),(0,1),(1,1),(1,2)]
# Joint eigenlabels of X9^3,Z9^3. 3-dimensional second oscillator is unrestricted.
codes=[{(a,b,k) for a,b in labels if (u*a+v*b)%3==0 for k in range(3)} for u,v in directions]
assert [len(s) for s in codes]==[9]*4
shared=set.intersection(*codes);assert len(shared)==3
assert all(len(a&b)==3 for a,b in it.combinations(codes,2))
total=set.union(*codes);assert len(total)==27
rho={x:sum(F(1,36) for s in codes if x in s) for x in total}
from collections import Counter
counts=Counter(rho.values());assert counts=={F(1,9):3,F(1,36):24}
# Commuting density matrices: exact optimum discrimination achieved by measuring joint labels,
# selecting one compatible code uniformly. Upper bound max prior density for each label.
success=sum(max(F(1,36) if x in s else F(0) for s in codes) for x in total)
unambiguous=sum(F(1,36) for x in total if sum(x in s for s in codes)==1)
assert success==F(3,4) and unambiguous==F(2,3)
entropy=-sum(float(v)*math.log(float(v)) for v in rho.values())
out={'code_dimension':9,'common_dimension':3,'pair_intersection':3,'span_dimension':27,'absolute_multiplicities':{'1/9':3,'1/36':24},'optimal_context_guess':str(success),'unambiguous_context_guess':str(unambiguous),'label_inaccessible_free_energy_nats':math.log(27)-entropy,'label_accessible_conditional_free_energy_nats':math.log(3),'mutual_information_nats':(2/3)*math.log(4)}
(P/'gauge_codes.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
