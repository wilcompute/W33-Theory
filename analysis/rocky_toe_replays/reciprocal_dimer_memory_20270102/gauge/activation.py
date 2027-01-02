"""Exact integer short-time physical charge activation and finite sparse controls."""
import json
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from charged_rk import enumerate_states
from mobile import graph
def apply(v,states,E,D,t):
    out=defaultdict(int)
    for x,a in v.items():
        out[x]+=2*D*states[x]*a
        for i in range(E):
            y=x^(1<<i)
            if y in states:out[y]-=t*a
    return {x:a for x,a in out.items() if a}
def coeff(v,O,n):
    # expectation of O in exp(-iH tau)|x> : sum_{a+b=n} (i)^a(-i)^b/(a!b!) <v_a|O|v_b>.
    # n even; sign (-1)^(n/2+b).
    from math import factorial
    assert n%2==0
    return sum(F((-1)**(n//2+b)*sum(a0*O(x)*v[b].get(x,0)for x,a0 in v[n-b].items()),factorial(n-b)*factorial(b))for b in range(n+1))
def run(edges,V,name):
    E=len(edges);states=enumerate_states(edges,V);neutral=[x for x,m in states.items()if m==0]
    out=[]
    for x in (neutral[0],neutral[len(neutral)//2],neutral[-1]):
        for D,t in [(1,1),(2,1),(3,2)]:
            v=[{x:1}]
            for _ in range(4):v.append(apply(v[-1],states,E,D,t))
            assert v[1].get(x,0)==0 and sum(a*a for a in v[1].values())==E*t*t
            charg=lambda y:2*states[y]
            unneutral=lambda y:int(states[y]!=0)
            probes=[charg,unneutral]+[lambda y,i=i:((x^y)>>i)&1 for i in range(E)]
            co2=[coeff(v,O,2)for O in probes];co4=[coeff(v,O,4)for O in probes]
            assert co2==[2*E*t*t,E*t*t]+[t*t]*E
            out.append(dict(initial=x,Delta=D,hopping=t,energy_variance=E*t*t,charge_squared_coefficient=str(co2[0]),nonneutral_coefficient=str(co2[1]),link_change_coefficient=str(co2[2]),largest_abs_local_fourth_coefficient=str(max(map(abs,co4[2:]))),nonneutral_fourth_coefficient=str(co4[1])))
    return dict(graph=name,physical_states=len(states),links=E,tests=out)
def main():
    out=[]
    for L in [1,2]:
        _,edges=graph((L,1,1));out.append(run(edges,2*L,'doubled_tube_'+str(L)))
    from itertools import product
    out.append(run(list(product(range(4),range(4,8))),8,'K44'))
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Exact fourth-order local activation controls',sum(len(r['tests'])for r in out),'; link supports',[r['links']for r in out])
if __name__=='__main__':main()
