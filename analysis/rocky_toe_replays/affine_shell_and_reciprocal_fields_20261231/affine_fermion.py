#!/usr/bin/env python3
"""Optimal one-particle loss code in Lambda^3(C^(3^n)), based on affine parallel classes."""
import itertools as it, json, math
from pathlib import Path
import numpy as np
def parity(seq):return (-1)**sum(seq[i]>seq[j] for i in range(len(seq)) for j in range(i+1,len(seq)))
def build(n):
    pts=list(it.product(range(3),repeat=n));ix={p:i for i,p in enumerate(pts)};v=len(pts)
    directions=[p for p in pts if any(p) and next(z for z in p if z)!=2]
    D=len(directions);assert D==(v-1)//2
    di={d:i for i,d in enumerate(directions)}
    enc=[];decoder={}
    for j,vec in enumerate(directions):
        unused=set(range(v));lines={}
        while unused:
            x=min(unused);p=pts[x]
            ordered=[ix[tuple((a+k*b)%3 for a,b in zip(p,vec))] for k in range(3)]
            triple=tuple(sorted(ordered));sgn=parity(ordered)
            lines[triple]=sgn;unused.difference_update(ordered)
            for a,i in enumerate(triple):
                residue=triple[:a]+triple[a+1:]
                assert residue not in decoder
                decoder[residue]=(j,i,sgn*(-1)**a)
        assert len(lines)==v//3
        enc.append(lines)
    assert len(decoder)==math.comb(v,2)==v*D
    # Unitary decoder signed pair permutation: every residue pair used exactly once.
    assert len(set((a,b) for a,b,c in decoder.values()))==v*D
    # GL and affine generators: elementary transvections, swaps, scaling, translations.
    checks=0
    gen=[]
    I=np.eye(n,dtype=int)
    for a in range(n):
        b=I.copy();b[a,a]=2;gen.append((b,np.zeros(n,int)))
        s=np.zeros(n,int);s[a]=1;gen.append((I,s))
        for j in range(n):
            if j==a:continue
            b=I.copy();b[a,j]=1;gen.append((b,np.zeros(n,int)))
    def transform(M,b):
        maps=[ix[tuple((M@np.array(p)+b)%3)] for p in pts]
        logical=[]
        for j,d in enumerate(directions):
            new=tuple(M@np.array(d)%3)
            sign=1 if new in di else -1
            new=new if sign==1 else tuple((2*a)%3 for a in new)
            q=di[new];logical.append((q,sign))
            for t,s in enc[j].items():
                tr=tuple(maps[a] for a in t)
                assert s*parity(tr)==sign*enc[q][tuple(sorted(tr))]
            assert len(enc[j])==len(enc[q])
        return logical
    for M,b in gen:
        x=transform(M,b);checks+=D*(v//3)
        assert len(set(q for q,s in x))==D
        if np.array_equal(M,I):assert x==[(i,1) for i in range(D)]
    z=transform(2*I,np.zeros(n,int));assert z==[(i,-1) for i in range(D)]
    # Single particle loss on arbitrary logical superposition and signed full decoder.
    rng=np.random.default_rng(n);a=rng.normal(size=D)+1j*rng.normal(size=D);a/=np.linalg.norm(a)
    # loss isometry full matrix output logical x erased orbital in decoded physical pairs.
    X=np.zeros((D,v,v),complex)
    for logical,lines in enumerate(enc):
        for t,s in lines.items():
            for k,i in enumerate(t):
                pair=t[:k]+t[k+1:];j,q,sign=decoder[pair]
                X[j,q,i]+=a[logical]*s*(-1)**k*sign/np.sqrt(v)
    target=a[:,None,None]*np.eye(v)[None,:,:]/np.sqrt(v)
    err=float(np.max(abs(X-target)));assert err<1e-12
    # Verify for n=4 the Sp(4,3) commutation incidence graph of direction labels.
    w33=None
    if n==4:
        J=np.block([[np.zeros((2,2),int),np.eye(2,dtype=int)],[-np.eye(2,dtype=int),np.zeros((2,2),int)]])
        P=np.array(directions);adj=(P@J@P.T)%3==0;np.fill_diagonal(adj,False)
        deg=adj.sum(1);assert np.all(deg==12)
        common=adj.astype(int)@adj.astype(int)
        assert np.all(common[adj]==2)
        assert np.all(common[~adj&~np.eye(D,dtype=bool)]==4)
        # orthogonal projective pairs generate isotropic projective 2-spaces
        ls=set()
        for i,j in zip(*np.where(np.triu(adj,1))):
            a1=P[i];a2=P[j];L=[]
            for x,y in it.product(range(3),repeat=2):
                if x==y==0:continue
                p=tuple((x*a1+y*a2)%3)
                if p not in di:p=tuple(2*z%3 for z in p)
                L.append(di[p])
            ls.add(tuple(sorted(set(L))))
        assert len(ls)==40 and all(len(x)==4 for x in ls)
        w33=dict(points=D,isotropic_lines=len(ls),degree=12,lambda_adjacent=2,mu_nonadjacent=4)
    return dict(n=n,orbitals=v,physical_three_sector=math.comb(v,3),logical_dimension=D,lines_per_direction=v//3,decoder_dimension=len(decoder),max_loss_isometry_residual=err,affine_sign_checks=checks,w33=w33)
out=dict(codes=[build(n) for n in [1,2,3,4]],bound="K s <= binom(s,2), s rank common one-body matrix; optimum floor((v-1)/2)")
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
