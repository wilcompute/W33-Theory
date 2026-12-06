"""Pass the existing quadric/results.txt certificate as the argument."""
import json
import sys

def parity(x): return x.bit_count() & 1

def run(record):
    axes=record["allAxes"][:104]
    n=len(axes)
    labels=[[sum(1<<k for k in ids) if pol==p else 0 for p in ("X","Z")] for pol,ids in axes]
    def pair(v,w): return parity((v[0]&w[1])^(v[1]&w[0]))
    gram=[sum(pair(v,w)<<j for j,w in enumerate(labels)) for v in labels]
    shifts=[]
    for i in range(n):
        a=1<<i
        for j in range(i+1,n):
            a ^= parity(a&gram[j])<<j
        assert a%(1<<(i+1))==1<<i
        shifts.append(a)
    def mul(a,rows):
        out=0
        while a:
            low=a&-a
            out ^= rows[low.bit_length()-1]
            a ^= low
        return out
    shifted_gram=[mul(a,gram) for a in shifts]
    aug=[r|(1<<(n+i)) for i,r in enumerate(shifted_gram)]
    for i in range(n):
        j=next(j for j in range(i,n) if aug[j]>>i&1)
        aug[j],aug[i]=aug[i],aug[j]
        for j in range(n):
            if i!=j and aug[j]>>i&1: aug[j]^=aug[i]
    inverse=[r>>n for r in aug]
    duals=[sum(((r>>i)&1)<<j for j,r in enumerate(inverse)) for i in range(n)]
    assert all(sum(parity(g&d)<<i for i,g in enumerate(shifted_gram))==1<<j for j,d in enumerate(duals))
    print(json.dumps({"basis_rank":n,"triangular_map_checked":True,"dual_witnesses_checked":len(duals),
                      "minimal_random_bits":n,"coset_size":str(2**n),
                      "shift_maximum_basis_weight":max(x.bit_count() for x in shifts),
                      "witness_basis_masks_hex":[hex(x) for x in duals]},indent=2))
if __name__=="__main__":
    with open(sys.argv[1]) as f: run(json.loads(f.readlines()[-1]))
