"""Exhaustive native Heawood rank-five closure classifications."""
import itertools as it, json
from collections import Counter
from pathlib import Path
V=[x for x in it.product(range(2),repeat=3)if any(x)]
EDGES=[(i,7+j)for i,a in enumerate(V)for j,b in enumerate(V)if sum(x*y for x,y in zip(a,b))%2==0]
EI={tuple(sorted(e)):i for i,e in enumerate(EDGES)}
def tree(edges):
 roots=list(range(14));T=[]
 def f(x):
  while roots[x]!=x:x=roots[x]
  return x
 for j in edges:
  a,b=map(f,EDGES[j])
  if a!=b:roots[a]=b;T.append(j)
 return T
TREE=tree(range(21));CHORDS=[j for j in range(21)if j not in TREE]
assert len(TREE)==13 and len(CHORDS)==8
def adj(es=range(21)):
 A=[[]for _ in range(14)]
 for i in es:
  a,b=EDGES[i];A[a].append((b,i,1));A[b].append((a,i,-1))
 return A
def dihedral(c):
 r=c[::-1]
 return min(*(c[i:]+c[:i]for i in range(len(c))),*(r[i:]+r[:i]for i in range(len(c))))
def hexagons():
 A=adj();out=set()
 for v in range(14):
  def walk(z,L):
   if len(L)==6:
    if any(w==v for w,_,_ in A[z]):out.add(dihedral(tuple(L)))
    return
   for w,*_ in A[z]:
    if w not in L:walk(w,L+[w])
  walk(v,[v])
 return sorted(out)
CYCLES=hexagons()
assert len(CYCLES)==28
def word(c,chords=CHORDS):
 ch={e:i+1 for i,e in enumerate(chords)}
 return tuple(ch[e]*(1 if a<b else -1) for a,b in zip(c,c[1:]+c[:1]) for e in [EI[tuple(sorted((a,b)))]] if e in ch)
WORDS=[word(c)for c in CYCLES]
ROWS=[sum(1<<(abs(x)-1)for x in w)for w in WORDS]
assert len(set(ROWS))==28
def inv(w):return tuple(-x for x in w[::-1])
def red(w):
 r=[]
 for x in w:
  if r and r[-1]==-x:r.pop()
  else:r.append(x)
 return tuple(r)
def cword(w):
 w=red(w)
 while len(w)>1 and w[0]==-w[-1]:w=w[1:-1]
 if not w:return ()
 z=inv(w)
 return min(*(w[i:]+w[:i]for i in range(len(w))),*(z[i:]+z[:i]for i in range(len(w))))
def t_reduce(R,N=8):
 gens=set(range(1,N+1));W={cword(w)for w in R}-{()};steps=[]
 while True:
  opts=[]
  for w in W:
   for a in set(map(abs,w)):
    if sum(abs(x)==a for x in w)==1:opts.append((len(w),a,w))
  if not opts:break
  _,a,w=min(opts);j=next(i for i,x in enumerate(w)if abs(x)==a)
  wp=w[j:]+w[:j];eq=inv(wp[1:])if wp[0]>0 else wp[1:]
  W={cword(tuple(y for x in z for y in (eq if x==a else inv(eq)if x==-a else (x,))))for z in W}-{()}
  gens.remove(a);steps.append((a,list(w),list(eq)))
 return sorted(gens),sorted(W),steps
def classify():
 spaces={}
 for I in it.combinations(range(28),5):
  s={0}
  for i in I:
   if ROWS[i] in s:break
   s|={k^ROWS[i]for k in s}
  else:
   key=frozenset(s)
   if key not in spaces:spaces[key]=tuple(i for i,w in enumerate(ROWS)if w in s)
 assert len(spaces)==8477
 types=Counter();sizehist=Counter();torsions=[];maximal=[]
 for S in spaces.values():
  g,w,ops=t_reduce([WORDS[i]for i in S]);assert len(g)==3 and len(ops)==5
  if w:
   assert len(w)==1 and len(w[0])%2==0
   half=w[0][:len(w[0])//2]
   assert half+half==w[0] and len(half) in (1,2) and len(set(map(abs,half)))==len(half)
   types['F2*C2']+=1;torsions.append(dict(hexagons=S,remaining=g,relation=w,eliminations=ops))
  else:types['F3']+=1
  sizehist[len(S)]+=1
  if len(S)==12:
   absent=[e for e in EDGES if all(all(set(e)!=set((a,b))for a,b in zip(CYCLES[i],CYCLES[i][1:]+CYCLES[i][:1])) for i in S)]
   flag=[e for e in EDGES if set(absent)=={x for x in EDGES if set(x)&set(e)}]
   assert len(flag)==1
   assert S==tuple(i for i,c in enumerate(CYCLES)if not set(flag[0])&set(c))
   maximal.append(dict(flag=flag[0],hexagons=S,remaining=g,eliminations=ops))
 assert types=={'F3':8449,'F2*C2':28}
 assert len(maximal)==21 and len({tuple(z['flag'])for z in maximal})==21
 # 168 incidence automorphisms and their duality doubles; equivariance of
 # exceptional six-hexagon patterns and maximal flag patterns.
 lines=[tuple(i for i in range(7)if (i,7+j)in EI)for j in range(7)]
 aut=[]
 for p in it.permutations(range(7)):
  image=[tuple(sorted(p[x]for x in l))for l in lines]
  if all(z in lines for z in image):
   f=list(p)+[7+lines.index(z)for z in image]
   aut.append(f);aut.append([(x+7)%14 for x in f])
 assert len(aut)==336
 def orbit(S):
  return {tuple(sorted(CYCLES.index(dihedral(tuple(a[x]for x in CYCLES[i])))for i in S))for a in aut}
 assert orbit(torsions[0]['hexagons'])=={x['hexagons']for x in torsions}
 assert orbit(maximal[0]['hexagons'])=={x['hexagons']for x in maximal}
 out=dict(hexagons=CYCLES,words=WORDS,edge_list=EDGES,tree=TREE,chords=CHORDS,
  rank_five_spaces=len(spaces),hexagon_count_distribution=dict(sorted(sizehist.items())),group_census=types,
  all_tietze_eliminations=5*len(spaces),torsion_orbit_size=28,maximal_orbit_size=21,
  automorphisms=len(aut),maximal_records=maximal,exceptional_torsion_records=torsions)
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print('PASS:',types,'maximal flags',len(maximal))
if __name__=='__main__':classify()
