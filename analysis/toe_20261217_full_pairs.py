"""Distinct-location Pauli pairs in the 169-wire batch, including injection branches."""
from pathlib import Path
from functools import lru_cache
import json,re
import numpy as np

from collections import Counter,defaultdict

def run(strict=False):
    stem=Path(__file__).with_name('toe_20261216_encoded_batch')
    D=json.loads(stem.with_suffix('.json').read_text())
    order=json.loads(Path(__file__).with_name('toe_20261216_burst_factory.json').read_text())['order']
    B=D['basis']
    corr={int(k):v for k,v in D['correction'].items()}
    X=[0]*169
    Z=[0]*169
    terms=[]
    n=1 # bit zero is the no-fault run

    locations=[]
    verify=[]
    parity=[]
    ops=Path(__file__).with_name('toe_20261217_checked_factory.qasm').read_text().splitlines()[7:]
    for i,row in enumerate(ops):
        op=row.split()[0]
        a,*rest=map(int,re.findall(r'q\[(\d+)\]',row))
        if op=='measure':
            X[a]^=1<<n
            locations.append(i)
            n+=1
            if 'verify' in row:verify.append(X[a])
            if 'parity' in row:parity.append(X[a])
            if '-> m[' in row:m=X[a]
            continue
        if op=='reset':X[a]=Z[a]=0
        elif op=='h':X[a],Z[a]=Z[a],X[a]
        elif op=='tdg':t=X[a]
        elif op=='if(m==1)':terms.append((t,m,X[a]))
        elif op=='cx':
            b,=rest
            X[b]^=X[a]
            Z[a]^=Z[b]
        elif op=='cz':
            b,=rest
            Z[a]^=X[b]
            Z[b]^=X[a]
        else:raise ValueError(row)
        for k in range(1,16 if rest else 4):
            for j,arr in enumerate([X,Z]*len([a,*rest])):
                if k>>j&1:arr[[a,*rest][j//2]]^=1<<n
            locations.append(i)
            n+=1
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

    assert len(terms)==15
    flags=[w for row in terms for w in row]
    for start in range(0,112,28):
        for mask in B:
            v=0
            for j in range(28):
                if mask>>j&1:v^=X[start+j]
            flags.append(v)
    rows=X[112:140]+Z[112:140]+flags+checks
    bits=np.unpackbits(np.array([list(v.to_bytes((n+7)//8,'little')) for v in rows],
                      dtype=np.uint8),axis=1,bitorder='little')[:,:n]
    groups=defaultdict(Counter)
    same=defaultdict(Counter)
    counts=Counter(locations)
    for i,col in enumerate(np.packbits(bits.T,axis=1,bitorder='little')[1:]):
        v=int.from_bytes(col.tobytes(),'little')
        sig=v>>137
        r=(v&((1<<137)-1))^((1<<56)-1&v)^reduce(v&((1<<56)-1))
        loc=locations[i]
        key=(r,15//counts[loc],int(loc>=3734))
        groups[sig][key]+=1
        same[sig,loc][key]+=1
    print(n,len(groups),len(groups[0]),sum(len(t)**2 for t in groups.values()),flush=True)
    chars=np.array([[(-1)**((i&j).bit_count()) for i in range(32)] for j in range(32)])
    parity=(1-chars[16+np.array(order)])/2
    @lru_cache(None)
    def evaluate(profile,z,flip):
        angles=np.array(profile).reshape(15,3)
        t,m,s=angles.T
        k0=1-(1-2*t)-2*m*(1-2*s)
        k1=1+(1-2*t)-2*(1-m)*(1-2*s)
        assert np.all((k1-k0)%4==0)
        span={0}
        for e,u in zip(k1-k0,order):
            if e%8:span.update({v^(16+u) for v in span})
        a=np.exp(1j*np.pi/4*(k0@parity+(np.arange(32)>>4)))
        amp=(chars[[v^z for v in span]]*a).reshape(-1,2,16).mean(axis=2)
        success=np.mean(abs(amp)**2)
        fidelity=np.mean(abs((amp[:,flip]+np.exp(-1j*np.pi/4)*amp[:,1-flip])/2)**2)
        return success,max(0.,success-fidelity)

    recovery={}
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
    logical=set()
    for l in range(16):
        v,w=(l>>2)<<7,0
        while v:
            a,b=dual[v.bit_length()-1]
            v^=a
            w^=b
        w=reduce(w^(B[7] if l&1 else 0)^(B[8] if l&2 else 0))
        logical.add(w)
        for e in good:recovery[e^w]=l
    assert len(recovery)==16*85
    def trial(r):
        l=recovery.get(r&((1<<56)-1))
        if l is None or (strict and (r&((1<<56)-1)) not in logical):return 0.,0.
        z=(l>>2&1)<<4
        for j in range(4):
            d=(r>>(101+9*j))&511
            if (strict and d&127) or d&127 not in corr:return 0.,0.
            d^=corr[d&127]
            if d&256:return 0.,0.
            z|=((d>>7)&1)<<j
        profile=(r>>56)&((1<<45)-1)
        acc,bad=evaluate(tuple((profile>>j)&1 for j in range(45)),z,l&1)
        return acc,acc if l&8 else bad
    assert trial(0)[0]>.999999 and trial(0)[1]<1e-10
    assert all(trial(r)[1]<1e-10 for r,w,h in groups[0])
    total=Counter()
    for collection,sign in [(groups,1),(same,-1)]:
        for c in collection.values():
            keys=list(c)
            for j,k in enumerate(keys):
                r,w,h=k
                for m in keys[:j+1]:
                    s,u,b=m
                    num=c[k]*(c[m]-int(k==m))//(2 if k==m else 1)
                    if num:total[h+b,r^s,w*u]+=sign*num
    out=[]
    for kind in range(3):
        cases=harm=loss=acc=0
        for (h,r,w),num in total.items():
            assert num>=0
            if kind!=h or not num:continue
            a,b=trial(r)
            cases+=num
            if b>1e-10:
                harm+=num
                loss+=num*w*b/225
            acc+=num*w*a/225
        out.append(dict(matched=cases,harmful=harm,loss=round(loss,8),accept=round(acc,8)))
    pairs=(len(locations)**2-sum(i*i for i in counts.values()))//2
    assert out[2]['matched']==1374139 and out[2]['harmful']==0
    return dict(singles=n-1,distinct_pairs=pairs,parts=out)
if __name__=='__main__':
    result=dict(standard=run(),strict=run(True))
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
