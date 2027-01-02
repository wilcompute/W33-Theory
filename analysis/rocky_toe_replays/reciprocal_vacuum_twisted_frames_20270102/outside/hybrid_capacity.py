"""Exact hybrid memory frontier for a stabilizer comb cut: block packing.
The lower bound uses perfect distinguishability and Bell Schmidt number;
the integer packing construction is explicitly checked by orthogonal labels.
"""
from pathlib import Path
import json, math
def main():
    cases=[];checks=0;strong=0
    for q in (2,3,5,7):
        for e in range(4):
            for c in range(5):
                D=q**e;C=q**c
                # Check each number of q^e blocks, up to all labels.
                # For all d in [sD,(s+1)D-1], minimal flag count is constant.
                frontier=[];last=None
                for s in range(1,C+1):
                    d=s*D;f=(C+s-1)//s
                    if f!=last:frontier.append([d,f]);last=f
                    # actual encoded state |alpha,i> -> |flag>|block*D+i>
                    # pairwise disjoint allocations and exact decode
                    addr=[(a//s,(a%s)*D) for a in range(C)]
                    assert len(set(addr))==C
                    assert max(a for a,b in addr)<f and max(b+D-1 for a,b in addr)<d
                    assert all(a*s+b//D==j and b%D==0 for j,(a,b) in enumerate(addr))
                    if C*D<=512:
                        full={(a,b+i)for a,b in addr for i in range(D)}
                        assert len(full)==C*D
                    # operator Schmidt lower bound would sometimes permit fewer classical flags
                    weak=(C*D*D+d*d-1)//(d*d)
                    if f>weak:strong+=1
                    checks+=1
                cases.append(dict(q=q,e=e,c=c,min_quantum=D,min_classical=C,pareto=frontier))
    out=dict(cases=cases,packing_checks=checks,strict_improvements_over_operator_Schmidt=strong)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(checks,strong)
if __name__=='__main__':main()
