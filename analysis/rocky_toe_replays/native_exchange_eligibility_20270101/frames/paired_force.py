"""Exact invariant force sectors for free and torsion native quartets."""
import itertools as it,json,math
from pathlib import Path
from collections import Counter
from functools import reduce
import numpy as np
from cayley_u1 import matrices
from cayley_winding import forms
from phase_frames import reduce_col

def compact(X):
    d=math.gcd(*[int(v)for v in X.ravel()])
    return X if not d else X//d

def paired(H,V,B):
    # Fraction-free simultaneous Gram-Schmidt of word images, preserving
    # common linear coefficients on the two logical columns.
    basis=[];todo=[B.copy()];desc=['I'];maxnorm=0
    while todo:
        X=todo.pop(0);word=desc.pop(0)
        for j,Y in enumerate(basis):
            L=Y.T@X;a=int(L[0,0])
            if not np.array_equal(L,np.eye(2,dtype=object)*a):
                return {'transparent':False,'failure_word':word,'overlap_with_basis':j,'matrix':[[str(z)for z in r]for r in L]}
            d=int((Y.T@Y)[0,0])
            if a:X=compact(d*X-a*Y)
        M=X.T@X
        if not np.array_equal(M,np.eye(2,dtype=object)*M[0,0]):
            return {'transparent':False,'failure_word':word,'gram':[[str(z)for z in r]for r in M]}
        if not M[0,0]:continue
        X=compact(X);basis.append(X)
        todo.extend([H@X,V[:,None]*X]);desc.extend([word+'H',word+'V'])
    return {'transparent':True,'cyclic_dimension_per_logical':len(basis)}

def main():
    _,H,num,Q16,_=matrices();ids=np.flatnonzero(num==4)
    h=H[np.ix_(ids,ids)].real.astype(np.int64);I=np.eye(len(ids),dtype=np.int64)
    G=(h+12*I)@(h-4*I);Q=Q16[np.ix_(ids,ids)].real.astype(np.int64)
    B0=np.array([reduce_col((16*I-Q)@G),reduce_col(Q@G)]).T
    B=B0@np.array([[1,1],[1,-1]],int)//2
    n=np.array([[(s>>(7-i))&1 for s in ids]for i in range(8)],dtype=object)
    A,C,*_=forms();torsion=set(A)|set(C); rows=[];stats=Counter()
    for S in it.combinations(range(8),4):
        V=n[list(S)].sum(axis=0)-2;V=np.array(V,dtype=object)
        data=paired(h.astype(object)+24*I,V,B.astype(object))
        data.update(sites=S,torsion=S in torsion);rows.append(data)
        stats[(bool(data['torsion']),bool(data['transparent']),data.get('cyclic_dimension_per_logical'))]+=1
        assert data['transparent']!=(S in torsion)
    numeric=[]
    for S in [next(s for s in it.combinations(range(8),4)if s not in torsion),next(iter(sorted(torsion)))]:
        nS=np.array(n[list(S)].sum(axis=0),float)-2
        for t in (.1,.2,.5,1,2,4,5.9,8,16,32):
            e=np.linalg.eigvalsh(h+t*np.diag(nS))
            numeric.append({'sites':S,'torsion':S in torsion,'h':t,'low_gap':float(e[1]-e[0]),'next_gap':float(e[2]-e[1])})
            if S not in torsion and t<6:assert abs(e[1]-e[0])<1e-10
    out={'summary':[[list(k),v]for k,v in stats.items()],'cases':rows,'numeric':numeric,'protected_ground_interval':'abs(h)<6'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS',stats)
if __name__=='__main__':main()
