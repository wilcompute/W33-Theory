"""Search for compatible local transpositions. Solver bound is diagnostic."""
from ortools.sat.python import cp_model
from itertools import combinations
from pathlib import Path
import json
links=json.loads(Path(__file__).with_name('toe_20261218_schlafli_transport.json').read_text())['links']
P=list(combinations(range(5),2))
m=cp_model.CpModel()
X=[[m.new_bool_var(f'x{i}_{a}') for a in range(10)] for i in range(27)]
for row in X:m.add_exactly_one(row)
score=[]
for i,j,h in links:
    if i>=j:continue
    terms=[]
    for a,(k,l) in enumerate(P):
        b=P.index(tuple(sorted((h[k],h[l]))))
        z=m.new_bool_var(f'z{i}_{j}_{a}')
        m.add(z<=X[i][a]);m.add(z<=X[j][b])
        m.add(z>=X[i][a]+X[j][b]-1)
        terms.append(z)
    m.add_at_most_one(terms)
    score.extend(terms)
seed=[1,4,7,8,8,6,8,7,8,6,0,0,0,0,3,0,3,4,8,4,0,3,9,9,8,8,1]
for i,row in enumerate(X):
    for a,x in enumerate(row):m.add_hint(x,int(a==seed[i]))
m.maximize(sum(score))
s=cp_model.CpSolver();s.parameters.max_time_in_seconds=90;s.parameters.num_search_workers=4
status=s.solve(m)
assert status in (cp_model.OPTIMAL,cp_model.FEASIBLE)
record=dict(choice=[next(j for j,x in enumerate(row) if s.value(x)) for row in X],value=s.objective_value,bound=s.best_objective_bound)
print(record)
Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
