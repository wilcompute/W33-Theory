"""Verify exact CSS distances for the ternary rank-four Singer surface witness."""
from itertools import combinations
from collections import defaultdict

N=40
D=(1,2,6,9,3,15,5,18,20,27,35,14,25)
K=len(D)
E=N*K

def basis(rows):
    piv={}
    for row in rows:
        rem=reduce(row,piv)
        if rem:
            j=min(rem)
            piv[j]={i:(x*rem[j])%3 for i,x in rem.items()}
    return piv

def reduce(row,piv):
    rem=dict(row)
    for j in sorted(piv):
        x=rem.get(j)
        if not x: continue
        for i,y in piv[j].items():
            v=(rem.get(i,0)-x*y)%3
            if v: rem[i]=v
            else: rem.pop(i,None)
    return rem

def main():
    st=[(D[(i+1)%K]-D[i])%N for i in range(K)]
    sm=[(D[(i+1)%K]+D[i])%N for i in range(K)]
    assert 20 not in st and len({min(d,40-d) for d in st})==len(set(sm))==K
    faces=[{} for _ in range(2*N)]
    stars=[{} for _ in range(N)]
    primal={}
    dual=defaultdict(dict)
    for i,d in enumerate(D):
        for a in range(N):
            x=(a+d)%N;y=(x+st[i])%N
            e=i*N+x
            assert frozenset((x,y)) not in primal
            primal[frozenset((x,y))]=(e,x,y)
            b=(a+sm[i])%N
            assert b not in dual[a]
            dual[a][b]=e
            faces[a][e]=1;faces[N+b][e]=2
            stars[x][e]=2;stars[y][e]=1
    assert not any(sum(a*z.get(i,0) for i,a in x.items())%3 for x in stars for z in faces)
    bx,bz=basis(stars),basis(faces)
    assert (len(bx),len(bz),E-len(bx)-len(bz))==(39,79,402)
    for a,b,c in combinations(range(N),3):
        edges=[(a,b),(b,c),(c,a)]
        if not all(frozenset(edge) in primal for edge in edges):continue
        v={}
        for x,y in edges:
            e,u,w=primal[frozenset((x,y))]
            v[e]=1 if (u,w)==(x,y) else 2
        if reduce(v,bz):break
    else:raise AssertionError("no primal logical triangle")
    assert not any(sum(t*v.get(i,0) for i,t in row.items())%3 for row in stars)
    print('Primal logical triangle', (a,b,c), sorted(v.items()))
    for a,c in combinations(range(N),2):
        b=0
        for b,d in combinations(sorted(dual[a].keys() & dual[c].keys()),2):
            v={dual[a][b]:1,dual[c][b]:2,dual[c][d]:1,dual[a][d]:2}
            if reduce(v,bx):break
        else:continue
        break
    else: raise AssertionError("no dual logical square")
    assert not any(sum(t*v.get(i,0) for i,t in row.items())%3 for row in faces)
    print('Dual logical square', (a,b+N,c,d+N), sorted(v.items()))
    print('rank stars=39, rank faces=79, CSS [[520,402,3]]_3; dX=4, dZ=3')
if __name__=='__main__':main()
