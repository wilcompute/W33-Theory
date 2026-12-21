"""Check all finite premises of the classification and the six-site exception."""
from guard_rings import scan
from guard_graph import test
from guard_bridge import audit
from guard_certificate import certify
from intrinsic_schedule import trace
import json

def main():
    groups=test()
    bridge=audit()
    assert set(groups["all"])=={12,66,67,194,272}
    assert set(bridge["(0, 0)"])=={67,194}
    assert set(certify())=={66,194}
    for m in (12,66,272):
        for component in groups['all'][m]:
            # Each tag determines whether the outgoing hop vanishes.
            start={p[0] for p in component if p[1]==0}
            end={p[3] for p in component if p[1]==0}
            assert not start&end
            assert all(p[0] in end and p[3] in start for p in component if p[1])
    for m,s in ((194,1),(67,-1)):
        for component in groups['all'][m]:
            assert all(p[1]*s>=0 for p in component)
            assert all(p[2]==(1 if s==1 else (-1)**abs(p[1])%3) for p in component)
    six=scan(6)
    assert list(six['mixed'])==['(67, 15, 2, [0, 4, 5])']
    assert {x[1] for x in trace([3,1])[0]}=={1,6,7}
    print(json.dumps(dict(mixed_candidates=sorted(groups['all']),after_bridge=[67,194],
        constant_sign=[194],six=six,minimum_even_triality_with_constant_sign=12)))
if __name__=='__main__':main()
