#!/usr/bin/env python3
"""Three-fermion affine code parent: two-body no-go, exact Pascal spectrum, virtual exchange."""
import math,itertools as it,json
from pathlib import Path
from collections import defaultdict,Counter
import numpy as np
from scipy.sparse import coo_matrix,eye
from scipy.sparse.linalg import eigsh
def parity(q):return (-1)**sum(q[i]>q[j] for i in range(len(q)) for j in range(i+1,len(q)))
def geometry(n):
    p=list(it.product(range(3),repeat=n));ix={x:i for i,x in enumerate(p)};v=len(p)
    dirs=[x for x in p if any(x) and next(y for y in x if y)!=2]
    lines=[];sig=[];di=[]
    for j,d in enumerate(dirs):
        remaining=set(range(v))
        while remaining:
            x=min(remaining);y=p[x];t=[ix[tuple((a+k*b)%3 for a,b in zip(y,d))] for k in range(3)]
            lines.append(tuple(sorted(t)));sig.append(parity(t));di.append(j);remaining.difference_update(t)
    return p,ix,dirs,lines,np.array(sig),np.array(di)
def cert(n):
    p,ix,dirs,lines,sg,di=geometry(n);v=len(p);K=len(dirs);l=len(lines);idx={t:i for i,t in enumerate(lines)}
    shifts=[]
    for i in range(n):
        for k in (1,2):
            shifts.append([ix[tuple((a+(k if j==i else 0))%3 for j,a in enumerate(x))] for x in p])
    # actual translation matrices in signed line basis, independent parent with supplied 3-particle translation
    rows=[];cols=[];vals=[]
    for j,t in enumerate(lines):
        for s in shifts:
            transformed=tuple(s[a] for a in t);i=idx[tuple(sorted(transformed))]
            assert sg[j]*parity(transformed)*sg[i]==1
            rows.append(i);cols.append(j);vals.append(1)
    L=2*n*eye(l)-coo_matrix((vals,(rows,cols)),shape=(l,l)).tocsr()
    # projected code vectors, independently verify parent annihilation
    U=np.zeros((l,K))
    for i,j in enumerate(di):U[i,j]=np.sqrt(3/v)
    assert np.linalg.norm(L@U)<1e-10
    # Fourier spectrum from explicit quotient characters.
    observed=Counter()
    for j,d in enumerate(dirs):
        inds=np.flatnonzero(di==j);pos=np.array([p[lines[i][0]] for i in inds]);block=L[inds,:][:,inds].toarray()
        for q in p:
            if sum(a*b for a,b in zip(q,d))%3:continue
            phase=np.exp(2j*np.pi*(pos@np.array(q)%3)/3)
            eig=3*sum(a!=0 for a in q)
            assert np.linalg.norm(block@phase-eig*phase)<1e-9
            observed[eig]+=1
    predicted={0:K}
    for w in range(1,n+1):predicted[3*w]=math.comb(n,w)*2**w*(3**(n-1)-1)//2
    predicted={a:b for a,b in predicted.items() if b}
    assert dict(observed)==predicted
    # shared one-body CAR hop. No externally fixed line translation. Actual Fock signs.
    # H0=Delta outside line, W=-h V, effective H2=-h²/Delta P V Q V P; H3=-h³/Delta² P V Q V Q V P.
    def hops(t):
        seen=set(t)
        for j,a in enumerate(t):
            for s in shifts:
                b=s[a]
                if b in seen:continue
                q=list(t);q[j]=b;yield tuple(sorted(q)),parity(q)
    def apply(vec):
        z=defaultdict(int)
        for t,a in vec.items():
            for q,s in hops(t):z[q]+=a*s
        return {t:a for t,a in z.items() if a}
    H2=np.zeros((l,l),int);H3=np.zeros((l,l),int)
    for j,t in enumerate(lines):
        a=apply({t:1});assert not set(a)&idx.keys()
        b=apply(a)
        for q,w in b.items():
            if q in idx:
                i=idx[q];H2[i,j]=-w*sg[i]*sg[j]
        b={q:w for q,w in b.items() if q not in idx}
        c=apply(b)
        for q,w in c.items():
            if q in idx:
                i=idx[q];H3[i,j]=-w*sg[i]*sg[j]
    assert np.array_equal(H2,H2.T) and np.array_equal(H3,H3.T)
    K2=U.T@H2@U;K3=U.T@H3@U
    assert np.linalg.norm(H2@U-U@K2)<1e-8 and np.linalg.norm(H3@U-U@K3)<1e-8
    # Reconstruct odd direction-space finite-difference operator.
    did={d:i for i,d in enumerate(dirs)}
    Adj=np.zeros((K,K),int)
    for j,d in enumerate(dirs):
        for a in range(n):
            for b in (1,2):
                q=list(d);q[a]=(q[a]+b)%3;q=tuple(q)
                if not any(q):continue
                sign=1
                if q not in did:q=tuple(2*x%3 for x in q);sign=-1
                Adj[did[q],j]+=sign
    Lodd=2*n*np.eye(K)-Adj
    analytic2=6*Lodd-18*n*np.eye(K)
    residual2=float(np.linalg.norm(K2-analytic2))
    residual3=float(np.linalg.norm(K3-3*K2))
    assert residual2<1e-8 and residual3<1e-8
    # two-body trace no-go: normalized maximal code mixture after one loss is maximally mixed on Lambda^2.
    # pair maps exactly once, prove by pair census independently.
    paircnt=Counter(tuple(sorted(pair)) for t in lines for pair in it.combinations(t,2))
    assert len(paircnt)==math.comb(v,2) and set(paircnt.values())=={1}
    return dict(n=n,v=v,logical_dimension=K,line_sector=l,nonline_sector=math.comb(v,3)-l,parent_spectrum=predicted,
        H2_nonzero=int(np.count_nonzero(H2)),H3_nonzero=int(np.count_nonzero(H3)),
        logical_H2_distinct_eigenvalues=list(np.round(np.linalg.eigvalsh(K2),9)),
        logical_H3_distinct_eigenvalues=list(np.round(np.linalg.eigvalsh(K3),9)),
        logical_H2_offdiag_max=float(np.max(abs(K2-np.diag(np.diag(K2))))),
        logical_H3_offdiag_max=float(np.max(abs(K3-np.diag(np.diag(K3))))),
        # negative same-direction translation coefficient modulo possible extra paths; examine fixed x->x+a.
        sample_translation_H3=[int(H3[idx[tuple(sorted(s[x] for x in lines[0]))],0]) for s in shifts],
        odd_operator_residual=residual2,third_proportional_residual=residual3,invariance_residual=float(max(np.linalg.norm(H2@U-U@K2),np.linalg.norm(H3@U-U@K3))))
out=dict(results=[cert(n) for n in (2,3,4)])
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
