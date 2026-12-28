"""Compare one cut component with the full set of legal rounds."""
from native import *


def component(mask):
    H=rounds(mask)
    def initial(row):
        return tuple(next(x for x in row if v in divmod(int(x),7)) for v in range(7))
    states={initial(row):row for row in H}
    assert len(states)==len(H)
    stack=[initial(H[0])]
    seen=set()
    while stack:
        p=stack.pop()
        if p in seen:
            continue
        seen.add(p)
        for x in set(p):
            if p.count(x)==2:
                row=states[p]
                stack.append(initial(list(row[row!=x])+[x]))
    D=diffusion(H,.5)
    assert len(H)==(420 if mask==(0,1,3) else 196)
    assert np.max(abs(D-D[0]))<1e-12
    return dict(live=len(H),reachable=len(seen),matrix=D[0].tolist())


if __name__=='__main__':
    print(json.dumps([component(m) for m in [(0,1,3),(0,1,2)]],indent=2))
