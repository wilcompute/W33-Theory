"""Chirality-preserving boundary clipping census and matrix spectral audit.
No disk writes: run OPENBLAS_NUM_THREADS=1 python chiral.py.
"""
import numpy as np, scipy.sparse as sp, itertools, collections, json
# Exact path matching: greedy first edge is optimal for alternating-path components.
def ranks(L,keep,M):
    edges=[i for i in range(2*L-1) if (M!=0 or i%2==1) and keep>>i&3==3]
    matched=0; last=-2
    for i in edges:
        if i>last+1: matched+=1;last=i
    a=(keep & sum(1<<(2*i) for i in range(L))).bit_count()
    b=keep.bit_count()-a
    return a-matched,b-matched
# Exhaust all masks on last w layers, keeping the complete preceding free prefix.
out=[];rankchecks=0;maxres=0.;rng=np.random.default_rng(20261230)
for w in range(1,9):
    L=w+2; rec=collections.Counter(); nodes=collections.Counter()
    for mask in range(1<<(2*w)):
        keep=(mask<<4)|15
        k0=ranks(L,keep,0);kh=ranks(L,keep,2)
        assert k0[0]>=1 and k0[0]-k0[1]==kh[0]-kh[1]
        if k0==(1,0): assert kh[0]>=1
        if kh==(0,0): assert k0[1]>=1
        rec[(k0,kh)]+=1
        nodes[str(k0==(1,0))]+=1
    for subset in rng.integers(0,1<<(2*w),400):
        keep=(int(subset)<<4)|15
        P=[i for i in range(L) if keep>>(2*i)&1]
        Q=[i for i in range(L) if keep>>(2*i+1)&1]
        for M in [0,2,4,6]:
            D=np.diag(np.full(L,float(M)))+np.diag(-np.ones(L-1),-1)
            D=D[np.ix_(P,Q)]
            rank=np.linalg.matrix_rank(D,tol=1e-10)
            assert (len(P)-rank,len(Q)-rank)==ranks(L,keep,M)
            rankchecks+=1
    fib=[0,1]
    for j in range(2*w):fib.append(fib[-1]+fib[-2])
    assert nodes['True']==2**(w-1)
    assert sum(v for (k0,kh),v in rec.items() if kh==(0,0))==fib[2*w+1]
    assert all(kh==(1,0) for (k0,kh) in rec if k0==(1,0))
    total=1<<(2*w)
    out.append(dict(depth=w,masks=total,target_only=nodes['True'],no_high_trim_nodes=sum(v for (k0,kh),v in rec.items() if kh==(0,0)),joint_success=sum(v for (k0,kh),v in rec.items() if k0==(1,0) and kh==(0,0)),basis_census=[dict(zero=list(k0),high=list(kh),count=v) for (k0,kh),v in sorted(rec.items())]))
# A genuinely interacting ten-mode atom with one mode of each flavor in each of two
# adjacent boundary layers, plus interlayer density term. Two free spectator spin probes.
q=np.array([-9,-5,-1,7,8]); assert q.sum()==sum(q**3)==0
def car(n):
    N=1<<n;s=np.arange(N);bits=(s[:,None]>>np.arange(n))&1;c=[]
    for j in range(n):
        cols=s[bits[:,j]==1]; rows=cols^(1<<j)
        signs=np.array([(-1)**int(x&((1<<j)-1)).bit_count() for x in cols])
        c.append(sp.csr_matrix((signs,(rows,cols)),shape=(N,N),dtype=complex))
    return c,bits
c,bits=car(10);Q=bits@np.repeat(q,2);parity=bits.sum(1)%2
def singlet(i,j):return c[2*i]@c[2*j+1]-c[2*i+1]@c[2*j]
def pair(i):return c[2*i+1]@c[2*i]
def hop(i,j):return sum(c[2*i+k].conj().T@c[2*j+k] for k in range(2))
O=[singlet(0,1)@pair(3),hop(3,0)@pair(4),pair(2).conj().T@singlet(0,3),pair(1).conj().T@singlet(0,2),pair(2)@singlet(1,3)]
Hbase=sp.diags(2.*Q.astype(float)**2)+sum(o+o.conj().T for o in O)+1j*sp.diags(bits[:,8]+bits[:,9]-1)@(O[0]-O[0].conj().T)
# Local overlapping interlayer density interaction: not commuting with atom exchange.
V=sp.diags(.13*(bits[:,0]*bits[:,3]+bits[:,4]*bits[:,7]))
assert np.linalg.norm((V@Hbase-Hbase@V).data)>0
HA=Hbase+V
def blocks(H,Q,par):
    out=[]
    for ch in sorted(set(Q)):
      for p in [0,1]:
        ix=np.flatnonzero((Q==ch)&(par==p))
        if len(ix):
          vals,U=np.linalg.eigh(H[ix][:,ix].toarray());out.append((ix,vals,U))
    return out
ab=blocks(HA,Q,parity);levels=np.sort(np.concatenate([b[1] for b in ab]));E0=levels[0];delta=levels[1]-E0
assert delta>2*np.sqrt(2)-2-.26-1e-10
ix,ev,U=min(ab,key=lambda b:b[1][0]); psi=np.zeros(1024,complex);psi[ix]=U[:,0]
assert np.linalg.norm(Q*psi)<1e-9
A=HA-E0*sp.eye(1024,format='csr')
P=sp.csr_matrix(np.outer(psi,psi.conj()))
cc,b12=car(12);Q12=b12@np.r_[np.repeat(q,2),[-1,-1]];par12=b12.sum(1)%2
A12=sp.kron(sp.eye(4),A,format='csr')
Pe=sp.kron(sp.eye(4),sp.eye(1024,format='csr')-P,format='csr')
B=np.array([[1.,.4],[.25,.8]])
dd=[cc[10+i].conj().T for i in range(2)]
bb=[sum(B[j,i]*cc[4+j].conj().T for j in range(2)) for i in range(2)]
T=sum(sum(B[j,i]*(cc[4+j].conj().T@cc[10+i]+cc[10+i].conj().T@cc[4+j]) for j in range(2)) for i in range(2))
for i in range(2):assert np.linalg.norm((T@dd[i]-dd[i]@T-bb[i]).data)<1e-10
# Signed measure coefficients: addition and removal (conjugate removal amplitudes).
def amplitudes(ops,gs,E,bs):
    xx=[];FF=[]
    for s in [1,-1]:
      vectors=np.array([(o if s==1 else o.conj().T)@gs for o in ops]).T
      for indices,energies,U in bs:
        a=U.conj().T@vectors[indices]
        if s==-1:a=a.conj()
        xx.extend(s*(energies-E));FF.extend(a)
    return np.asarray(xx),np.asarray(FF)
num=[]; maxtransfer=0
for R in [1.,3.,10.,30.,100.,300.,1000.]:
    H=R*A12+T; bs=blocks(H,Q12,par12)
    ix,ev,U=min(bs,key=lambda a:a[1][0]);E=ev[0];gs=np.zeros(4096,complex);gs[ix]=U[:,0]
    zz,F=amplitudes(dd,gs,E,bs); zb,G=amplitudes(bb,gs,E,bs)
    assert np.max(abs(zz-zb))<1e-12
    er=np.linalg.norm(zz[:,None]*F-G)
    assert er<1e-8;maxtransfer=max(maxtransfer,er)
    assert np.linalg.norm(F.conj().T@F-np.eye(2))<1e-9
    assert np.linalg.norm(G.conj().T@G-B.T@B)<1e-9
    assert np.linalg.norm(F.conj().T@(zz[:,None]**2*F)-B.T@B)<1e-8
    tails=[]
    for eta in [.01,.1,1.]:
      Z=F[abs(zz)<eta];val=np.linalg.eigvalsh(Z.conj().T@Z)
      cutoff=max(eta, .4*R*delta)
      Y=G[abs(zb)<cutoff]; lower=np.eye(2)-B.T@B/cutoff**2-Y.conj().T@Y/eta**2
      assert np.min(np.linalg.eigvalsh(Z.conj().T@Z-lower))>-1e-8
      tails.append(dict(eta=eta,minimum_inside=float(val[0]),maximum_inside=float(val[1]),soft_gap_lower_bound=float(np.linalg.eigvalsh(lower)[0]),boundary_cutoff=cutoff))
    num.append(dict(R=R,atomic_excitation=float(np.vdot(gs,Pe@gs).real),matrix_transfer_residual=float(er),spectral_windows=tails))
print(json.dumps(dict(exact_mask_census=out,rank_checks=rankchecks,total_masks=sum(z['masks'] for z in out),anomaly_moments=[int(sum(q**i)) for i in [1,2,3,4]],atomic_gap=float(delta),atomic_ground=float(E0),overlap_norm=float(np.linalg.norm((V@Hbase-Hbase@V).data)),coupling_gram=(B.T@B).tolist(),many_body=num,max_transfer=maxtransfer),separators=(',',':')))
