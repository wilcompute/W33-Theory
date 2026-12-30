#!/usr/bin/env python3
"""Pati–Salam completion of the exact quartet, and genuine bare-hop susceptibility."""
import json,itertools,math,numpy as np,scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from collections import defaultdict

eps=np.array([[0,1],[-1,0]],np.int64); M=np.kron(eps,eps)
def sign(a):return (-1)**sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))
def mapmode(a,u):
    s,f=divmod(u,2)
    if a==3:return (14 if f==0 else 12)+s
    return 2*a+s+6*f

def quartet():
    terms={}; right=defaultdict(int)
    for u in itertools.product(range(4),repeat=4):
        a,b,c,d=u;v=int(M[a,b]*M[c,d]+M[a,c]*M[b,d]+M[a,d]*M[b,c])
        if v:
            terms[tuple(4*i+x for i,x in enumerate(u))]=v
            mapped=tuple(mapmode(i,x) for i,x in enumerate(u))
            right[tuple(sorted(mapped))]+=v*sign(mapped)
    return terms,dict(right)

def right_monomials(pair):
    D=defaultdict(int)
    for colors in itertools.permutations(range(3)):
      sg=sign(colors)
      for u,v,w,z in itertools.product(range(2),repeat=4):
        x=int(eps[u,w]*eps[v,z]+eps[v,w]*eps[u,z])
        if pair==0:m=(2*colors[0]+u,2*colors[1]+v,6+2*colors[2]+w,12+z)
        else:m=(6+2*colors[0]+u,6+2*colors[1]+v,2*colors[2]+w,14+z)
        D[tuple(sorted(m))]+=x*sg*sign(m)
    assert all(v%2==0 for v in D.values())
    return {k:v//2 for k,v in D.items() if v}

N=2**16;states=np.arange(N,dtype=np.int64)
par=np.fromiter(((-1)**i.bit_count() for i in range(N)),np.int64,N)
def sparseA(terms):
    rr=[];cc=[];vv=[]
    for modes,v in terms.items():
        mask=sum(1<<i for i in modes); x=states[(states&mask)==0]; dest=x.copy();sg=np.ones(len(x),np.int64)
        for i in modes[::-1]:
            sg*=par[dest&((1<<i)-1)];dest|=1<<i
        rr.extend(dest);cc.extend(x);vv.extend(v*sg)
    return sp.coo_matrix((vv,(rr,cc)),shape=(N,N)).tocsr()

def single_probe(K,ground):
    Eg,ix,v=ground
    # d is the 17th mode, bit16; coupling to atom mode 0.
    B=sp.kron(sp.eye(2,format='csr'),K/3.,format='csr')
    allstates=np.arange(2*N,dtype=np.int64)
    x=allstates[((allstates&1)==1)&((allstates&N)==0)]
    dst=x^1^N
    phase=par[x&(N-2)]  # modes 1..15 between c0 and d.
    V=sp.coo_matrix((phase,(dst,x)),shape=(2*N,2*N)).tocsr()
    V=V+V.T
    _,lab=connected_components(B+V,directed=False)
    ix0=np.flatnonzero(lab==lab[ix[0]])
    ix1=np.flatnonzero(lab==lab[N+ix[0]])
    assert np.all(np.isin(ix,ix0)) and np.all(np.isin(N+ix,ix1))
    assert len(set(i.bit_count()%4 for i in ix0))==1 and len(set(i.bit_count()%4 for i in ix1))==1
    assert ix0[0].bit_count()%4 != ix1[0].bit_count()%4
    # At t<.4 the 2-level ground doublet is isolated by Weyl and exact particle-hole pairing.
    rows=[]
    for t in (.02,.1,.2,.3):
        h=B+t*V
        vals=[];vectors=[]
        for block in (ix0,ix1):
            e,W=np.linalg.eigh(h[block][:,block].toarray())
            vals.append(e); z=np.zeros(2*N);z[block]=W[:,0];vectors.append(z)
        a,b=vectors; creation=np.zeros(2*N);creation[N:]=par*a[:N]
        pole=abs(np.vdot(b,creation))**2
        split=abs(vals[0][0]-vals[1][0])
        assert split<1e-11
        rows.append(dict(t=t,exact_ground_doublet_split_numerical=split,probe_creation_zero_pole_weight=float(pole),
             rigorous_gap_above_doublet=.8-2*t,block_sizes=[len(ix0),len(ix1)]))
    return rows

def calculate():
    T,R=quartet(); U=right_monomials(0); D=right_monomials(1)
    assert not set(U)&set(D) and R==dict(U|D) and len(R)==36
    q=np.repeat([-4,2,6,0],[6,6,2,2])
    assert all(sum(q[k] for k in w)==0 for w in R)
    A=sparseA(T); K=-(A+A.T); H=K/3.
    nb,lab=connected_components(K,directed=False);order=np.argsort(lab);cuts=np.cumsum(np.bincount(lab))[:-1]
    blocks=np.split(order,cuts)
    ground=None; spectral=[]; total=np.zeros(2,np.int64);margin=[10**100,10**100]
    for ix in blocks:
        a=K[ix][:,ix].toarray().astype(np.int64)
        e,V=np.linalg.eigh(a/3.); spectral.extend(e[:2])
        if ground is None or e[0]<ground[0]:ground=(float(e[0]),ix,V[:,0])
        Q=np.rint(2**20*V).astype(np.int64);n=len(ix);qm=int(np.max(abs(Q)))
        for j,(mul,shift) in enumerate(((1,15),(5,87))):
            b=mul*a+shift*np.eye(n,dtype=np.int64)
            assert n*qm*int(np.max(abs(b)))<2**62
            bq=b@Q;assert n*qm*int(np.max(abs(bq)))<2**62
            S=Q.T@bq; assert n*int(np.max(abs(S)))<2**62
            diag=np.diag(S); off=abs(S).sum(axis=1)-abs(diag)
            mar=int(np.min(abs(diag)-off));assert mar>0
            margin[j]=min(margin[j],mar);total[j]+=np.count_nonzero(diag<0)
    assert np.all(total==1)
    Eg,ix,v=ground;gs=np.zeros(N);gs[ix]=v
    assert all(j.bit_count()%4==0 for j in ix)
    spectra=[]
    for mode in range(16):
        for creation in (True,False):
            mask=1<<mode;x=states[(states&mask)==(0 if creation else mask)]
            dest=x^mask;y=np.zeros(N);y[dest]=par[x&(mask-1)]*gs[x]
            rows=[]
            for j in np.unique(lab[np.flatnonzero(abs(y)>1e-15)]):
                bi=blocks[int(j)]
                en,W=np.linalg.eigh(H[bi][:,bi].toarray())
                mass=abs(W.T@y[bi])**2
                for a,b in zip(en-Eg,mass):
                    if b>1e-14:rows.append((float(a),float(b)))
            # Merge nearly degenerate frequencies; exact theoretical symmetry gives identical measures.
            rows.sort(); merged=[]
            for a,b in rows:
                if merged and abs(a-merged[-1][0])<1e-9:merged[-1][1]+=b
                else: merged.append([a,b])
            assert abs(sum(b for a,b in merged)-.5)<1e-12
            spectra.append(np.array(merged))
    ref=spectra[0];res=max(float(np.max(abs(x-ref))) for x in spectra)
    assert res<1e-10
    w=ref[:,0];p=2*ref[:,1]
    response=[]
    for J in (0.,.2,.9,2.,5.):
        val=16*float(np.sum(p[:,None]*p[None,:]/(w[:,None]+w[None,:]+J)))
        lower=16/(2*float(max(w))+J);upper=16/(2*float(min(w))+J)
        assert lower-1e-12<=val<=upper+1e-12
        response.append(dict(J=J,unit_hopping_second_order_coefficient=-val,lower_abs=lower,upper_abs=upper))
    # At J=.9 nonzero vacuum residual of bare hop, exact total spectral weight 16.
    return dict(right_terms={'UUD_E':len(U),'UDD_N':len(D)},exact_monomial_matches=len(R),
        exact_inertia_counts=total.tolist(),minimum_dominance_margins=margin,
        atom_ground=Eg,atom_gap=float(sorted(spectral)[1]-Eg),
        charge_probe_measures=len(spectra),measure_comparison_residual=res,
        elementary_charge_lehmann_measure=[dict(omega=float(a),normalized_probability=float(b)) for a,b in zip(w,p)],
        vacuum_pair_excitation_norm_squared=16,second_order_response=response,added_single_probe=single_probe(K,ground))
if __name__=='__main__':
    print(json.dumps(calculate(),indent=2))

