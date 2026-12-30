# refine: a text on every pair; each family -> 4 corners + octahedron cut in 4
from toe_pass13141_symmetry import closed_world
from itertools import combinations
import numpy as np
D=r'C:\Users\wiljd\AppData\Local\Temp' + '\\'
for N in (120,194,268,406):
    x=next(x for x in open('../data/toe_pass13141_universes.txt') if x.startswith('closed') and x.split('|')[0].split()[1]==str(N))
    L,l,c,F,_=closed_world(x); n=len(L); ix={}
    m=lambda a,b: ix.setdefault((min(a,b),max(a,b)),n+len(ix)); G=[]
    for a,b,cc,d in F:
        for p in (a,b,cc,d):
            G.append((p,*(m(p,q) for q in (a,b,cc,d) if q!=p)))
        dg=(m(a,b),m(cc,d)); ring=[m(a,cc),m(b,cc),m(b,d),m(a,d)]
        G+= [(*dg,ring[k],ring[(k+1)%4]) for k in range(4)]
    M=n+len(ix); print(N,'->',M,len(G))
    open(D+f'fine{N}.txt','w').write('\n'.join(' '.join(map(str,t)) for t in G))
    for lab,H in ((f'b{N}',F),(f'fine_b{N}',G)):
        cn={}
        for t in H:
            for p in combinations(sorted(t),2): cn[p]=cn.get(p,0)+1
        k=max(max(t) for t in H)+1
        f=lambda d:0 if d in(5,6) else (5-d)**2 if d<5 else (d-6)**2
        E=sum(map(f,cn.values()))
        open(D+lab,'w').write(f"{k} {len(H)} {len(cn)} {E} {E} 1\n"+'\n'.join(f"{a} {b} {v}" for (a,b),v in cn.items()))
