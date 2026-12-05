"""Prepare exact cosets for the smallest two-port full neighborhood."""
from orbit_activation import table,vectors
from paired_activation import null,pr,dot,add
from itertools import product

def main():
    V,O,A,B=table();S=O[0]
    ids=[i for i,u in enumerate(V[3]) if (u&S[0]).bit_count()>=4 or (u&S[1]).bit_count()>=4]
    assert len(ids)==171
    def columns(rows):
        out=[0]*len(V[3])
        for i,r in enumerate(rows):
            for j in vectors(r):out[j]|=1<<i
        return out
    z=null(columns(A),ids);x=null(columns(B),ids)
    assert len(z)==len(x)==15 and pr(x,z)==1
    a,b=next((u,v) for u,v in product(z,x) if dot(u,v))
    if dot(a,b)==2:b=b[::-1]
    def normalize(K,g,dual):
        J=[g]
        i=next(i for i,u in enumerate(K) if dot(u,dual))
        for k,u in enumerate(K):
            if k==i:continue
            v=dot(u,dual)
            J.append(u if not v else add(*u,*(g[::-1] if v==1 else g)))
        assert all(not dot(x,dual) for x in J[1:])
        for l,r in J:
            print(''.join('1' if l>>i&1 else '2' if r>>i&1 else '0' for i in ids))
    print(*ids)
    normalize(z,a,b)
    normalize(x,b,a)
if __name__=='__main__':main()
