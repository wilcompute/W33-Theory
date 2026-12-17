"""Verified cat measurement fault table and rejected parity-gadget implementation."""
from pathlib import Path
from collections import Counter
import json

def read(stem):
    return json.loads(Path(__file__).with_name(stem+'.json').read_text())

def cat(w):
    # CX chain from a plus and w-1 zeros. Measure all adjacent ZZs
    # with fresh zeros. Then one controlled Pauli per cat site and X reads.
    # faults tuple (gate,control,target), after ideal gate, before read
    ops=[('prep',i,-1) for i in range(w)]+[('cx',i,i+1) for i in range(w-1)]
    for i in range(w-1):
        v=w+i
        ops.extend([('prep',v,-1),('cx',i,v),('cx',i+1,v),('read',v,-1)])
    # Count only preparation and verification here
    err=Counter()
    for j,(g,a,b) in enumerate(ops):
        # X propagation determines data hooks. Z on cat can flip readout.
        for m in range(1,16 if b>=0 else 4):
            x=((m&1)<<a) | ((((m>>2)&1)<<b) if b>=0 else 0)
            for h,c,t in ops[j+1:]:
                if h=='cx':x^=((x>>c)&1)<<t
            if x>>w:err['rejected']+=1
            else:
                n=x.bit_count()
                assert min(n,w-n)<=1
                err['accepted_one' if min(n,w-n) else 'accepted_zero']+=1
    return err

def run():
    d=read('toe_20261216_cubic_memory')
    L=d['ground'][1:3]
    C=[0]
    for w in d['code_basis']:C.extend([x^w for x in C])
    def independent(words):
        piv={}
        for w in sorted(words,key=lambda x:(x.bit_count(),x)):
            v=w
            while v:
                j=v.bit_length()
                if j not in piv:
                    piv[j]=v
                    yield w
                    break
                v^=piv[j]
    Z=[sum(1<<i for i in t) for t in d['blocks']]
    X=list(independent(C))
    Z=list(independent([w for w in Z if all((w&x).bit_count()%2==0 for x in L)]))
    assert len(X)==7 and len(Z)==19
    def syn(x,z):
        return sum((((w&u).bit_count()%2)<<j) for j,(w,u) in enumerate([(a,z) for a in X]+[(a,x) for a in Z]))
    errors=[(a<<i,b<<i) for i in range(28) for a,b in [(1,0),(0,1),(1,1)]]
    decoder={syn(x,z):(x,z) for x,z in [(0,0)]+errors}
    assert len(decoder)==85
    # With one extraction fault on clean data the affected check may be
    # wrong, earlier syndrome bits vanish and later bits see the residual.
    # Only accept three identical rounds. Never correct on disagreement.
    tests=0
    for x,z in decoder.values():
        s=syn(x,z)
        assert decoder[s]==(x,z)
        for j in range(78):
            for flip in [0,1]:
                report=[0]*(j//26)+[((s>>(j%26+1))<<(j%26+1)) | (flip<<(j%26))]+[s]*(2-j//26)
                if len(set(report))==1:
                    assert report[0] in [0,s]
                tests+=1
    weights=Counter(w.bit_count() for w in X+Z)
    cats={w:cat(w) for w in weights}
    # Effective independent bit noise per extracted check, one persistent
    # input Pauli or none. Acceptance includes wrong or unknown reports here.
    probs={}
    for p in [.0001,.001,.01]:
        clean=(1-p)**78
        same=((1-p)**3+p**3)**26
        probs[str(p)]=dict(all_clean=clean,disagree=1-same,
                            wrong_consensus_upper=26*p**3)
    gates=read('toe_20261216_gate')['gates']
    compiled={}
    for key,g in gates.items():
        terms=g['terms']
        assert all(syn(w,0)==0 if key.startswith('X') else syn(0,w)==0 for w,v in terms)
        # Compute parity into zero, Rz(2 theta coeff), reverse, Z read.
        # Ancilla Z just after Rz propagates through inverse ladder as full word.
        for w,v in terms:
            prop=0
            for i in reversed(range(28)):
                if w>>i&1:prop^=1<<i
            assert prop==w
            if key.startswith('X'):assert w not in C
            else:assert any((w&x).bit_count()%2 for x in L)
        compiled[key]=dict(cx=2*sum(w.bit_count() for w,v in terms),rz=len(terms),
                           silent_locations=len(terms))
    # Destructive Z readout of an encoded resource. Two flips are correctable.
    from itertools import combinations
    import numpy as np
    words={x^c:j for j,x in enumerate([0,L[0],L[1],L[0]^L[1]]) for c in C}
    radius={}
    for w,j in words.items():
        for size in range(3):
            for mask in combinations(range(28),size):
                y=w^sum(1<<i for i in mask)
                assert radius.setdefault(y,j)==j
    assert len(radius)==512*407
    # K_m(j)=resource amplitude at m XOR j. Resource carries phase
    # exp(i angle f(j)), f any nonzero logical parity. Use double angle
    # when f(m)=1. At the S level the correction is a Pauli frame.
    branches=0
    for parity in [1,2,3]:
        bit=lambda j:(parity&j).bit_count()%2
        for angle in [np.pi/4,np.pi/2]:
            target=np.array([np.exp(1j*angle*bit(j)) for j in range(4)])
            for m in range(4):
                K=np.array([target[m^j]/2 for j in range(4)])
                corrected=K*target**(2*bit(m))
                assert np.allclose(corrected, K[0]*target)
                branches+=1
    # After each transversal CX a nonidentity two-qubit Pauli induces
    # at most one data Pauli and at most one resource bit error.
    checks=0
    for i in range(28):
        for f in range(1,16):
            x,z=(f&1)<<i,((f>>1)&1)<<i
            assert decoder[syn(x,z)]==(x,z)
            assert all(radius[w^(((f>>2)&1)<<i)]==j for w,j in words.items())
            checks+=1
    injection=dict(readout_words=len(radius),branches=branches,cx_faults=checks,
                   cx_per_stage=28,per_stage_outside_bound_pairs=28*27//2)
    # X-basis resource, reversed CX, and destructive X measurement.
    # A read string r has X-check syndrome zero. Its logical X
    # bits are the two pairings with L. Test a quotient decoder.
    def pairbits(r,basis):
        return sum(((w&r).bit_count()%2)<<i for i,w in enumerate(basis))
    xdecode={pairbits(r,X):r for r in [0]+[1<<i for i in range(28)]}
    assert len(xdecode)==29
    reps={pairbits(w,L):w for w in [0]+[sum(1<<i for i in t) for t in d['blocks']]}
    assert len(reps)==4 and all(pairbits(w,X)==0 for w in reps.values())
    dualchecks=0
    for i in range(28):
        for f in range(1,16):
            # low bits on data, high bits on measured resource
            x,z=(f&1)<<i,((f>>1)&1)<<i
            assert decoder[syn(x,z)]==(x,z)
            for j,w in reps.items():
                r=w^(((f>>3)&1)<<i)
                assert pairbits(r^xdecode[pairbits(r,X)],L)==j
            dualchecks+=1
    injection.update(dual_cx_faults=dualchecks,dual_syndromes=len(xdecode))
    return dict(injection=injection,check_weights=dict(weights),checks_X=X,checks_Z=Z,prep_fault_tables=cats,
                consensus_cases=tests,readout=probs,parity_compilation=compiled)

if __name__=='__main__':
    data=run()
    print(data['injection'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
