"""Evaluate logical classes and cross-pairings of first direct-contact regions."""
from orbit_activation import table,vectors,rank,combinations
from paired_activation import null,pr
import json

def main():
    V,O,A,B=table();idx={v:i for i,v in enumerate(V[3])}
    os=[sorted(idx[v] for v in o) for o in O]; M=[sum(1<<x for x in o) for o in os]
    full=(1<<len(V[3]))-1
    def columns(rows):
        out=[0]*len(V[3])
        for i,r in enumerate(rows):
            for j in vectors(r):out[j]|=1<<i
        return out
    ca,cb=columns(A),columns(B)
    active=[];ZT=[];XT=[]
    for tail in combinations(range(1,len(O)),4):
        mask=sum(M[i] for i in (0,)+tail);sub=list(vectors(mask))
        Z=null(ca,sub)
        if not any((x|y)&M[0] for x,y in Z):continue
        X=null(cb,sub);assert any((x|y)&M[0] for x,y in X)
        old=mask^M[0];oldZ=null(ca,list(vectors(old)));oldX=null(cb,list(vectors(old)))
        nz=len(Z)-589+rank(B,full^mask);nx=len(X)-589+rank(A,full^mask)
        oz=len(oldZ)-589+rank(B,full^old);ox=len(oldX)-589+rank(A,full^old)
        active.append(dict(orbits=[0,*tail],logical=[nz,nx],without_propagation=[oz,ox],pair_rank=pr(X,Z)))
        XT+=X;ZT+=Z
    assert len(active)==5
    print(json.dumps(dict(active=active,cross_pair_rank=pr(XT,ZT)),indent=2))
if __name__=='__main__':main()
