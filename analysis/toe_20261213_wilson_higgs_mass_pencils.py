"""Wilson-resolved Higgs and colour-triplet mass pencils from actual singlet cups."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_wilson_chiral_cups.py').read_text(encoding='utf-8').split('# Wilson line W_X')[0])
# Recheck all ordered matter characters and associated Higgs characters.
def cup(a,b,z):
 o=M(M(a,b),z);assert zero(D(o))
 return sum(v for c in P(o,(0,0,0,0)) for v in c.values())
charrows=[]
for c,dc in product(chars,repeat=2):
 hc=tuple(x*y for x,y in zip(c,dc));vals=[]
 for i,j in combinations(range(3),2):
  a=[cup(m[i,c][0],m[j,dc][0],z) for z in h[i,j,hc]]
  b=[-cup(m[j,c][0],m[i,dc][0],z) for z in h[i,j,hc]]
  vals.append(dict(pair=[i,j],left=list(map(str,a)),right=list(map(str,b)),
    two_direction_rank=int(sp.Matrix([a,b]).rank())))
 charrows.append(dict(left=list(c),right=list(dc),pairs=vals))
from collections import Counter
print('rank counts',Counter(p['two_direction_rank'] for row in charrows for p in row['pairs']),flush=True)
# All allowed renormalizable mass terms for 10s from wedge² V.
assert sp.Matrix(B).rank()==3
pairs=list(combinations(range(4),2))
arrows={}
for i,j in product(range(4),repeat=2):
 if i==j:continue
 K=tuple(B[j][a]-B[i][a] for a in range(4))
 arrows[i,j]=basis(K,(1,1))
massrows=[]
for c in [(1,1),(-1,1)]:
 labels=[(i,j,k,z) for i,j in pairs for k,z in enumerate(h[i,j,c])]
 assert len(labels)==5
 M0=sp.zeros(5);terms=[]
 for (a,(i,j,k,z)),(b,(u,v,l,y)) in combinations(enumerate(labels),2):
  K=tuple(-x-y for x,y in zip(hk(i,j),hk(u,v)))
  for (p,q),ss in arrows.items():
   if tuple(B[q][a]-B[p][a] for a in range(4))!=K:continue
   for idx,s in enumerate(ss):
    val=cup(z,y,s)
    if not val:continue
    symbol=sp.Symbol('s'+str(p)+str(q)+str(idx))
    M0[a,b]+=val*symbol;M0[b,a]+=val*symbol
    terms.append(dict(rows=[a,b],arrow=[p,q],index=idx,cup=str(val)))
 massrows.append(dict(character=list(c),labels=[list(x[:3]) for x in labels],
  nonzero_terms=terms,mass_pencil=[[str(M0[i,j]) for j in range(5)] for i in range(5)],
  generic_rank=int(M0.rank()),unlifted=5-int(M0.rank())))
print('mass',massrows,flush=True)
out=dict(all_ordered_character_cups=charrows,singlet_invariant_dimensions={str(k):len(v) for k,v in arrows.items()},
 mass_pencils=massrows,
 scope='Exact cubic holomorphic mass and Yukawa products; generic pencil ranks before kinetic normalization and SUSY vacuum constraints. Higher-order singlet effects not classified. Wilson breaking does not by itself remove vector exotics.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_wilson_higgs_mass_pencils.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
