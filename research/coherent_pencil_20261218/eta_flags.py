"""Build tomotope flags from the primitive four-torsion divisor, without a flag table."""
from itertools import product, combinations, permutations
from collections import Counter, defaultdict
from pathlib import Path
import json

D = [v for v in product(range(4),repeat=2) if any(i%2 for i in v)]
lines = [t for t in combinations(range(12),3) if all(sum(D[i][j] for i in t)%4==0 for j in range(2))]
assert len(lines)==16
def image(g,t):
    return tuple(sorted(g[i] for i in t))

def isos(source,target):
    # A frame is a maximal set of mutually non-collinear points.
    def frames(T):
        return [tuple(j for j in range(12) if j==i or not any(i in t and j in t for t in T))
                for i in range(12)]
    a,b=[sorted(set(frames(t))) for t in (source,target)]
    def third(T,i,j):
        return next(k for t in T if i in t and j in t for k in t if k not in (i,j))
    lookup={(i,j):third(target,i,j) for i in range(12) for j in range(12)
            if any(i in t and j in t and i!=j for t in target)}
    rules=[(i,j,third(source,i,j)) for i in a[0] for j in a[1]]
    for f,h,_ in permutations(b):
        for u,v in product(permutations(f),permutations(h)):
            m=dict(zip(a[0]+a[1],u+v))
            for i,j,k in rules:
                r=lookup[m[i],m[j]]
                if m.setdefault(k,r)!=r: break
            else:
                yield tuple(m[i] for i in range(12))

def build():
    edges=[]
    for x,y in D:
        # choose one functional on the even shifts and one complementary functional
        r=x%2+2*(y%2)
        pair=(0,r) if x//2==0 else tuple(i for i in range(4) if i not in (0,r))
        edges.append((pair,y//2 ^ int(r==3)))
    assert len(set(edges))==12
    def support(t):
        return set().union(*(edges[i][0] for i in t))
    assert all(len(support(t))==3 and sum(edges[i][1] for i in t)%2==0 for t in lines)
    tetra=[tuple(i for i,((a,b),s) in enumerate(edges) if bits[a]^bits[b]==s)
           for bits in product(range(2),repeat=4) if bits[0]==0 and sum(bits)%2==0]
    hemi=[tuple(i for i,(e,s) in enumerate(edges) if v not in e) for v in range(4)]
    flags=[(v,i,j,k) for k,c in enumerate(tetra+hemi) for j,t in enumerate(lines)
           if set(t)<=set(c) for i in t for v in edges[i][0]]
    assert len(flags)==192
    R=[]
    for r in range(4):
        buckets=defaultdict(list)
        for i,f in enumerate(flags): buckets[f[:r]+f[r+1:]].append(i)
        assert set(map(len,buckets.values()))=={2}
        R.append(bytes(next(y for y in buckets[f[:r]+f[r+1:]] if y!=i)
                       for i,f in enumerate(flags)))
    return edges,tetra,hemi,flags,R

def closure(R):
    e=bytes(range(len(R[0])))
    seen={e}
    todo=[e]
    for g in todo:
        for r in R:
            h=bytes(r[i] for i in g)
            if h not in seen:
                seen.add(h)
                todo.append(h)
    return seen

def conjugate(R,T):
    for root in range(192):
        p={0:root}
        todo=[0]
        for i in todo:
            for r,t in zip(R,T):
                if r[i] not in p:
                    p[r[i]]=t[p[i]]
                    todo.append(r[i])
                elif p[r[i]]!=t[p[i]]: break
            else: continue
            break
        else:
            assert len(set(p.values()))==len(p)==192
            yield [p[i] for i in range(192)]

def main():
    edges,t,h,F,R=build()
    group=list(isos(lines,lines))
    def structure(g):
        return tuple(sorted(image(g,c) for c in t)),tuple(sorted(image(g,c) for c in h))
    structures=Counter(map(structure,group))
    assert len(group)==576 and structures==Counter({k:96 for k in structures}) and len(structures)==6
    assert len(list(conjugate(R,R)))==96
    M=closure(R)
    assert len(M)==18432
    assert all(bytes(a[b[i]] for i in range(192))==bytes(b[a[i]] for i in range(192))
               for a,b in [(R[0],R[2]),(R[0],R[3]),(R[1],R[3])])
    A=closure(R[:3]); B=closure(R[1:]); C=closure(R[1:3])
    assert len(A&B)>len(C)
    reye=json.loads(Path(__file__).with_name('reye_intersections.json').read_text())
    maps=[list(isos(lines,[tuple(i-12*j for i in t) for t in side])) for j,side in enumerate(reye)]
    assert all(len(x)==576 for x in maps)
    path=Path(__file__).resolve().parents[2]/'analysis/2026-12-10_toe_true_tomotope_flag_partitions/verify.js'
    archive=json.loads(path.read_text(encoding="utf8").split("const R=")[1].split(";")[0])
    matches=list(conjugate(R,[archive['r'+str(i)] for i in range(4)]))
    assert len(matches)==96
    print(json.dumps(dict(archive_map=matches[0],divisor=D,triangles=lines,edges=edges,tetra=t,hemi=h,
        flags=F,adjacency=list(map(list,R)),reye_maps=[x[0] for x in maps],
        structures=len(structures),monodromy=len(M),intersection=[len(A),len(B),len(A&B),len(C)])))

if __name__=='__main__':
    main()