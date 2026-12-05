"""Independent F3 ranks for rank-six PG(5,2) orbit regions."""
from itertools import combinations
from collections import Counter
import json

def x2(a):
    b=a<<1
    return b^67 if b&64 else b  # x^6+x+1, primitive

def span(gs):
    out=[0]
    for x in gs:
        if x in out:return None
        out+= [a^x for a in out]
    return sum(1<<i for i in out)

def vectors(v):
    while v:
        low=v&-v
        yield low.bit_length()-1
        v^=low

def table():
    V={k:sorted({v for s in combinations(range(1,64),k) if (v:=span(s)) is not None}) for k in (2,3)}
    V[4]=sorted(sum(1<<a for a in range(64) if all((a&b).bit_count()%2==0 for b in vectors(v))) for v in V[2])
    assert [len(V[k]) for k in (2,3,4)]==[651,1395,651]
    assert len({x2(a) for a in range(1,64)})==63
    a=1; cyc=set()
    for _ in range(63):cyc.add(a);a=x2(a)
    assert a==1 and len(cyc)==63
    orbits=[]; rem=set(V[3]);root=span([1,2,4])
    for v in [root]+V[3]:
        if v not in rem:continue
        arr=[]
        while v not in arr:
            arr.append(v);rem.remove(v)
            v=sum(1<<x2(a) for a in vectors(v))
        orbits.append(arr)
    assert not rem and sorted(map(len,orbits))==[9]+[63]*22
    A=[];B=[]
    for v in V[2]:
        A.append(sum(1<<i for i,w in enumerate(V[3]) if v&w==v))
    for v in V[4]:
        B.append(sum(1<<i for i,w in enumerate(V[3]) if v&w==w))
    assert all((a&b).bit_count()%3==0 for a in A for b in B)
    return V,orbits,A,B

def rank(rows,keep=-1):
    piv={}
    for x in rows:
        a,b=x&keep,0
        while a|b:
            bit=1<<((a|b).bit_length()-1)
            w=piv.get(bit)
            if w is None:
                piv[bit]=(a,b) if a&bit else (b,a)
                break
            c,d=w
            if a&bit:c,d=d,c
            a,b=(a&~(c|d))|(c&~(a|b))|(b&d),(b&~(c|d))|(d&~(a|b))|(a&c)
    return len(piv)

def main():
    V,O,A,B=table(); idx={v:i for i,v in enumerate(V[3])}
    masks=[sum(1<<idx[v] for v in o) for o in O]
    allmask=(1<<len(V[3]))-1
    ra,rb=rank(A),rank(B)
    assert (ra,rb)==(589,589)
    def dims(r):
        s=r.bit_count()
        u,v=rank(A,r),rank(B,r)
        z,x=s-u-rb+rank(B,allmask^r), s-v-ra+rank(A,allmask^r)
        return (s,u,v,z,x)
    r0=masks[0];base=dims(r0);assert base==(63,63,63,0,0)
    privateA=[a for a in A if (a&r0).bit_count()==1]
    privateB=[b for b in B if (b&r0).bit_count()==1]
    assert len(privateA)==len(privateB)==252
    private=[Counter(sum(bool(a>>i&1) for a in checks) for i in range(len(V[3])) if not (r0>>i&1)) for checks in [privateA,privateB]]
    root=O[0][0]
    neighbor_counts=[sum((root&w).bit_count()==4 for w in o) for o in O]
    halo=0
    for m,n in zip(masks,neighbor_counts):
        if n:halo|=m
    extra=[(i,dims(r0|masks[i])) for i in range(1,len(O))]
    two=[((i,j),dims(r0|masks[i]|masks[j])) for i,j in combinations(range(1,len(O)),2)]
    out={'base':base,'private_row_contact_histogram':private,'root_contact_per_orbit':neighbor_counts,'contact_halo':dims(halo),
         'one_added':extra,'one_hist_logical':sorted(Counter(x[-2:] for _,x in extra).items()),
         'two_hist_logical':sorted(Counter(x[-2:] for _,x in two).items()),
         'two_live':[(i,x) for i,x in two if x[-1] or x[-2]]}
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
