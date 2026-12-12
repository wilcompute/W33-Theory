"""Reversible Witt phase oracle, shared prefix trie and gate cost audit."""
from itertools import combinations
from collections import Counter
from math import pi,acos,sqrt
import numpy as np
from pathlib import Path
import json
from toe_20261211_mathieu_projective_erasure_codes import perm,orbital

def run():
    n=11;seeds=[61,103,151,171,217,333];blocks=set()
    for s in seeds:
        for k in range(n):blocks.add(s);s=((s<<1)&2047)|(s>>10)
    assert len(blocks)==66
    gens=[perm(11,[(1,2,3,4,5,6,7,8,9,10,11)]),perm(11,[(3,7,11,8),(4,10,5,6)])]
    lab,_,sz=orbital(n,5,gens);assert blocks=={i for i,x in enumerate(lab) if x==2}
    def patterns(order):return [tuple((s>>i)&1 for i in order) for s in sorted(blocks)]
    def cost(order):
        b=patterns(order);return sum(len({x[:k] for x in b}) for k in range(2,n))
    rng=np.random.default_rng(20261211);order=tuple(range(n));base=cost(order);best=base
    # 4-transitive symmetry makes many orders equivalent; optimize suffix ordering too.
    for _ in range(3000):
        a=list(order);i,j=rng.choice(n,2,replace=False);a[i],a[j]=a[j],a[i];v=cost(a)
        if v<=best:order=tuple(a);best=v
    pats=patterns(order);gates=[]
    def rec(prefix):
        k=len(prefix);children=sorted({x[k] for x in pats if x[:k]==prefix})
        for b in children:
            q=prefix+(b,);bit=order[k]
            if k==0:rec(q)
            elif k==n-1:
                gates.append(('CP',k-2 if k>1 else -1,bit,b,prefix[0]))
            else:
                gate=('CCX',k-2 if k>1 else -1,bit,b,prefix[0],k-1)
                gates.append(gate);rec(q);gates.append(gate)
    rec(())
    # Simulate Boolean paths for every 11-bit input, plus exact phase count.
    hist=Counter()
    for x in range(2048):
        a=[0]*9;marked=0
        for gate in gates:
            kind,p,b,v,first,*dest=gate
            ok=(a[p] if p>=0 else ((x>>order[0])&1)==first) and (((x>>b)&1)==v)
            if kind=='CCX':a[dest[0]]^=int(ok)
            else:marked+=int(ok)
        assert not any(a) and marked==int(x in blocks);hist[marked]+=1
    counts=Counter(g[0] for g in gates);assert counts=={'CCX':2*best,'CP':66}
    # Exact logical circuit cost in CNOTs using standard 6-CNOT Toffoli,
    # 2-CNOT controlled arbitrary phase/RY; X and one-qubit gates excluded.
    def cx_ry(k):return 0 if k==0 else 2 if k==1 else 12*(k-1)+2
    # count-register circuit: 30 C3RY, 5 C3X, 11 controlled 3-bit increments
    dicke=30*cx_ry(3)+5*18+11*(4*6+1)
    oracle=counts['CCX']*6+counts['CP']*2
    # phase on |0^14> after D^dagger: 12 Toffolis compute and uncompute then CP.
    zero=2*12*6+2
    structured=5*dicke+3*oracle+2*zero
    f=Path(__file__).resolve().parents[1]/'data/toe_20261211_mathieu_projective_results.json'
    if not f.exists():f=Path('C:/Repos/Theory of Everything/data/toe_20261211_mathieu_projective_results.json')
    old=json.loads(f.read_text())['mathieu_codes'][0]['circuit'];assert len(old['RY_gates'])==791
    generic=sum(cx_ry(len(x['prefix'])) for x in old['RY_gates'])+66*(2*9*6+2)
    return dict(order=list(order),trie_nodes=best,natural_order_nodes=base,truth_table=dict(hist),oracle_toffoli=counts['CCX'],
        oracle_controlled_phases=counts['CP'],clean_trie_ancillas=9,oracle_CNOT=oracle,Dicke_CNOT=dicke,zero_reflection_CNOT=zero,
        structured_CNOT=structured,generic_CNOT=generic,relative_reduction=1-structured/generic,
        gates=[list(x) for x in gates],resource_scope='clean ancilla AND ladders, all-to-all CNOT, exact arbitrary 1q rotations, excludes routing and logical extension')
if __name__=='__main__':print(json.dumps(run(),indent=2))
