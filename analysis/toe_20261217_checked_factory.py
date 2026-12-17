"""All single-CX Pauli locations in the 169-wire batch, including injection branches."""
from pathlib import Path
from functools import lru_cache
import json,re
import numpy as np

def run(allops):
    stem=Path(__file__).with_name('toe_20261216_encoded_batch')
    D=json.loads(stem.with_suffix('.json').read_text())
    order=json.loads(Path(__file__).with_name('toe_20261216_burst_factory.json').read_text())['order']
    B=D['basis']
    corr={int(k):v for k,v in D['correction'].items()}
    X=[0]*169
    Z=[0]*169
    terms=[]
    n=1 # bit zero is the no-fault run
    loc=[]
    leak=[0]*169
    # Append two leakage cases per CX after all ordinary cases.
    offset=1+3153*15+3*(441+334+15+15)+148 if allops else 1+3153*15

    positions=[]
    kinds=[]
    for line,row in enumerate(stem.with_suffix('.qasm').read_text().splitlines()[6:],7):
        op=row.split()[0]
        a,*rest=map(int,re.findall(r'q\[(\d+)\]',row))
        if allops and op=='measure':
            X[a]^=1<<n
            positions.append((line,a,-1,1))
            kinds.append(op)
            n+=1
        if op=='reset':X[a]=Z[a]=leak[a]=0
        elif op=='h':X[a],Z[a]=Z[a],X[a]
        elif op=='cx':
            b,=rest
            X[b]^=X[a]
            Z[a]^=Z[b]
            for j,arr in enumerate([X,Z,X,Z]):
                arr[[a,a,b,b][j]]^=sum(1<<(k-1) for k in range(1,16) if k>>j&1)<<n
            Z[a]^=leak[b]
            Z[b]^=leak[a]
            for l in (a,b):
                leak[l]|=1<<offset
                Z[l]|=1<<offset
                offset+=1
            loc.append((line,a,b))
            positions.extend((line,a,b,k) for k in range(1,16))
            kinds.extend([op]*15)
            n+=15
        elif op=='tdg':t=X[a]
        elif op=='measure':
            if a>=140 and a<168:m=X[a]
            # Check and sx wires retained in X frame. Save each recycled sx result.
            if a==168:terms.append(X[a])
        elif op=='if(m==1)':
            # Keep conditional phases separate. The raw bit before readout
            # is uniformly random. Measured parity offset m flips feedforward.
            terms.append((t,m,X[a]))
        else:raise ValueError(row)
        if allops and op not in ('measure','cx'):
            # after a conditional slot also count faults when it is idle
            X[a]^=5<<n
            Z[a]^=6<<n
            positions.extend((line,a,-1,k) for k in range(1,4))
            kinds.extend([op]*3)
            n+=3
    assert n==1+len(positions) and len(terms)==36 and offset==n+6306
    total=offset
    def unpack(rows):
        return np.unpackbits(np.array([np.frombuffer(x.to_bytes((total+7)//8,'little'),dtype=np.uint8)
            for x in rows]),axis=1,bitorder='little')[:,:total].T.astype(np.int64)
    xout=unpack(X[112:140])@(1<<np.arange(28))
    synd=unpack(terms[15:]).reshape(total,3,7)@(1<<np.arange(7))
    data=unpack(X[:112]+Z[112:140]).reshape(total,5,28)@np.array([[w>>i&1 for w in B] for i in range(28)])%2
    data=data@(1<<np.arange(9))
    bits=unpack([w for row in terms[:15] for w in row]).reshape(total,15,3)
    frames={0:0}
    for i,w in enumerate(B):frames.update({u^w:a^int(i==7) for u,a in list(frames.items())})
    recover={u^e:a for u,a in frames.items() for e in [0]+[1<<j for j in range(28)]}
    assert len(recover)==29*512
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
    def trial(i,extra):
        if len(set(synd[i]))!=1 or synd[i,0] not in corr:return 0.,0.
        d=[int(x) for x in data[i]]
        for j in range(4):
            if d[j]&127 not in corr:return 0.,0.
            d[j]^=corr[d[j]&127]
            if d[j]&256:return 0.,0.
        if extra==2 and synd[i,0]!=0:return 0.,0.
        d[4]^=corr[synd[i,0]]
        lookup=recover if extra else frames
        if extra==2 and (d[4]&127 or xout[i] not in frames):return 0.,0.
        if extra:
            if d[4]&127 not in corr or xout[i] not in lookup:return 0.,0.
            d[4]^=corr[d[4]&127]
        z=sum(((w>>7)&1)<<j for j,w in enumerate(d))
        acc,bad=evaluate(tuple(bits[i].flat),z,lookup.get(xout[i],0))
        if xout[i] not in lookup or d[4]&383:bad=acc
        return acc,bad
    result={}
    for extra in [0,1,2]:
        assert np.allclose(trial(0,extra),(1,0))
        bad=np.array([trial(i,extra)[1] for i in range(1,n)])
        bad[bad<1e-10]=0
        leakbad=np.array([trial(i,extra)[1] for i in range(n,total)])
        leakbad[leakbad<1e-10]=0
        by_kind={}
        for k in sorted(set(kinds)):
            sub=bad[np.array(kinds)==k]
            by_kind[k]=[len(sub),int((sub>0).sum()),float(sub.sum()/(15 if k=='cx' else 1 if k=='measure' else 3))]
        result[['as_exported','ideal_cleanup','zero_syndrome'][extra]]=dict(by_kind=by_kind,
            leakage_cases=total-n,leakage_slope=float(leakbad.sum()/2),
            witness=positions[int(np.argmax(bad))] if bad.max()>0 else None)
    return result
def export():
    data=json.loads(Path(__file__).with_name('toe_20261216_cat_injection.json').read_text())
    src=Path(__file__).with_name('toe_20261216_encoded_batch.qasm').read_text().splitlines()
    q=src[:src.index('reset q[168];')]
    q[q.index('creg sx[21];')]='creg verify[134];\ncreg parity[160];'
    a=b=0
    for axis in ['X','Z']:
        for w in data['checks_'+axis]:
            sites=[112+i for i in range(28) if w>>i&1]
            cat=list(range(140,140+len(sites)))
            for i in cat:q.append(f'reset q[{i}];')
            q.append('h q[140];')
            for i in cat[1:]:q.append(f'cx q[{i-1}],q[{i}];')
            for i in cat[1:]:
                q.extend(['reset q[168];',f'cx q[{i-1}],q[168];',f'cx q[{i}],q[168];',
                          f'measure q[168] -> verify[{a}];'])
                a+=1
            for i,j in zip(cat,sites):
                q.append(f'c{axis.lower()} q[{i}],q[{j}];')
            for i in cat:
                q.extend([f'h q[{i}];',f'measure q[{i}] -> parity[{b}];'])
                b+=1
    assert a==134 and b==160
    Path(__file__).with_suffix('.qasm').write_text('\n'.join(q)+'\n')
    from collections import Counter
    return dict(Counter(row.split()[0] for row in q[6:]))

if __name__=='__main__':
    d=run(True)
    assert not any(v[1] for v in d['zero_syndrome']['by_kind'].values())
    d['replacement_ops']=export()
    print(d)
    Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=2)+'\n')
