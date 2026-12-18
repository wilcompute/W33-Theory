"""Enumerate inherited S3 sections on the octads and test their Parker lifts."""
from toe_20261218_golay_bridge import *
from toe_20261218_monster import test
from mmgroup import mat24
from sympy.combinatorics import Permutation,PermutationGroup
O=read('tomo')['octads']
def act(p):return tuple(O.index(sorted(p(i) for i in o)) for o in O)
out=[]
for row in read('mathieu'):
    nums=row['stabilizer'];phi=row['phi']
    def perm(n):
        a=mat24.m24num_to_perm(n)
        return Permutation([phi.index(a[phi[j]]) for j in range(24)])
    G={perm(n):n for n in nums}
    sets=set()
    for x in G:
        if x.order()!=3:continue
        for y in G:
            if y.order()==2 and (x*y).order()==2:
                H=list(PermutationGroup([x,y]).generate_schreier_sims())
                if len(set(map(act,H)))==6:sets.add(tuple(sorted(G[p] for p in H)))
    if sets:
        lifts=[test(dict(index=row['index'],size=row['size'],stabilizer=h)) for h in sorted(sets)]
        print(row['index'],len(sets),Counter((r['split'],r.get('fixed196883')) for r in lifts))
        out.append(lifts)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
