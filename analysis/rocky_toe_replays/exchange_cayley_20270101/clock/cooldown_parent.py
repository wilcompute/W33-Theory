"""Uniform replicated-record cost, finite penalties, and hard-core RK parent.
Replay: python cooldown_parent.py. Requires numpy, scipy."""
import json, math
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
P=Path(__file__).resolve().parent

def words(n):
    a=[0,1] if n else [0]
    if n<2:return a
    return words(n-1)+[(1<<(n-1))|w for w in words(n-2)]
def cost(mask,n):return sum(i+1 for i in range(n) if (mask>>i)&1)
def legal_Z(n,q):
    a,b=1.,1.+q
    if n==0:return a
    for j in range(2,n+1):a,b=b,b+q**j*a
    return b

def block_partition(n,q,r):
    # L = sum_{i<=n} i physical cells, every physical cell has cost one.
    # r=exp(-beta J); edge factor r iff disagreement at internal equality
    # or both occupied at interstage exclusion.
    v=np.array([1.,q]);L=n*(n+1)//2
    eq=np.array([[1,r*q],[r,q]])
    ex=np.array([[1,q],[1,r*q]])
    for m in range(1,n+1):
        if m>1:v=v@ex
        for _ in range(m-1):v=v@eq
    return float(v.sum()),L

def physical_partition_checks():
    rows=[];checks=0
    for n in range(1,6):
      L=n*(n+1)//2
      internal=set()
      offset=0
      for m in range(1,n+1):
        internal.update(range(offset,offset+m-1));offset+=m
      for q in (.35,.75,1.):
        Z=legal_Z(n,q)
        for r in (.01,.2,1.):
          counts={}
          for w in range(1<<L):
            W=w.bit_count()
            k=sum((((w>>j)&1)!=((w>>(j+1))&1)) if j in internal else (((w>>j)&3)==3) for j in range(L-1))
            counts[W,k]=counts.get((W,k),0)+1
          z=sum(v*q**W*r**k for (W,k),v in counts.items())
          zt,_=block_partition(n,q,r)
          z0=sum(v*q**W for (W,k),v in counts.items() if k==0)
          assert abs(z-zt)<3e-10*max(1,z) and abs(z0-Z)<1e-10
          # coefficientwise bound from repair-to-zero injection
          for k in range(L):
            zk=sum(v*q**W for (W,j),v in counts.items() if j==k)
            assert zk<=Z*math.comb(L-1,k)*4**k+1e-10
            checks+=1
          rows.append(dict(stages=n,cells=L,q=q,r=r,legal_probability=Z/z))
    asym=[]
    for q in (.5,.9,1.):
      for J in (2.,4.,8.):
        for n in (10,30,100):
          r=math.exp(-J);z,L=block_partition(n,q,r);p=legal_Z(n,q)/z
          # disjoint adjacent pairs separated by >=1 unused cell, all inside
          # equality blocks (conditional pair defect probability >=q*r^3/4).
          K=sum((m+1)//3 for m in range(1,n+1) if m>=2)
          # We use only pair positions 0,1;3,4;... within each block. For
          # cross-boundary blocks, remove the last pair if it touches end.
          K=sum(max(0,m//3) for m in range(1,n+1))
          lo=math.exp(-(L-1)*math.log1p(4*r))
          hi=math.exp(K*math.log1p(-q*r**3/4))
          assert lo<=p+1e-12 and p<=hi+1e-12
          asym.append(dict(stages=n,cells=L,q=q,betaJ=J,legal_probability=p,legal_lower=lo,legal_upper=hi,disjoint_pairs=K))
    return dict(exact_coefficientwise_checks=checks,finite=rows,asymptotic=asym)

def rk(n,q):
    xs=sorted(words(n));idx={x:i for i,x in enumerate(xs)}
    assert len(xs)==len(set(xs))
    Z=legal_Z(n,q);psi=np.array([q**(cost(x,n)/2)/math.sqrt(Z) for x in xs])
    rows=[];cols=[];vals=[]
    for j,x in enumerate(xs):
      diagonal=0.
      for i in range(n):
        if i and (x>>(i-1))&1:continue
        if i<n-1 and (x>>(i+1))&1:continue
        z=q**(i+1);d=1+z
        diagonal+=(1 if (x>>i)&1 else z)/d
        y=x^(1<<i)
        rows.append(j);cols.append(idx[y]);vals.append(-math.sqrt(z)/d)
      rows.append(j);cols.append(j);vals.append(diagonal)
    H=coo_matrix((vals,(rows,cols)),shape=(len(xs),len(xs))).tocsr()
    assert abs(psi@psi-1)<1e-12
    resid=float(np.linalg.norm(H@psi))
    assert resid<1e-10
    # D^{-1} H D is minus the conditional-site heat-bath generator.
    D=diags(psi);Dinv=diags(1/psi)
    Q=-Dinv@H@D
    rs=float(np.max(np.abs(Q@np.ones(len(xs)))))
    assert rs<1e-9
    if len(xs)<6:ev=np.linalg.eigvalsh(H.toarray())[:2]
    else:ev=np.sort(eigsh(H,k=2,which='SA',v0=np.random.default_rng(42).normal(size=len(xs)),tol=1e-11,return_eigenvectors=False))
    gap=float(ev[1]-ev[0]);assert gap>=1/12-1e-10
    return dict(stages=n,q=q,dimension=len(xs),gap=gap,universal_lower=1/12,ground_residual=resid,generator_rowsum=rs)

def block_coupling():
    checks=0;largest=0.
    for x in np.linspace(0,1,21):
      for y in np.linspace(0,1,21):
        # Boundary forcing one endpoint's occupation to zero:
        # coupling common 00,01; residual comes only from 10.
        p10=x/(1+x+y)
        p01diff=y/(1+y)-y/(1+x+y)
        mean=p10+p01diff
        assert mean<=2/3+1e-15
        assert p10<=.5+1e-15 and p01diff<=1/6+1e-15
        checks+=1;largest=max(largest,mean)
    return dict(boundary_cases=checks,max_expected_disagreement=largest,proved_upper=2/3,proved_block_gap=1/3,proved_single_site_gap=1/12)

def full_illegal(n,q,J):
    N=1<<n;H=np.zeros((N,N));pen=np.zeros(N)
    for x in range(N):
      pen[x]=J*((x&(x>>1)).bit_count())
      H[x,x]=pen[x]
      for i in range(n):
        if (i and (x>>(i-1))&1) or (i<n-1 and (x>>(i+1))&1):continue
        z=q**(i+1);d=1+z
        H[x,x]+=(1 if (x>>i)&1 else z)/d
        H[x,x^(1<<i)]=-math.sqrt(z)/d
    # Every allowed update preserves the actual violated bond set.
    for x,y in zip(*np.where(np.abs(H-np.diag(np.diag(H)))>1e-14)):
      assert (x&(x>>1))==(y&(y>>1))
    bad=np.nonzero(pen>0)[0]
    eb=np.linalg.eigvalsh(H[np.ix_(bad,bad)])
    ev=np.linalg.eigvalsh(H)
    assert eb[0]>=J-1e-10 and ev[1]>=min(J,1/12)-1e-10
    return dict(stages=n,q=q,penalty=J,illegal_gap=float(eb[0]),full_gap=float(ev[1]-ev[0]))

def main():
    out=dict(physical=physical_partition_checks(),coupling=block_coupling(),
             rk=[rk(n,q) for n in (2,5,10,15,18) for q in (.3,.8,1.)],
             full=[full_illegal(n,q,J) for n in (3,5,7) for q in (.5,1.) for J in (.05,1.)])
    (P/'cooldown_parent.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS',out['physical']['exact_coefficientwise_checks'],out['coupling'],out['rk'][-1],out['full'][-1])
if __name__=='__main__':main()
