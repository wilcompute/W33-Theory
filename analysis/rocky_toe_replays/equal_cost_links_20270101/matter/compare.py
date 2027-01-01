from pathlib import Path
import json
from fractions import Fraction as F
a=json.load(open(Path(__file__).with_name('exact.json')));b=json.load(open(Path(__file__).with_name('cubic.json')))
checks=0
assert a['triples']==b['triples']
for q in b['modular']:
 p=q['p'];exact=[F(x) for x in a['modular'][0]['values']];e=exact[q['base']];assert e.numerator%p
 exact=[x/e for x in exact]
 assert all(x.denominator%p and x.numerator*pow(x.denominator,-1,p)%p==v for x,v in zip(exact,q['values']))
 checks+=len(exact)
assert checks==684
print('684 exact modular comparisons passed')
