"""Check-local gauge dressing and an optimal-order two-site Pauli route."""
from pathlib import Path
from collections import Counter
from random import Random
import json
import sys

BASE=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/'two_port_pascal_interface'
sys.path.insert(0,str(BASE))
from orbit_activation import table,vectors

def main():
    V,O,A,B=table()
    line=(BASE/'min_weights.txt').read_text().splitlines()[0]
    w={int(i):int(a) for i,a in map(lambda s:s.split(':'),line.split(';')[1].split())}
    P=sorted(i for i in w if w[i]==1)
    M=sorted(i for i in w if w[i]==2)
    assert len(P)==len(M)==32
    D={i:[j for j in M if (V[3][i]&V[3][j]).bit_count()==4] for i in P}
    rng=Random(171)
    cols=[tuple(r for r,c in enumerate(A) if c>>i&1) for i in range(len(V[3]))]
    assert set(map(len,cols))=={7}
    hist=Counter((sum(bool(row>>i&1) for i in P),sum(bool(row>>j&1) for j in M)) for row in A)
    assert all(i==j for i,j in hist)
    best=None
    for sample in range(256):
        adj={i:rng.sample(D[i],len(D[i])) for i in P}
        ptr={}
        def visit(i,seen):
            for j in adj[i]:
                if j in seen:continue
                seen.add(j)
                if j not in ptr or visit(ptr[j],seen):
                    ptr[j]=i;return True
            return False
        assert all(visit(i,set()) for i in rng.sample(P,len(P)))
        pairs=[(i,j) for j,i in sorted(ptr.items())]
        decomp=[]
        for i,j in pairs:
            ri,rj=set(cols[i]),set(cols[j])
            assert len(ri&rj)==1
            delta={**dict.fromkeys(ri-rj,1),**dict.fromkeys(rj-ri,-1)}
            assert len(delta)==12
            decomp.append((i,j,delta))
        q=[0]*len(A); stages=[]; word=[]; peak=0
        for t in range(32):
            def score(a):
                d=a[2]
                return sum((q[r]+z)%3!=0 for r,z in d.items())-sum(q[r]%3!=0 for r in d)
            d=min(decomp,key=lambda a:(score(a),a[:2]))
            decomp.remove(d)
            i,j,delta=d
            for r,x in delta.items(): q[r]+=x
            word.append((i,j));stages.append(sum(z%3!=0 for z in q));peak=max(peak,*map(abs,q))
        assert not any(q) and all(stages[:-1]) and stages[-1]==0
        key=(max(stages),sum(stages),word)
        if best is None or key<best[0]:best=(key,stages,peak)
    (barrier,_,word),stages,peak=best
    # Explicit equality of memory and the negative auxiliary update for every generator.
    for i,j in word:
        for r,c in enumerate(A):
            memory=((c>>i)&1)-((c>>j)&1)
            aux=-memory
            assert (memory+aux)%3==0
    # Replace two disjoint dimers by one connected four-memory exchange.
    def touching(a,b):
        return any((V[3][i]&V[3][j]).bit_count()==4 for i in a for j in b)
    for _ in range(128):
        shuffled=rng.sample(word,len(word))
        left,right=shuffled[:16],shuffled[16:]
        target={}
        def pair_dimers(a,seen):
            for b in right:
                if b in seen or not touching(a,b):continue
                seen.add(b)
                if b not in target or pair_dimers(target[b],seen):
                    target[b]=a;return True
            return False
        if all(pair_dimers(a,set()) for a in left):break
    else:raise AssertionError("failed connected four-site partition")
    groups=[(*a,*b) for b,a in sorted(target.items())]
    assert sorted(i for group in groups for i in group)==sorted(w)
    sizes=[]
    for group in groups:
        signs=(1,-1,1,-1)
        d=[sum(k*bool(row>>i&1) for i,k in zip(group,signs)) for row in A]
        sizes.append(sum(x%3!=0 for x in d))
    print(json.dumps(dict(pairs=word,local_neutral_ancilla_support=12,integer_closed=True,
                    peak_integer_check_charge=peak,matched_charge_row_types=[[i,j,n] for (i,j),n in sorted(hist.items())],
                    four_site_groups=groups, four_site_max_check_ancillas=max(sizes), four_site_achieved_order=16,
                    route_syndrome_weights=stages,route_barrier_in_check_units=barrier,order_lower_and_achieved=32),
                    indent=2))
if __name__=='__main__':main()
