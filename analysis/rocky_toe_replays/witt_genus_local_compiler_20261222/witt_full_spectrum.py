"""Reconcile direct spectra with Gelfand-Feigin-Fuchs / Weinstein gap-three partition theorem."""
import json, collections, math
from pathlib import Path
import numpy as np
ns={}
exec(Path(__file__).with_name('witt_genus_hamiltonian.py').read_text().split('P=1000003;')[0],ns)
def energy(p):return (sum(i**3 for i in p)+2*sum(p)-3*sum(p)**2)//6
def alpha(p):return int(bool(p) and p[0]>=3)+sum(b-a>3 for a,b in zip(p,p[1:]))
pred={}
count=0;moment_checks=0;r=0
for w in range(49):
    spec=collections.Counter()
    for p in ns['parts'](w):
        if all(b-a>=3 for a,b in zip(p,p[1:])):spec[energy(p)]+=2**alpha(p)
    assert sum(spec.values())==len(ns['parts'](w))
    pred[w]=dict(sorted(spec.items()))
    by,dim,cols=ns['matrices'](w,'witt')
    M=[np.zeros((dim[k-1],dim[k]),dtype=np.int64) if k else np.zeros((0,dim[k]),dtype=np.int64) for k in range(len(dim))]
    for k in range(1,len(dim)):
        for j,c in enumerate(cols[k]):
            for i,v in c.items():M[k][i,j]=v
    observed=collections.Counter();mom=[0,0]
    for k,d in enumerate(dim):
        if not d:continue
        H=M[k].T@M[k]
        if k+1<len(dim):H+=M[k+1]@M[k+1].T
        vals=np.linalg.eigvalsh(H.astype(float))
        r=max(r,float(np.max(abs(vals-np.rint(vals)))));observed.update(map(int,np.rint(vals)))
        mom[0]+=int(np.trace(H));mom[1]+=int(np.sum(H*H))
    assert observed==spec,(w,observed,spec)
    for j in (1,2):assert mom[j-1]==sum(a**j*b for a,b in spec.items());moment_checks+=1
    count+=sum(spec.values())
# At fixed weight,length best spaced tuple via balanced residual offsets.
def best(w,k):
    q,r=divmod(w-3*k*(k-1)//2,k)
    if q<1:return None
    return tuple(q+3*j+(j>=k-r) for j in range(k))
# For P+(k), next best same-length after all residual offsets equal
# is (1,2,...,2,3), obtained by minimal unit transfer; at P-(k) no other length-k tuple.
checks=0;rows=[]
for k in range(2,201):
    for eps in (-1,1):
        w=k*(3*k+eps)//2
        options=[(energy(best(w,d)),d) for d in range(1,k)]
        if eps==1:options.append(((9*k*k-3*k-2)//2,k))
        g,d=min(options)
        formula=(9*k*k+( -9*k+2 if eps==-1 else -3*k-2))//2
        assert g==formula,(k,eps,g,formula)
        checks+=1
        if k<=10:rows.append({'rank':k,'weight':w,'genus':w//2 if w%2==0 else None,'gap':g,'degree':d})
print(json.dumps({'eigenvalues_compared':count,'integer_trace_checks':moment_checks,'max_integer_residual':r,'spectra':pred,'pentagonal_gap_minimization_cases':checks,'first_gap_values':rows},indent=2))
