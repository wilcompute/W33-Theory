"""Simultaneous exact chain lifts for the full six-dimensional compatible family."""
from toe_20261211_tianyau_exact_cyclotomic_yoneda import *
from pathlib import Path
import json
data=json.loads(Path(__file__).with_name('toe_20261217_arrow_pair.json').read_text())
def read(rows):
    return np.array([[K.from_sympy(sp.sympify(v)) for v in r] for r in rows],dtype=object)
a=mm(A[:,AS[0]],mm(read(data['frame']),ar(np.arange(1,9))[:,None]))[:,0]
jets=mm(VB,mm(BS[0],read(data['kernel'])))
jets=(jets+mm(Gb,jets)+mm(Gb,mm(Gb,jets)))*K.from_sympy(sp.Rational(1,3))
assert rank(mm(QB,jets))==6
rhs=[zz((90,6)) for _ in range(4)]
for q,(i,j) in enumerate(pairs):
    mult=sum(k*t for t,k in zip(a[10*q:10*q+10],J) if t)
    if isinstance(mult,int):continue
    rhs[i]+=mm(mult,jets[j*36:(j+1)*36])
    if i!=j:rhs[j]+=mm(mult,jets[i*36:(i+1)*36])
p=[mm(R12,v) for v in rhs]
f=sum(mm(u,v) for u,v in zip(PB,p))
assert not np.any(mm(E15,f))
pv=rr(B15.T)[1]
assert len(pv)==4
coeff=mm(inv(B15[pv]),f[pv])
assert not np.any(mm(B15,coeff)-f)
sol=[v-mm(K12,coeff[i:i+1]) for i,v in enumerate(p)]
assert not np.any(sum(mm(u,v) for u,v in zip(PB,sol)))
assert all(not np.any(mm(E12,u)-v) for u,v in zip(sol,rhs))
print('uncorrected rank',rank(f),'corrected',0,'solution rank',rank(np.vstack(sol)))
def dump(M):return [[str(K.to_sympy(t)) for t in row] for row in M]
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(initial_rank=rank(f),correction=dump(coeff),syzygies=dump(np.vstack(sol)),final_rank=0),indent=2)+'\n')
