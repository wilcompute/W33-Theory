"""Propagate every single Pauli in the checked suffix and count accepted pairs."""
from pathlib import Path
from collections import Counter,defaultdict
import re,json
import numpy as np

def run():
    lines=Path(__file__).with_name('toe_20261217_checked_factory.qasm').read_text().splitlines()
    ops=lines[7:]
    start=next(i for i in range(len(ops)) if 'check[111]' in ops[i])+1
    assert start==3734
    X=[0]*169
    Z=[0]*169
    verify=[]
    parity=[]
    locations=[]
    for i,row in enumerate(ops[start:]):
        g=row.split()[0]
        a,*rest=map(int,re.findall(r'q\[(\d+)\]',row))
        if g=='reset':X[a]=Z[a]=0
        elif g=='h':X[a],Z[a]=Z[a],X[a]
        elif g=='cx':
            b,=rest
            X[b]^=X[a]
            Z[a]^=Z[b]
        elif g=='cz':
            b,=rest
            Z[a]^=X[b]
            Z[b]^=X[a]
        else:
            assert g=='measure'
            (verify if 'verify' in row else parity).append(X[a]^(1<<len(locations)))
            locations.append(i)
            continue
        for k in range(1,16 if rest else 4):
            for j,arr in enumerate([X,Z]*len([a,*rest])):
                if k>>j&1:arr[[a,*rest][j//2]]^=1<<len(locations)
            locations.append(i)
    checks=verify[:]
    for size in [12]*7+[4]*19:
        v=0
        for _ in range(size):v^=parity.pop(0)
        checks.append(v)
    assert len(checks)==160 and not parity
    # Reduce output frames modulo stabilizers, then test distance <= 1.
    d=json.loads(Path(__file__).with_name('toe_20261216_cat_injection.json').read_text())
    B=json.loads(Path(__file__).with_name('toe_20261216_encoded_batch.json').read_text())['basis']
    piv={}
    def reduce(v):
        for i in sorted(piv,reverse=True):
            if v>>i&1:v^=piv[i]
        return v
    for v in d['checks_X']+[z<<28 for z in d['checks_Z']]:
        w=reduce(v)
        assert w
        piv[w.bit_length()-1]=w
    assert all(reduce(v)==0 for v in B[:7])
    assert all(not ((z&x).bit_count()%2) for x in B for z in d['checks_Z'])
    good={reduce(k<<i) for i in range(28) for k in [0,1,1<<28,1+(1<<28)]}
    assert len(good)==85
    n=len(locations)
    bits=np.unpackbits(np.array([list(v.to_bytes((n+7)//8,'little')) for v in
                 X[112:140]+Z[112:140]+checks],dtype=np.uint8),axis=1,bitorder='little')[:,:n]
    groups=defaultdict(Counter)
    byloc=defaultdict(Counter)
    for i,col in enumerate(np.packbits(bits.T,axis=1,bitorder='little')):
        f=int.from_bytes(col.tobytes(),'little')
        syndrome=f>>56
        residue=reduce(f&((1<<56)-1))
        groups[syndrome][residue]+=1
        byloc[syndrome,locations[i]][residue]+=1
    assert set(groups[0])<=good
    logical={reduce((B[7] if i&1 else 0)^(B[8] if i&2 else 0)) for i in range(4)}
    # Find Z logicals as duals to the final two basis rows.
    dual={}
    for i in range(28):
        v=sum(((x>>i)&1)<<j for j,x in enumerate(B))
        w=1<<(28+i)
        while v:
            j=v.bit_length()-1
            if j not in dual:
                dual[j]=(v,w)
                break
            v^=dual[j][0]
            w^=dual[j][1]
    for j in [7,8]:
        v,w=1<<j,0
        while v:
            a,b=dual[v.bit_length()-1]
            v^=a
            w^=b
        logical.update({r^reduce(w) for r in logical})
    assert len(logical)==16
    logical.remove(0)
    wrong={r^e for r in logical for e in good}
    assert not wrong & good
    distribution=Counter()
    def pairs(g,sign):
        count=bad=undetected=miscorrect=0
        for c in g.values():
            m=sum(c.values())
            count+=m*(m-1)//2
            bad+=sum(a*b for x,a in c.items() for y,b in c.items() if x<y and x^y not in good)
            for x,a in c.items():
                for y,b in c.items():
                    if x<y:
                        distribution[x^y]+=sign*a*b
                        if x^y in logical:undetected+=a*b
                        if x^y in wrong:miscorrect+=a*b
        return np.array([count,bad,undetected,miscorrect])
    accepted,outside,undetected,miscorrect=map(int,pairs(groups,1)-pairs(byloc,-1))
    buckets=defaultdict(list)
    for r,m in distribution.items():
        if m and r not in good:
            buckets[min([r]+[r^l for l in logical])].append(m)
    assert sum(map(sum,buckets.values()))==outside
    L=len(ops)
    return dict(prefix=start,suffix=L-start,total=L,single=n,accepted=sum(groups[0].values()),
                accepted_nontrivial=sum(groups[0].values())-groups[0][0],
                pairs_accepted=accepted,pairs_outside_radius_one=outside,
                pairs_nonidentity_logical=undetected,pairs_logical_after_radius_one_decode=miscorrect,
                ambiguous_syndromes=sum(len(c)>1 for c in buckets.values()),
                minimum_wrong_pairs=sum(sum(c)-max(c) for c in buckets.values()),
                union_coefficient=L*(L-1)//2)
if __name__=='__main__':
    result=run()
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
