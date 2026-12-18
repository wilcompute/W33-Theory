"""Conditional selection rule using three independent copy exchanges.
No identification of a physical gauge group with Monster involutions is assumed.
"""
import numpy as np,json,itertools
from pathlib import Path
from collections import Counter
data=json.loads(Path(__file__).with_name('toe_20261218_multiplicities.json').read_text())
parity=lambda x:x.bit_count()%2
fusion=json.loads(Path(__file__).with_name('toe_20261218_fusion.json').read_text())
pattern=fusion['witness']['51']['pattern']
beta,=[b for b in range(8) if sum(parity(b&i)<<(i-1) for i in range(1,8))==pattern]
triples=[list(t) for t in itertools.combinations(range(1,8),3) if t[0]^t[1]^t[2]==beta and beta not in t]
assert beta==3 and len(triples)==4
def powers(n):
    for i in range(n+1):
        for j in range(n-i+1):yield (i,j,n-i-j)
rows=[]
for m in data:
    Q=np.array([r['w'] for r in m['witness']])
    assert np.linalg.matrix_rank(Q)==2 and not Q.sum(0).any()
    assert min((Q*Q).sum(1))>14 # four times this scaled norm exceeds the shell cutoff 14
    for chars in triples:
        def allowed(t,h):
            return not (h^(t[0]%2*chars[0])^(t[1]%2*chars[1])^(t[2]%2*chars[2]))
        # First pure sigma invariant W and bulk Yukawa coefficient.
        def possible(h):
            return [t for n in range(3,22,9) for t in powers(n) if allowed(t,h) and not (t@Q).any()]
        assert possible(0)==[(4,4,4)] and possible(beta)[0]==(1,1,1)
        # Derivative with respect to ONE inactive neutral-character field
        # of twist charge b, any weight satisfying the local mass budget.
        bounds={}
        for b in [1,2]:
            candidates=[]
            for n in range(13):
                if (n+b)%9!=3:continue
                for t in powers(n):
                    w=t@Q
                    if allowed(t,0) and w@w<=56:candidates.append(t)
            bounds[b]=candidates
        assert not bounds[1] and not bounds[2]
    rows.append(dict(model=m['model'],weights_squared_times9=((Q*Q).sum(1)//4).tolist(),first_Y=3,first_W=12))
print(beta,triples,rows)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(character=beta,triples=triples,tests=rows),indent=1)+'\n')
