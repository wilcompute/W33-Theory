"""Audit additional sign involution and its all-order Yukawa selection rule."""
from pathlib import Path
import json
# Reuse exact commutative DGA and invariant basis without long formal calculation.
exec(Path(__file__).with_name('toe_20261212_equivariant_yukawa.py').read_text(encoding='utf-8').split('\norders=[{},A1]')[0])
def act(A,parity):
 return tuple(clean({k:v*(-1 if (k[1][0]+parity)%2 else 1) for k,v in c.items()}) for c in A)
assert all(act(v,(i==3)+(j==3))==v for (i,j),v in A1.items())
data=Path(__file__).resolve().parents[1]/'data'
saved=json.loads((data/'toe_20261212_equivariant_yukawa_exact.json').read_text())
s=[Fraction(x) for x in saved['MC'][-1]['correction']]
basis=[]
for ij in A1:
 for v in basisK(line(*ij)):basis.append((ij,v))
for ij in [(1,2),(2,1)]:
 for v in basisK(line(*ij)):basis.append((ij,v))
assert len(basis)==len(s)==23
preserved=[]
for i,(c,(ij,v)) in enumerate(zip(s,basis)):
 if c:
  good=act(v,(ij[0]==3)+(ij[1]==3))==v;preserved.append([i,good])
assert all(v for i,v in preserved)
for i in (1,2,3):
 K=tuple(-k for k in B[i]);v=list(basisK(K))[0];assert act(v,int(i==3))==v
K=tuple(a+b for a,b in zip(B[1],B[2]));h=list(basisK(K))[0];assert act(h,0)==h
# H^3(O_X) = shifted H^4(O_A(-2,-2,-2,-2)), Laurent exponents all -1.
omega=({},coh((-2,-2,-2,-2),np.ones((1,1,1,1),int)))
assert act(omega,0)==plus((-1,omega))
out=dict(extra_involution='z0 -> -z0 with sign -1 on L4 and +1 on L1,L2,L3',
 first_order_invariant=True,nonzero_fifth_correction_indices_preserve_involution=preserved,
 matter_parities=[1,1,1],Higgs_parity=1,target_H3_parity=-1,
 theorem='all holomorphic cubic products vanish on any extension of this branch preserving the additional involution and the continued even classes; not an all-order integrability proof')
print(out)
(data/'toe_20261212_extra_sign_yukawa_rule.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
