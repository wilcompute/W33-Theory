"""Expand the five-wire parity factory into two-logical-qubit CSS blocks."""
import json
from pathlib import Path
import numpy as np
from collections import Counter

def read(f):
    return json.loads(Path(__file__).with_name(f+'.json').read_text())

def run():
    d=read('toe_20261216_cubic_memory')
    steps=read('toe_20261216_burst_factory')['toggles']
    order=read('toe_20261216_burst_factory')['order']
    L=d['ground'][1:3]
    B=d['code_basis']+L
    def sites(w):return [i for i in range(28) if w>>i&1]
    def syn(w):return sum(((w&x).bit_count()%2)<<j for j,x in enumerate(B))
    z=next(t for t in d['blocks'] if syn(sum(1<<i for i in t))==128)
    G=B.copy()
    piv=[]
    for j in range(9):
        i=min(sites(G[j]))
        piv.append(i)
        for k in range(9):
            if k!=j and G[k]>>i&1:G[k]^=G[j]
    assert all([G[k]>>i&1 for i in piv]==[int(j==k) for j in range(9)] for k in range(9))
    q=['OPENQASM 2.0;','include "qelib1.inc";','qreg q[169];','creg m[1];','creg check[112];','creg sx[21];']
    def op(name,i):q.append(f'{name} q[{i}];')
    def cx(i,j):q.append(f'cx q[{i}],q[{j}];')
    def prep(a):
        for i in piv:op('h',a+i)
        for i,w in zip(piv,G):
            for j in sites(w):
                if i!=j:cx(a+i,a+j)
    def parity(a,inverse=False):
        for i in (z[:-1][::-1] if inverse else z[:-1]):cx(a+i,a+z[-1])
    def layer(a,b):
        for i in range(28):cx(a+i,b+i)
    for a in range(0,140,28):prep(a)
    for j,g in enumerate(steps):
        for i in g:layer(28*i,112)
        if j==15:break
        for i in range(140,168):op('reset',i)
        prep(140)
        parity(140)
        op('tdg',140+z[-1])
        parity(140,True)
        layer(112,140)
        parity(140)
        q.append(f'measure q[{140+z[-1]}] -> m[0];')
        parity(112)
        op('if(m==1) sdg',112+z[-1])
        parity(112,True)
    for i in range(112):
        op('h',i)
        q.append(f'measure q[{i}] -> check[{i}];')
    for j in range(21):
        op('reset',168)
        op('h',168)
        for i in sites(B[j%7]):cx(168,112+i)
        op('h',168)
        q.append(f'measure q[168] -> sx[{j}];')
    Path(__file__).with_suffix('.qasm').write_text('\n'.join(q)+'\n')
    # A measured resource parity suffices. Other resource bits factor because
    # amplitudes are constant on every coset of the kernel of the parity.
    words=[0]
    for w in G:words.extend([x^w for x in words])
    assert len(set(words))==512
    mask=sum(1<<i for i in z)
    for l in [0,*B]:
        for w in words:
            bit=lambda x:(x&mask).bit_count()%2
            assert ((-bit(w^l)-2*bit(w)*bit(l))-(-bit(l)-bit(w)))%8==0
    corr={0:0}
    for i in range(28):
        v=syn(1<<i)
        corr[v&127]=v
    assert len(corr)==29
    # Noise sweep. Five blocks, 9 X-basis character bits per block. Model
    # phase faults after physical transversal toggles, resolved injection
    # layer data-Z errors, check read flips, noisy syndrome and pulse errors.
    def simulate(N,p,eps,leak,eff,readerr,seed):
        rng=np.random.default_rng(seed)
        state=np.zeros((N,5),np.int16)
        flags=np.zeros(N,bool)
        col=np.array([syn(1<<i) for i in range(28)],np.int16)
        u=np.arange(32)
        bins=np.zeros((N,16))
        def faults(a,rate):
            n=rng.binomial(28*N,rate)
            # Uniform subset, independent Bernoulli per site
            t=rng.choice(28*N,n,replace=False)
            np.bitwise_xor.at(state[:,a],t//28,col[t%28])
        for slot,group in enumerate(steps):
            for j in group:
                state[:,j]^=state[:,4]
                t=rng.choice(28*N,rng.binomial(28*N,p),replace=False)
                f=rng.integers(1,4,len(t))
                for a,k in [(j,1),(4,2)]:
                    b=t[f&k!=0]
                    np.bitwise_xor.at(state[:,a],b//28,col[b%28])
                # One kick on both partners on an escaped leakage event,
                # followed by return. Detected events reject.
                t=rng.choice(28*N,rng.binomial(28*N,leak),replace=False)
                flags[t[rng.random(len(t))<eff]//28]=True
                for a in [j,4]:np.bitwise_xor.at(state[:,a],t//28,col[t%28])
            if slot==15:break
            faults(4,p)

            # Feedforward inversion leaves a +/- pi/2 error. Independent
            # injection branch flips the coherent overrotation sign.
            bins[:,order[slot]]=(1-2*rng.integers(2,size=N))*(eps+(rng.random(N)<readerr)*np.pi/2)
        for j in range(4):faults(j,readerr)
        sx=state[:,4]&127
        raw=np.repeat(sx[:,None],3,axis=1)
        for j in range(7):raw^=(rng.random(raw.shape)<readerr).astype(np.int16)<<j
        flags|=(raw!=raw[:,0,None]).any(axis=1)
        table=np.full(128,-1,np.int16)
        for i,v in corr.items():table[i]=v
        for j in range(5):
            c=table[raw[:,0] if j==4 else state[:,j]&127]
            flags|=c<0
            state[:,j]^=c
        flags|=((state[:,:4]&256)!=0).any(axis=1)
        idx=np.where(~flags)[0]
        patterns=np.array([[(int(a)&(16+b)).bit_count()%2 for b in range(16)] for a in u])
        signs=np.array([[(-1)**((int(a)&b).bit_count()) for a in u] for b in range(32)])
        bits=((state[idx]>>7)&1)@(1<<np.arange(5))
        waves=np.exp(1j*(bins[idx]@patterns.T))*signs[bits]
        # Integrate all 32768 independent raw phase patterns exactly by
        # convolving the 32 Walsh bins with their mask probabilities.
        weights=np.eye(32)[0]
        for t in range(17,32):weights=.99*weights+.01*weights[u^t]
        # Remove ideal phase of desired output before testing overlap.
        power=abs(waves@signs.T/32)**2
        success=power@(weights+weights[u^16])
        overlap=(power@weights)*(state[idx,4]&383==0)
        bad=success-overlap
        ratio=bad.sum()/success.sum()
        stderr=np.sqrt(((bad-ratio*success)**2).sum())/success.sum()
        return [float(success.sum()/N),float(ratio),float(stderr)]
    cases=[(0,0,0,0,0),(.0002,.01,.0001,0,.0005),(.0002,.01,.0001,.95,.0005),(.0002,.04,.0001,.95,.0005)]
    # Combine independent batches with acceptance weighting.
    noise={}
    for c in cases:
        a,b,se=np.array([simulate(60000,*c,431+j) for j in range(12)]).T
        noise[str(c)]=[float(a.mean()),float(a@b/a.sum()),float(np.linalg.norm(a*se)/a.sum())]
    assert abs(noise[str(cases[0])][1]-3.608768396532329e-5)<1e-12
    return dict(ops=dict(Counter(x.split()[0] for x in q[6:])),z=z,basis=B,correction=corr,
                shots=720000,noise=noise)
if __name__=='__main__':
    data=run()
    print(data['ops'],data['noise'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
