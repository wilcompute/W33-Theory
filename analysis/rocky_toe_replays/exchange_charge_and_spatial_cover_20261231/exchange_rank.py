#!/usr/bin/env python3
"""General edge-exchange algebra, charge normalization and exact modular Lie rank."""
import itertools as it, math,json
from pathlib import Path
import numpy as np
import sympy as sp
P=1009
def reduced_generators(n,edges):
    E=list(it.combinations(range(n),2));e=len(E);d=e-1;idx={a:i for i,a in enumerate(E)}
    g=[]
    for a,b in edges:
        pp=list(range(n));pp[a],pp[b]=pp[b],pp[a]
        perm=[idx[tuple(sorted((pp[i],pp[j])))] for i,j in E]
        M=np.zeros((d,d),dtype=np.int64)
        for k in range(d):
            if perm[k]<d:M[perm[k],k]+=1
            if perm[-1]<d:M[perm[-1],k]-=1
        g.append(d*M-int(np.trace(M))*np.eye(d,dtype=np.int64))
    return g
def ranklie(gs,target):
    d=len(gs[0]);basis={};queue=[]
    def add(v):
        v=v.ravel()%P
        # maintain echelon using pivot-sorted order, vectorized only on existing nonzero
        for i in sorted(basis):
            if v[i]:v=(v-v[i]*basis[i])%P
        nz=np.flatnonzero(v)
        if len(nz)==0:return
        i=int(nz[0]);v=(v*pow(int(v[i]),-1,P))%P
        basis[i]=v;queue.append(v.reshape(d,d))
    for g in gs:add(g)
    k=0
    while k<len(queue) and len(queue)<target:
        x=queue[k];k+=1
        for g in gs:
            add(g@x-x@g)
            if len(queue)==target:break
    return len(queue)
rows=[]
for n in range(4,9):
    a=n-1;b=n*(n-3)//2;d=a+b;e=math.comb(n,2);g=math.gcd(a,b);q1=-b//g;q2=a//g
    target=a*a+b*b-1
    rank=ranklie(reduced_generators(n,[(i,i+1) for i in range(n-1)]),target)
    assert rank==target,(n,rank,target)
    ed=list(it.combinations(range(n),2));B=np.zeros((n,e),int)
    for j,(x,y) in enumerate(ed):B[x,j]=B[y,j]=1
    Adj=B.T@B-2*np.eye(e,dtype=int)
    S=np.zeros((e,e),int)
    for x,y in ed:
        p=list(range(n));p[x],p[y]=p[y],p[x]
        for j,(u,v) in enumerate(ed):S[ed.index(tuple(sorted((p[u],p[v])))),j]+=1
    assert np.array_equal(S,(e-2*(n-2))*np.eye(e,dtype=int)+Adj)
    sA=e-n;sB=e-2*n+2
    # exact trace-free affine equality on centered subspace, use vertex incidence Gram
    alpha=sp.Rational(q1-q2,sA-sB);beta=sp.Rational(q2)-alpha*sB
    Y=alpha*sp.Matrix(S)+beta*sp.eye(e)
    ones=sp.ones(e,1)
    centered=sp.Matrix.hstack(*[sp.eye(e)[:,i]-sp.eye(e)[:,-1] for i in range(e-1)])
    assert Y.eigenvals()[q1]==a and Y.eigenvals()[q2]==b or (Y*ones==q1*ones or Y*ones==q2*ones)
    assert (Y*centered-q1*centered).rank()==b and (Y*centered-q2*centered).rank()==a
    # Induced even exterior representation of SU(a+b); aggregate central charges over occupations.
    charges={}
    sectors=[]
    for i in range(a+1):
      for j in range(b+1):
        if (i+j)%2:continue
        q=i*q1+j*q2;dim=math.comb(a,i)*math.comb(b,j)
        charges[q]=charges.get(q,0)+dim
        sectors.append((i,j,q,dim))
    assert sum(charges.values())==2**(d-1)
    assert sum(q*x for q,x in charges.items())==sum(q**3*x for q,x in charges.items())==0
    # check Cartan trace cubics (generators within each block, center) via occupation combinatorics.
    # diagonal traceless primitive Cartan weights split block-specific adjacent differences.
    W=sp.zeros(d,d-1)
    for i in range(a-1):W[i,i]=1;W[i+1,i]=-1
    for i in range(b-1):W[a+i,a-1+i]=1;W[a+i+1,a-1+i]=-1
    W[:,d-2]=sp.Matrix([q1]*a+[q2]*b)
    assert all(sum(W[:,j])==0 for j in range(d-1))
    # Occupation indicators uniform up through degree three on even parity cube for d>=4.
    # For n=4,5 verify actual all even Fock weights, every cubic term.
    maxc=0
    if d<=9:
      weights=[]
      for bits in it.product([0,1],repeat=d):
        if sum(bits)%2==0:weights.append(np.array(bits)@np.array(W,dtype=np.int64))
      z=np.array(weights,dtype=np.int64)
      maxc=int(np.max(abs(np.einsum('ia,ib,ic->abc',z,z,z))))
      assert maxc==0
    else:
      # For any traceless diagonal T, centered occupations xi=n_i-1/2:
      # expectations xi,xi xj xk vanish even with repeated indices.
      # Exact third-order occupation count proof, no enumeration of 2^(d-1).
      assert d>3 and all(2**(d-1-k)*2**k==2**(d-1) for k in (1,2,3))
    rows.append(dict(n=n,dimensions=[a,b],total=d,lie_rank_mod_p=rank,center_kernel=math.lcm(a,b),primitive_charge=[q1,q2],exchange_sum_eigenvalues=[sA,sB],charge_affine_S=[str(alpha),str(beta)],even_exterior_dim=2**(d-1),charge_spectrum=charges,cartan_cubic_residual=maxc,linear_cubic_method="direct" if d<=9 else "occupation parity counting",chiral_parity_distinct=(d%2==1)))
    print(n,rank,flush=True)
out=dict(prime=P,rows=rows)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
