"""Test if the local unit-term minima can coexist on all 72 six-cliques."""
from toe_20261218_anneal import B,weights,np,idx,combinations,Path,json
from ortools.sat.python import cp_model
def sixers(t,S):
    if len(t)==6:
        yield t
        return
    for i in S:
        yield from sixers(t+[i],[j for j in S if j>i and (i,j) in idx])
m=cp_model.CpModel()
X=[m.new_bool_var('e'+str(i)) for i in range(216)]
done={0}
while len(done)<27:
    for (i,j),k in idx.items():
        if (i in done)!=(j in done):
            done.update([i,j]);m.add(X[k]==0)
rows=[]
for V in sixers([],list(range(27))):
    a=[idx[tuple(sorted(e))] for e in combinations(V,2)]
    sel=np.isin(B,a).all(1)
    x=np.ones((1024,216),dtype=np.int8)
    x[:,a[5:]]=1-2*((np.arange(1024)[:,None]>>np.arange(10))&1)
    E=(weights[sel]*np.prod(x[:,B[sel]],axis=2)<0).sum(1)
    y=[]
    for i,j in combinations(V[1:],2):
        z=m.new_bool_var('t')
        m.add_bool_xor([X[idx[V[0],i]],X[idx[V[0],j]],X[idx[i,j]],z.Not()])
        y.append(z)
    rows.append(m.new_bool_var('bad'))
    m.add_allowed_assignments(y,((1-x[E==15][:,a[5:]])//2).tolist()).only_enforce_if(rows[-1].Not())
assert len(rows)==72
for q in rows:m.add(q==0)
from collections import Counter
class Collect(cp_model.CpSolverSolutionCallback):
    def __init__(self):
        super().__init__()
        self.hist=Counter()
    def on_solution_callback(self):
        x=np.array([self.value(q) for q in X])
        w=weights*(1-2*(x[B].sum(1)%2))
        self.hist[int((w==-4).sum())]+=1
s=cp_model.CpSolver()
s.parameters.enumerate_all_solutions=True
s.parameters.num_search_workers=1
s.parameters.max_time_in_seconds=100
cb=Collect()
status=s.solve(m,cb)
print(s.status_name(status),cb.hist)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(status=s.status_name(status),histogram=cb.hist))+'\n')
