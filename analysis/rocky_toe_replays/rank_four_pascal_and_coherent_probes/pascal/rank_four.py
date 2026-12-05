"""Rank-four Singer map: all 360 dihedral orderings and exact CSS witnesses."""
from collections import Counter, defaultdict
from itertools import permutations, combinations

def rank(rows, prime=3):
    pivots = {}
    for row in rows:
        v = [n % prime for n in row]
        for j in range(len(v)):
            x=v[j]
            if not x: continue
            if j not in pivots:
                inv = pow(x, -1, prime)
                pivots[j] = [inv*n % prime for n in v]
                break
            v = [(a-x*b) % prime for a,b in zip(v,pivots[j])]
    return len(pivots)

def mul_x(a):
    a <<= 1
    return a ^ 19 if a & 16 else a  # x^4+x+1

def D_trace():
    powers = [1]
    for i in range(14):
        powers.append(mul_x(powers[-1]))
    assert len(set(powers)) == 15 and mul_x(powers[-1]) == 1
    return tuple(i for i in range(15) if not (
        powers[i] ^ powers[2*i%15] ^ powers[4*i%15] ^ powers[8*i%15]))

def differences(seq):
    return tuple((y-x)%15 for x,y in zip(seq,seq[1:]+seq[:1]))
def sums(seq):
    return tuple((y+x)%15 for x,y in zip(seq,seq[1:]+seq[:1]))

def make_map(seq):
    # Edge (i,x) is oriented from x to x+s_i. Type i is retained.
    step=differences(seq); side=sums(seq)
    es=[(x,(x+step[i]) % 15) for i in range(7) for x in range(15)]
    def index(i,x):return 15*i+x%15
    face=[{} for _ in range(30)]
    link=defaultdict(lambda:defaultdict(set))
    for a in range(15):
        for i in range(7):
            j=(i+1)%7
            edge=index(i,a+seq[i])
            b=(a+side[i])%15
            face[a][edge]=1; face[15+b][edge]=-1
        for i, d in enumerate(seq):
            x=(a+d)%15;y=(a-d)%15
            for v,p,q in ((x,(i-1,-1),(i,+1)),(y,(i-1,+1),(i,-1))):
                p=(p[0]%7,p[1]);q=(q[0]%7,q[1])
                link[v][p].add(q);link[v][q].add(p)
    for local in link.values():
        assert len(local)==14 and all(len(neighbors)==2 for neighbors in local.values())
        visited=set();todo=[next(iter(local))]
        while todo:
            v=todo.pop()
            if v not in visited:visited.add(v);todo.extend(local[v])
        assert len(visited)==14
    assert len(link)==15 and all(len(f)==7 for f in face)
    B1=[[int(y==v)-int(x==v) for x,y in es] for v in range(15)]
    B2=[[row.get(e,0) for e in range(105)] for row in face]
    assert not any(sum(a*b for a,b in zip(v,f)) for v in B1 for f in B2)
    assert (rank(B1),rank(B2))==(14,29)
    dual=defaultdict(dict)
    for a,row in enumerate(face[:15]):
        for i in range(7):
            b=(a+side[i])%15
            e=index(i,a+seq[i])
            assert row[e]==1 and face[b+15][e]==-1
            dual[a].setdefault(b,[]).append(e)
    return es,B1,B2,dual

def extend(row, edges, signs):
    v=[0]*105
    for e,s in zip(edges,signs): v[e]=s
    return rank(row+[v])

def distances(seq):
    es,B1,B2,dual=make_map(seq)
    pmap={frozenset(e):i for i,e in enumerate(es)}
    dZ=None
    if len(pmap)==105:
        for a,b,c in combinations(range(15),3):
            ij=[(a,b),(b,c),(c,a)]
            ix=[pmap[frozenset(t)] for t in ij]
            if extend(B2,ix,[1 if es[i]==e else -1 for i,e in zip(ix,ij)])==30:
                dZ=(3,(a,b,c));break
        assert dZ
    for a in dual:
        for b, ee in dual[a].items():
            if len(ee)>=2 and extend(B1,ee[:2],[1,-1])==15:
                return dZ,(2,ee[:2])
    for a,c in combinations(range(15),2):
        for b,d in combinations(dual[a].keys() & dual[c].keys(),2):
            ee=[dual[a][b][0],dual[c][b][0],dual[c][d][0],dual[a][d][0]]
            if extend(B1,ee,[1,-1,1,-1])==15:
                return dZ,(4,ee)
    return dZ,None

def t3():
    tetra = {tuple(sorted((a+t)%15 for t in (0,x,x+y,x+y+z)))
             for a in range(15) for x,y,z in permutations((1,2,4))}
    triangles = sorted({t for c in tetra for t in combinations(c,3)})
    edges = list(combinations(range(15),2))
    ind = {e:i for i,e in enumerate(edges)}
    boundaries = []
    for a,b,c in triangles:
        row = [0]*105
        for e,coef in [((a,b),1),((b,c),1),((a,c),-1)]:
            row[ind[e]]=coef
        boundaries.append(row)
    assert (len(tetra),len(triangles),rank(boundaries))==(90,180,88)
    two = Counter(t for c in tetra for t in combinations(c,3))
    assert set(two.values())=={2}
    print("same K15 skeleton, alternative 3-torus V/E/F/T=15/105/180/90, face rank 88, k=3")

def q3():
    import random
    def pack(a):
        return sum((v%3)*3**i for i,v in enumerate(a))
    def digits(v):
        return [(v//3**i)%3 for i in range(4)]
    def mul_x(v):
        a,b,c,d=digits(v)
        return pack([-2*d,a-d,b,c])
    powers=[1]
    for _ in range(79):
        powers.append(mul_x(powers[-1]))
    assert len(set(powers)) == 80 and mul_x(powers[-1])==1
    D=tuple(i for i in range(40) if not pack(map(sum,zip(*(digits(powers[i*3**j%80]) for j in range(4))))))
    assert len(D)==13 and Counter((x-y)%40 for x in D for y in D if x!=y)=={i:4 for i in range(1,40)}
    seq=list(D);rng=random.Random(85)
    for _ in range(25000):
        rng.shuffle(seq)
        steps=[(y-x)%40 for x,y in zip(seq,seq[1:]+seq[:1])]
        sums0=[(y+x)%40 for x,y in zip(seq,seq[1:]+seq[:1])]
        if 20 not in steps and len({min(x,40-x) for x in steps})==len(set(sums0))==13:break
    else:
        raise AssertionError("seed failed")
    assert sum(steps)%40==0
    print("q=3 rank-four simple primal and dual witness:",seq,"V/E/F=40/520/80; genus 201")

def main():
    D=D_trace()
    assert Counter((x-y)%15 for x in D for y in D if x!=y)=={i:3 for i in range(1,15)}
    # Hyperplanes intersect in a 3-point projective line; more than one side/chord assignment is inevitable.
    counts=Counter();first={};simple=[]
    for tail in permutations(D[1:]):
        if tail[0]>tail[-1]:continue
        seq=D[:1]+tail
        x=len(set(min(s,15-s) for s in differences(seq)))
        y=len(set(sums(seq)))
        counts[x,y]+=1;first.setdefault((x,y),seq)
        if x==y==7:simple.append(seq)
    assert sum(counts.values())==360
    print("D:",D,"(distinct undirected primal differences, distinct dual sums) census:",sorted(counts.items()))
    print("V,E,F=15,105,30; genus 31; CSS ranks 14,29; k=62")
    for key,seq in sorted(first.items()):
        result=distances(seq)
        print("witness",key,seq,"dZ / dX upper witness",result)
    assert len(simple)==4 and counts[7,6]==4
    for seq in simple:
        assert tuple(d[0] for d in distances(seq))==(3,4)
    for tail in permutations(D[1:]):
        if tail[0]>tail[-1]:continue
        seq=D[:1]+tail
        if len(set(min(s,15-s) for s in differences(seq)))==7 and len(set(sums(seq)))==6:
            assert tuple(d[0] for d in distances(seq))==(3,2)
    print("simple on both sides",len(simple))
    t3()
    q3()

if __name__=="__main__":
    main()
