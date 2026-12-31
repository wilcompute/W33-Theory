"""Binary closed loops, one new independent record per forward move."""
from growth import Mesh,sub,p,q
from itertools import product
import json

def test():
    M=Mesh()
    T=next(t for t in sorted(M.cells) if M.marked(t))
    labels={e:i for i,e in enumerate(sorted(M.deg))}
    masks=[]
    pivots=[]
    r=0
    for step in range(1000):
        x=M.vertices
        n=M.neighbors(T)
        r+=p
        k=int(r/q)
        r-=k*q
        supports=[(*T,x)]+[(*n[f],x) for f in n if T[0] in f][:k]
        T=M.block(T,T[0],k)
        for j,S in enumerate(supports):
            edges=list(sub(S,2))
            new=[e for e in edges if e not in labels]
            assert len(new)==(1 if j else 4)
            for e in new: labels[e]=len(labels)
            parity=0
            for a,b in edges:parity^=(1<<a)^(1<<b)
            assert parity==0 and all(e in M.deg for e in edges)
            masks.append(sum(1<<labels[e] for e in edges))
            pivots.append(1<<labels[new[0]])
        if step==0:
            for a,b in zip(masks[1:],pivots[1:]):
                assert all(not (m&b) for m in masks if m!=a)
    assert labels.keys()==M.deg.keys()
    def encode(bits):
        w=0
        for b,m in zip(bits,masks):
            if b:w^=m
        return w
    def decode(w):
        bits=[]
        for m,z in zip(masks[::-1],pivots[::-1]):
            b=int(bool(w&z))
            if b:w^=m
            bits.append(b)
        assert w==0
        return bits[::-1]
    for bits in [[1]*len(masks),[i*i%13<5 for i in range(len(masks))]]:
        assert decode(encode(bits))==bits
    words={encode(bits) for bits in product((0,1),repeat=12)}
    assert len(words)==4096
    return dict(bits=len(masks),edge_qubits=len(labels),distinct_first_12=len(words),
                minimum_first_12=min(w.bit_count() for w in words if w))
if __name__=='__main__':print(json.dumps(test(),indent=2))
