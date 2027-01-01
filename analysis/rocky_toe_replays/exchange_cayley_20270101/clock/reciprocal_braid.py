"""Energy-accounted Fibonacci recouplings on disjoint dual-rail repetition blocks.
Exact embedding of prior path TL into charge-conserving macro exchanges."""
from pathlib import Path
import json,math,itertools
import numpy as np
P=Path(__file__).resolve().parent
phi=(1+5**.5)/2

def words(n):return [i for i in range(1<<n) if not (i&(i>>1))]
def stage_cost(x,n):return sum(i+1 for i in range(n) if (x>>i)&1)
def encode(x,n):
    # One charge per dual-rail physical cell (lower rail stores probe, upper battery).
    L=n*(n+1)//2;u=v=0
    k=0
    for m in range(1,n+1):
      mask=((1<<m)-1)<<k
      if x>>(m-1)&1:u|=mask
      else:v|=mask
      k+=m
    return u,v,L

def tl(n):
    xs=words(n);idx={x:i for i,x in enumerate(xs)}
    mats=[]
    for i in range(1,n-1):
      P0=np.zeros((len(xs),len(xs)))
      for j,x in enumerate(xs):
        a=(x>>(i-1))&1;c=(x>>(i+1))&1
        if a!=c:continue
        b=(x>>i)&1;v=(phi,1.)
        for bp in (0,1):
          y=(x&~(1<<i))|(bp<<i)
          if y not in idx:continue
          P0[idx[y],j]=math.sqrt(v[b]*v[bp])/(phi*v[a])
      mats.append(P0)
    return xs,mats

def test(n):
    xs,ps=tl(n);N=len(xs);cost=np.array([stage_cost(x,n) for x in xs]);L=n*(n+1)//2
    charges=np.array([(u.bit_count(),v.bit_count()) for u,v,_ in (encode(x,n) for x in xs)])
    assert np.all(charges[:,0]==cost) and np.all(charges.sum(axis=1)==L)
    encoded=[encode(x,n)[:2] for x in xs];idx={w:i for i,w in enumerate(encoded)}
    # Actual physical local-block product SWAP acts on all m paired rails.
    # Matrix compression includes the single changed bit, conditioned on neighbors.
    residuals=[];braids=[];transitions=0;costchanges=0;max_local=0.
    u=np.exp(3j*np.pi/5)
    for i,A in enumerate(ps,start=1):
      m=i+1;k=i*(i+1)//2;mask=((1<<m)-1)<<k
      B=np.zeros_like(A)
      for j,x in enumerate(xs):
        a=(x>>(i-1))&1;c=(x>>(i+1))&1
        if a!=c:continue
        b=(x>>i)&1
        if a==1:B[j,j]=1;continue
        # Neighbors both zero: projector on (sqrt(phi)|0>+|1>)/phi.
        B[j,j]=(phi if b==0 else 1.)/phi**2
        probe,batt=encoded[j]
        # SWAP all constituent dual rails in stage, preserving every pair's charge.
        for r in range(k,k+m):
          bi=(probe>>r)&1;bj=(batt>>r)&1
          assert bi+bj==1
          if bi!=bj:probe^=1<<r;batt^=1<<r
        y=idx[probe,batt]
        B[y,j]=math.sqrt(phi)/phi**2
        assert abs(cost[y]-cost[j])==m
        assert charges[y,1]-charges[j,1]==-(cost[y]-cost[j])
        transitions+=1;costchanges+=1
      residuals.append(float(np.max(abs(A-B))))
      assert residuals[-1]<1e-14
      G=np.diag(charges.sum(axis=1))
      assert np.linalg.norm(G@B-B@G)<1e-10
      max_local=max(max_local,float(np.max(np.abs(np.diag(cost)@B-B@np.diag(cost)))))
      R=np.eye(N)+(u-1)*B
      assert np.max(np.abs(R.conj().T@R-np.eye(N)))<1e-14
      braids.append(R)
    br=[]
    for a,b in zip(braids,braids[1:]):
      z=float(np.max(np.abs(a@b@a-b@a@b)));assert z<1e-13;br.append(z)
    return dict(stages=n,physical_pairs=L,paths=N,swaps=transitions,cost_changing_transitions=costchanges,max_clock_only_commutator=max_local,macro_projector_residual=max(residuals),braid_residual=max(br,default=0.))

def reference_obstruction(n):
    # Finite local dual rail restarts are not catalytic on probe alone: the
    # complement battery labels encode the entire path, so ignoring them erases
    # all off-diagonal path coherences. Encode one nontrivial projected bond image.
    xs,ps=tl(n);A=ps[0];j=next(i for i in range(len(xs)) if np.count_nonzero(abs(A[:,i])>1e-12)==2)
    psi=A[:,j]/np.linalg.norm(A[:,j]);pure=np.outer(psi,psi)
    red=np.diag(np.diag(pure))
    assert np.linalg.matrix_rank(red,tol=1e-12)==2
    td=np.linalg.norm(pure-red,ord='nuc')/2
    return dict(stages=n,input=xs[j],probe_coherence_loss_trace_distance=float(td),battery_distinct_paths=len(set(encode(x,n)[1] for x in xs)))

def battery_lift(n):
    # Alternative common reservoir in B=[0,L]. On every complete total-energy
    # sector E in [Wmax,L], map |x> to |x,E-W(x)>; exact braid and W+B
    # conservation. At E=0 no nontrivial x is allowed: cannot have the same
    # full algebra at every lower/upper edge.
    xs,ps=tl(n);ws=[stage_cost(x,n) for x in xs];M=max(ws);L=2*M+2
    sectors={}
    for E in range(L+M+1):
      active=[x for x,w in zip(xs,ws) if 0<=E-w<=L]
      sectors[E]=len(active)
    assert all(sectors[E]==len(xs) for E in range(M,L+1))
    assert sectors[M-1]<len(xs) and sectors[L+1]<len(xs)
    # A finite normalized battery cannot be strictly shift-invariant. On K
    # consecutive levels, largest possible real overlap with one-step shift
    # equals cos(pi/(K+1)) (path adjacency PF). For m-step shifts the support
    # graph decomposes into residue paths, giving ceil(K/m).
    checks=[]
    for K in (4,8,16,32,64):
      for m in (1,2,3,5):
        S=np.zeros((K,K))
        if m<K:S[m:,:-m]=np.eye(K-m)
        r=float(np.linalg.eigvalsh((S+S.T)/2)[-1])
        target=math.cos(math.pi/(math.ceil(K/m)+1))
        assert abs(r-target)<1e-12
        checks.append(dict(levels=K,shift=m,max_overlap=r,coherence_loss=1-r))
    return dict(stages=n,maximum_cost=M,capacity=L,complete_sectors=L-M+1,smallest_complete=M,largest_complete=L,edge_dimensions=[sectors[M-1],sectors[L+1]],shift_controls=checks)

def main():
    out=dict(dual_rail=[test(n) for n in range(3,11)],traceout=[reference_obstruction(n) for n in range(3,11)],common_ladder=battery_lift(8))
    (P/'reciprocal_braid.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS',out['dual_rail'][-1],out['traceout'][-1])
if __name__=='__main__':main()
