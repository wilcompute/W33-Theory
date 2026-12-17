"""Synthesize and certify one-error transparent Pauli generators."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import json
from math import lcm
import sympy as sp
import numpy as np
from scipy.optimize import linprog

def run():
    d=json.loads(Path(__file__).with_name('toe_20261216_cubic_memory.json').read_text())
    B=d['code_basis']
    L=d['ground'][1:3]
    C=[0]
    for w in B:C.extend([x^w for x in C])
    def syn(x,b):
        return sum(((x&w).bit_count()%2)<<j for j,w in enumerate(b))
    def mask(t):return sum(1<<j for j in t)
    M=list(map(mask,d['blocks']))
    Z=[w for w in M if not syn(w,L)]
    def syndrome(x,z):return syn(x,Z),syn(z,B)
    errors=[(a<<i,b<<i) for i in range(28) for a,b in [(1,0),(1,1),(0,1)]]
    decoder={syndrome(x,z):(x,z) for x,z in [(0,0)]+errors}
    assert len(decoder)==85
    doubles=Counter()
    for (a,b),(c,e) in combinations(errors,2):
        if (a|b)==(c|e):continue
        s=syndrome(a^c,b^e)
        doubles['alias' if s in decoder else 'flag']+=1
    def score(x):return sum(s*(-1)**((x&w).bit_count()%2) for w,s in zip(M,d['signs']))
    costs=[[score(x)-score(x^(1<<i)) for i in range(28)] for x in d['ground']]
    assert costs==[costs[0]]*4
    gates={}
    for name in ['Z1','Z2','ZZ','X1','X2']:
        X=name.startswith('X')
        u={'Z1':1,'Z2':2,'ZZ':3}.get(name)
        candidates=[]
        failed=[]
        for k in range(6 if X else 4,29,2):
            if X:
                candidates.extend(w for c in C if (w:=c^L[int(name[1])-1]).bit_count()==k)
            else:
                candidates.extend(w for t in combinations(range(28),k) if not syn(w:=mask(t),B) and syn(w,L)==u)
            A=np.array([[1]+[w>>i&1 for i in range(28)] for w in candidates],dtype=int).T
            b=[1]+[0]*28
            # exact inconsistency witness by augmented rank
            mat=sp.Matrix(A)
            if mat.rank()!=mat.row_join(sp.Matrix(b)).rank():
                failed.append(k)
                continue
            n=len(candidates)
            opt=linprog(np.ones(2*n),A_eq=np.hstack([A,-A]),b_eq=b,bounds=(0,None))
            assert opt.success
            keep=np.flatnonzero(abs(opt.x[:n]-opt.x[n:])>1e-8).tolist()
            coeff=list(mat[:,keep].gauss_jordan_solve(sp.Matrix(b))[0])
            den=lcm(*(int(x.q) for x in coeff))
            terms=[(candidates[i],int(x*den)) for i,x in zip(keep,coeff)]
            # LP dual certificate for minimum L1 at this locality
            dual=sp.Matrix([sp.Rational(float(x)).limit_denominator(1000000) for x in opt.eqlin.marginals])
            assert max(map(abs,mat.T*dual))<=1 and dual[0]*den==sum(abs(v) for w,v in terms)
            for x,z in decoder.values():
                assert sum(v*(-1)**(((z if X else x)&w).bit_count()%2) for w,v in terms)==den
            gates[name]=dict(weight=k,excluded=failed,den=den,terms=terms,l1=str(dual[0]),dual=list(map(str,dual)))
            break
    assert len(gates)==5
    assert doubles=={"flag":3402} and Counter(costs[0])=={38:27,54:1}
    assert all((g["weight"],g["l1"])==((10,"6") if k.startswith("X") else (6,"5")) for k,g in gates.items())
    return dict(gates=gates,decoder_size=len(decoder),double_errors=dict(doubles),flip_cost=costs[0])

if __name__=='__main__':
    data=run()
    print(data['double_errors'],[(k,v['weight'],v['l1'],len(v['terms'])) for k,v in data['gates'].items()])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
