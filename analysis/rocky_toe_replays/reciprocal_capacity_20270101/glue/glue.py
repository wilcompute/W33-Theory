"""Native toroidal gluing: reversible CRT encoder, local routed circuit, phase erasure."""
import sympy as s, numpy as np, json, math
from itertools import combinations,permutations,product
from collections import deque,Counter
from pathlib import Path
E=list(combinations(range(7),2));idx={e:i for i,e in enumerate(E)}
T=[(i,(i+1)%7,(i+3)%7) for i in range(7)]+[(i,(i+3)%7,(i+2)%7) for i in range(7)]
B=s.zeros(7,21)
for k,(i,j) in enumerate(E):B[i,k]=-1;B[j,k]=1
F=s.zeros(21,14)
for j,t in enumerate(T):
    for u,v in zip(t,t[1:]+t[:1]):F[idx[tuple(sorted((u,v)))],j]=1 if u<v else -1
W=s.Matrix([{1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}[(j-i)%7] for i,j in E])
Z=B.T[:,:-1].row_join(F[:,:-1]).row_join(W)
G=Z.T*Z;M=21*G.inv();A=21*Z.inv()
assert all(x.q==1 for x in M) and all(x.q==1 for x in A)
assert M*Z.T==A and A.T*G*A==441*s.eye(21)
M,A,Z=np.array(M,dtype=np.int64),np.array(A,dtype=np.int64),np.array(Z,dtype=np.int64)
bounds=[(0,6),(6,19),(19,21)]
def rref(a,p):
    a=np.array(a,dtype=np.int64).copy()%p
    nr,nc=a.shape; piv=[];r=0
    for c in range(nc):
        k=next((k for k in range(r,nr) if a[k,c]),None)
        if k is None:continue
        a[[r,k]]=a[[k,r]];a[r]=a[r]*pow(int(a[r,c]),-1,p)%p
        for k in range(nr):
            if k!=r:a[k]=(a[k]-a[k,c]*a[r])%p
        piv.append(c);r+=1
        if r==nr:break
    return a,piv
def rank(a,p):return len(rref(a,p)[1])
def inv(a,p):
    n=len(a)
    rr,piv=rref(np.column_stack([a,np.eye(n,dtype=np.int64)]),p)
    assert piv[:n]==list(range(n))
    return rr[:,n:]
def null(a,p):
    R,J=rref(a,p);n=a.shape[1];free=[j for j in range(n) if j not in J]
    out=np.zeros((n,len(free)),dtype=np.int64)
    for k,j in enumerate(free):
        out[j,k]=1
        for r,c in enumerate(J):out[c,k]=-R[r,j]%p
    assert not np.any(a@out%p)
    return out
def left(a,p,rows=None):
    n=a.shape[1]
    if not n:return np.zeros((0,a.shape[0]),dtype=np.int64)
    if rows is None:rows=rref(a.T,p)[1]
    x=np.zeros((n,a.shape[0]),dtype=np.int64);x[:,rows]=inv(a[rows],p)
    assert np.array_equal(x@a%p,np.eye(n,dtype=np.int64));return x
# Routing hardware on primal edge/vertex/dual-face incidence graph with two supplied harmonic anchors.
nodes=['e'+str(i) for i in range(21)]+['v'+str(i) for i in range(7)]+['f'+str(i) for i in range(14)]+['h0','h1']
adj={k:set() for k in nodes}
def edge(u,v):adj[u].add(v);adj[v].add(u)
for j,(u,v) in enumerate(E):
    edge('e'+str(j),'v'+str(u));edge('e'+str(j),'v'+str(v))
    for a in range(14):
        if F[j,a]:edge('e'+str(j),'f'+str(a))
edge('h0','e'+str(idx[(0,1)]));edge('h1','e'+str(idx[(0,2)]))
def path(u,v):
    q=deque([[u]]);seen={u}
    while q:
        p=q.popleft()
        if p[-1]==v:return p
        for x in sorted(adj[p[-1]]):
            if x not in seen:seen.add(x);q.append(p+[x])
    raise RuntimeError
def loc(k):
    return 'v'+str(k) if k<6 else 'f'+str(k-6) if k<19 else 'h'+str(k-19)
def route_gate(seq,u,v,c,p):
    path_=path(u,v)
    for a,b in zip(path_[:-2],path_[1:-1]):seq.append(('swap',a,b,0))
    seq.append(('sum',path_[-2],path_[-1],int(c)%p))
    for a,b in reversed(list(zip(path_[:-2],path_[1:-1]))):seq.append(('swap',a,b,0))
def prime(p):
    # reduced sector coordinates: use actual charge generator columns of M.
    js=[];ds=[];D_basis=[];P=[];bb=[]
    c=15 if p==7 else 7
    for lo,hi in bounds:
        mm=M[lo:hi,lo:hi]%p; j=rref(mm,p)[1];dd=len(j);js+= [lo+k for k in j];ds.append(dd)
        d=mm[:,j];D_basis.append(d);P.append(left(d,p))
        bb.append((c//(21//p))*mm[np.ix_(j,j)]%p)
    D=s.diag(*[s.Matrix(a) for a in D_basis]);D=np.array(D,dtype=np.int64)
    R=np.array(s.diag(*[s.Matrix(a) for a in P]),dtype=np.int64)
    K=np.array(s.diag(*[s.Matrix(a) for a in bb]),dtype=np.int64)
    assert rank(K,p)==sum(ds) and not np.any((D@R@A-A)%p)
    assert np.array_equal(R@D%p,np.eye(sum(ds),dtype=np.int64))
    Lall=R@A%p; piv=rref(Lall,p)[1];L=Lall[:,piv];r=len(piv);n=sum(ds)
    assert n==2*r and not np.any(L.T@K@L%p)
    cuts=np.cumsum([0]+ds);sl=[slice(cuts[i],cuts[i+1]) for i in range(3)]
    assert [rank(L[x],p) for x in sl]==ds
    # no nonzero gluing vector supported in one block: trace complement gives injective map.
    alone=[];co=[]
    for i in range(3):
        comp=np.concatenate([L[sl[j]] for j in range(3) if j!=i],axis=0)
        alone.append(r-rank(comp,p));co.append(null(L[sl[i]],p))
    assert alone==[0,0,0]
    codim=rank(np.concatenate(co,axis=1),p)
    ghz=2*(r-codim)
    eab=(ds[0]+ds[1]-ds[2]-ghz)//2
    eac=(ds[0]+ds[2]-ds[1]-ghz)//2
    ebc=(ds[1]+ds[2]-ds[0]-ghz)//2
    assert min(eab,eac,ebc,ghz)>=0 and 2*(eab+eac+ebc)+3*ghz==n
    # Construct exact block-local linear normal form; one of two GHZ states is in
    # the Fourier (parity-plane) basis.
    if p==7:
        u=co[1][:,0];v=co[0][:,0]
        hu=(L@u%p)[sl[2]];hv=(L@v%p)[sl[2]]
        jj=int(np.nonzero(hv)[0][0]);v=v*int(hu[jj])*pow(int(hv[jj]),-1,p)%p
        assert np.array_equal((L@u%p)[sl[2]],(L@v%p)[sl[2]])
        AB=[(u-v)%p]
        for c0 in co[2].T:
            if rank(np.column_stack(AB+[c0]),p)>len(AB):AB.append(c0)
        assert len(AB)==4
        epr=AB[1:];known=epr+[u,v]
        g=next(e for e in np.eye(r,dtype=np.int64) if rank(np.column_stack(known+[e]),p)==r)
        Cgen=np.column_stack(epr+[u,v,g])
        locbases=[(L@np.column_stack(epr+[u,g])%p)[sl[0]],
                  (L@np.column_stack(epr+[v,g])%p)[sl[1]],
                  (L@np.column_stack([u,g])%p)[sl[2]]]
        Uloc=np.array(s.diag(*[s.Matrix(inv(b,p)) for b in locbases]),dtype=np.int64)
        expected=np.zeros((12,6),dtype=np.int64)
        for i in range(3):expected[i,i]=expected[5+i,i]=1
        expected[3,3]=expected[10,3]=1
        expected[8,4]=expected[10,4]=1
        expected[4,5]=expected[9,5]=expected[11,5]=1
        assert np.array_equal(Uloc@L@Cgen%p,expected)
    else:
        Cgen=np.ones((1,1),dtype=np.int64)
        Uloc=np.diag([pow(int(v),-1,p) for v in L[:,0]])
        expected=np.ones((2,1),dtype=np.int64)
        assert np.array_equal(Uloc@L%p,expected)
    assert rank(Uloc,p)==n and rank(Cgen,p)==r
    # optimize left-inverse row pivot choice by nearest-neighbor routing cost.
    best=None
    for rows in combinations(range(n),r):
        if rank(L[list(rows)],p)!=r:continue
        J=left(L,p,list(rows));cost=sum(2*(len(path(loc(js[j]),'e'+str(piv[i])))-2)+1 for i,j in zip(*np.nonzero(J)))
        if best is None or cost<best[0]:best=(cost,J,list(rows))
    _,J,rows=best
    seq=[]
    for j,i in zip(*np.nonzero(L)):route_gate(seq,'e'+str(piv[i]),loc(js[j]),L[j,i],p)
    forward=len(seq)
    for i,j in zip(*np.nonzero(J)):route_gate(seq,loc(js[j]),'e'+str(piv[i]),-J[i,j],p)
    # Simulate full modular linear map on every hardware generator, including dirty scratch.
    Kmat=np.eye(len(nodes),dtype=np.int64);nidx={s:i for i,s in enumerate(nodes)}
    for gate,u,v,c0 in seq:
        i,j=nidx[u],nidx[v]
        assert v in adj[u]
        if gate=='swap':Kmat[[i,j]]=Kmat[[j,i]]
        else:Kmat[j]=(Kmat[j]+c0*Kmat[i])%p
    inp=[nidx['e'+str(i)] for i in piv];out=[nidx[loc(i)] for i in js];others=[i for i in range(len(nodes)) if i not in inp+out]
    assert not np.any(Kmat[np.ix_(inp,inp)]) and np.array_equal(Kmat[np.ix_(out,inp)],L)
    assert not np.any(Kmat[np.ix_(others,inp)])
    assert np.array_equal(Kmat[np.ix_(others,others)],np.eye(len(others),dtype=np.int64))
    assert not np.any(Kmat[np.ix_(inp+out,others)]) and not np.any(Kmat[np.ix_(others,inp+out)])
    assert rank(Kmat,p)==len(nodes)
    # Exact support enumeration on compressed labels; no ambient 124 billion simulation.
    x=np.array(list(product(range(p),repeat=r)),dtype=np.int64)
    y=x@L.T%p; assert len(np.unique(y,axis=0))==p**r
    assert not np.any((x-y@J.T)%p)
    assert not np.any(((Cgen@x.T).T@L.T@Uloc.T-x@expected.T)%p)
    q=[]
    for z in sl:q.append(np.sum((y[:,z]@K[z,z])*y[:,z],axis=1)*pow(2,-1,p)%p)
    assert not np.any(np.sum(q,axis=0)%p)
    hist=[]
    for j in range(3):
        h=np.bincount(q[j],minlength=p);hist.append(h.tolist())
        assert len(np.unique(y[:,sl[j]],axis=0))==p**ds[j]
    # Fourier erase harmonic: compute correction characters on AB for every H outcome.
    ab=L[:cuts[2],:];hh=L[sl[2],:];ba=K[:cuts[2],:cuts[2]];bh=K[sl[2],sl[2]]
    # For a measured H label h, phase h^T bh hh x; find a on AB with a^T ba ab = h^T bh hh.
    Rsolve=left(ba@ab,p).T # row right inverse to (ba@ab).T
    corr=Rsolve@hh.T@bh%p
    assert np.array_equal((ba@ab).T@corr%p,hh.T@bh%p)
    her=np.array(list(product(range(p),repeat=ds[2])),dtype=np.int64)
    # test all character matrix coefficients, not huge Fourier amplitude matrix.
    allc=her@corr.T%p
    assert not np.any((allc@ba@ab-her@bh@hh)%p)
    return dict(p=p,block_dims=ds,dimL=r,co_local_dims=[a.shape[1] for a in co],co_local_span_dim=codim,
      EPR_AB=eab,EPR_AH=eac,EPR_BH=ebc,GHZ=ghz,
      chosen_charge_columns=js,pivot_edges=piv,L=L.tolist(),pairing=K.tolist(),uncompute=J.tolist(),
      optimized_uncompute_rows=rows,encoder_basis_states=len(x),routing_sites=len(nodes),
      local_normal_form=Uloc.tolist(),normal_form_latent_basis=Cgen.tolist(),
      normal_form_support=expected.tolist(),
      single_coordinate_quadratic_phases=sum(int(K[j,j]!=0) for j in range(n)),
      two_coordinate_controlled_phases=sum(int(K[i,j]!=0) for i in range(n) for j in range(i+1,n)),
      routing_gates=len(seq),routing_forward=forward,routing_SUM_count=sum(a[0]=='sum' for a in seq),
      routing_SWAP_count=sum(a[0]=='swap' for a in seq),routing_schedule=seq,
      phase_histogram=hist,heralding_outcomes=len(her),erasure_correction=corr.tolist())
def automorphisms():
    tri={frozenset(t):t for t in T};positive=negative=0
    for perm in permutations(range(7)):
        ps=[tuple(perm[i] for i in t) for t in T]
        if set(map(frozenset,ps))!=set(tri):continue
        sig=[]
        for t in ps:
            z=tri[frozenset(t)];sig.append(1 if t in [z,z[1:]+z[:1],z[2:]+z[:2]] else -1)
        assert len(set(sig))==1
        if sig[0]==1:positive+=1
        else:negative+=1
    return dict(orientation_preserving=positive,orientation_reversing=negative)
def main():
    primes=[prime(7),prime(3)]
    # Exact overlap: product of prime Gauss polys normalized by subgroup sizes.
    conduct=21;x=s.Symbol('x');cyc=s.Poly(s.cyclotomic_poly(conduct,x),x)
    products=[]
    for j in range(3):
        pol=s.Poly(1,x,domain=s.ZZ);den=1
        for info in primes:
            p=info['p'];h=info['phase_histogram'][j];d=p**info['dimL'];den*=d
            pol=(pol*s.Poly(sum(a*x**(i*21//p) for i,a in enumerate(h)),x)).rem(cyc)
        conj=(s.Poly(sum(a*x**((-i)%21) for (i,),a in pol.terms()),x)).rem(cyc)
        norm=(pol*conj).rem(cyc)
        expected=[16807,50421,147][j]
        assert norm==s.Poly(den*den//expected,x)
        amp=sum(complex(a)*np.exp(2j*np.pi*i/21) for (i,),a in pol.terms())/den
        products.append(dict(sector=j,amplitude=[amp.real,amp.imag],exact_fidelity=f'1/{expected}',poly=str(pol.as_expr()),denominator=den))
    # Mirror convention reverses the face-boundary block. Check exact congruence and
    # residue maps, rather than inferring chirality from the automorphism census.
    S=np.diag([1]*6+[-1]*13+[1]*2)
    Zmir=Z@S
    Gint=Z.T@Z
    assert np.array_equal(Zmir.T@Zmir,Gint)
    assert np.array_equal(21*np.eye(21,dtype=np.int64),S@A@Zmir)
    assert np.array_equal(M@Zmir.T,S@A)
    assert np.array_equal(S@M@S,M)
    out=dict(gluing_order=352947,ambient_order=352947**2,prime_data=primes,
        phase_overlaps=products,missing_harmonic_fidelity=1/147,coherent_fourier_acceptance=1,
        measured_basis_only_fourier_acceptance=1/352947,mirror_convention_phase_invariant=True,automorphism=automorphisms())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    for a in primes:print({k:a[k] for k in ['p','block_dims','dimL','co_local_dims','co_local_span_dim','EPR_AB','EPR_AH','EPR_BH','GHZ','routing_gates','routing_SUM_count','routing_SWAP_count']})
    print(products,out['automorphism'])
if __name__=='__main__':main()
