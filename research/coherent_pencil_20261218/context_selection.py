"""Close the non-mixed alternatives under constant-sign rightward transport."""
from guard_graph import arcs,recurrent
from guard_certificate import certify
from collections import defaultdict
import json
def main():
    possible={}
    for allowed in [(0,1),(0,2),(1,2),(0,1,2)]:
        D=defaultdict(set)
        for m,p,q in arcs():
            if p[1] in allowed and q[1] in allowed and p[2]==q[2]==1:
                D[m].add((p,q))
        rows={}
        for m,E in sorted(D.items()):
            for S in recurrent(E):
                if len({p[0] for p in S})<2 or not any(p[1] for p in S):continue
                # A double hit occurs. Three consecutive hits would return the
                # whole word and trap that bond by determinism.
                assert any(p[1]==0 for p in S)
                if m not in certify():continue
                if allowed==(0,2):
                    assert all((p[0],p[1],p[3]) in ((2,2,64),(64,0,2)) for p in S)
                rows[m]=sorted(S)
        possible[str(allowed)]=rows
    assert not possible['(1, 2)']
    assert set(possible['(0, 1, 2)'])=={66,194}
    for m in (66,194):
        assert [d for d,a,b in certify()[m] if a==b==2]==['2111212']
    assert not any(a==b==1 for d,a,b in certify()[66])
    print(json.dumps(possible))
if __name__=='__main__':main()
