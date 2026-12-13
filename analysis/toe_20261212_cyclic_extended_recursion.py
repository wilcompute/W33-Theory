"""Extend prior exact formal deformation, with recurring paired correction map."""
from pathlib import Path
import json
p=Path(__file__).with_name('toe_20261212_quintic_correction_freedom.py')
exec(p.read_text(encoding='utf-8').split('a,b,ker=cases[0]')[0])
a,b,ker=cases[0];A1=initial(a,b,ker[0]);order=[{},A1]
for n in range(2,5):order.append(prim(obs_at(order,n)))
cols=[];bs=[]
for ij in A1:
    for v in bases(*ij):
        Q={ij:v};bs.append(({},Q))
        cols.append(vec(addmat((1,mulmat(A1,Q)),(1,mulmat(Q,A1)))))
for ij in [(1,2),(2,1)]:
    for v in bases(*ij):
        Q={ij:v};C=prim(addmat((1,mulmat(A1,Q)),(1,mulmat(Q,A1))))
        bs.append((Q,C))
        cols.append(vec(addmat((1,mulmat(A1,C)),(1,mulmat(C,A1)),(1,mulmat(order[2],Q)),(1,mulmat(Q,order[2])))))
# Reuse saved successful corrections at orders5 and8, then solve new orders.
saved=json.loads((Path(__file__).resolve().parents[1]/'data/toe_20261212_quintic_correction_freedom.json').read_text())
rows=[]
for n in range(5,13):
    o=obs_at(order,n);assert all(iszero(D(v)) for v in o.values())
    vv=vec(o);row=dict(order=n,initial_terms=len(vv))
    if vv:
        if n%3!=2:row['unresolved']=True;rows.append(row);break
        ks=sorted(set(vv)|{k for c in cols for k in c})
        M0=sp.Matrix([[c.get(k,0) for c in cols] for k in ks]);rhs=sp.Matrix([-vv.get(k,0) for k in ks])
        if n==5:sol=sp.Matrix(list(map(sp.Rational,saved['explicit_order4_correction']))+[0]*16)
        elif n==8:sol=sp.Matrix(list(map(sp.Rational,saved['higher_tests'][1]['order6_and7_correction'])))
        else:
            row['rank']=int(M0.rank());row['augmented_rank']=int(M0.row_join(rhs).rank())
            if row['rank']!=row['augmented_rank']:row['unresolved']=True;rows.append(row);break
            sol,ps=M0.gauss_jordan_solve(rhs);sol=sol.subs({x:0 for x in ps})
        assert M0*sol==rhs
        for c,(Q,C) in zip(sol,bs):
            if c:
                order[n-2]=addmat((1,order[n-2]),(c,Q))
                order[n-1]=addmat((1,order[n-1]),(c,C))
        assert all(iszero(plus((1,D(order[n-1].get(ij,({},{})))),(1,v))) for ij,v in obs_at(order,n-1).items())
        o=obs_at(order,n);assert not vec(o)
        row['correction']=[str(x) for x in sol]
    order.append(prim(o));row['verified']=True;rows.append(row)
    print('order',n,'initial terms',row['initial_terms'],'verified',flush=True)
    (Path(__file__).resolve().parents[1]/'data/toe_20261212_cyclic_extended_recursion.json').write_text(json.dumps(dict(rows=rows,formal_order=len(order)-1,scope='fixed smooth cover, exact rational formal jets; no all-order or equivariant claim'),indent=2),encoding='utf-8')
(Path(__file__).resolve().parents[1]/'data/toe_20261212_cyclic_extended_recursion.json').write_text(json.dumps(dict(rows=rows,formal_order=len(order)-1,scope='fixed smooth cover, exact rational formal jets; no all-order or equivariant claim'),indent=2),encoding='utf-8')
