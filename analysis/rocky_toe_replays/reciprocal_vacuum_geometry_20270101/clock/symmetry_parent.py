"""Exact nonflat optical-code parents with affine flip-translation symmetry.
Run python symmetry_parent.py; writes symmetry_parent.json.
"""
import itertools as it
from collections import defaultdict,Counter
from pathlib import Path
import json
import numpy as np
import optical_codes as q

def construct():
    forms,CA,CB,LL,PL,missing,opt,g=q.stabilizer_geometry()
    C={x|(y<<8)for x,y in it.product(CA,CB)}
    sa={0:1,255:-1,**{q.mask(S):-v for S,v in forms[0].items()}}
    sb={0:1,255:1,**{q.mask(S):-v for S,v in forms[1].items()}}
    signs={a|(b<<8):u*v for (a,u),(b,v)in it.product(sa.items(),sb.items())}
    GOOD={q.syn_pair(a,b)for a,b in missing}
    codes=[(x,)for x in sorted(GOOD)]+sorted({tuple(sorted((x,y,x^y)))for x,y in it.combinations(GOOD,2)if x^y in GOOD})
    return C,signs,codes

def flip(c):return (c&255)^(c>>8)
def pm(m,p):return q.mask(p[i]for i in q.supp(m))
def optimize(C,U):
    r=1 if len(U)==1 else 2; n=1<<r;s=8//n
    R={c for c in C if all(q.dot(a,q.coeff_vector(c))==0 for a in U)}
    by=defaultdict(list)
    for c in sorted(R):by[flip(c)].append(c)
    assert set(map(len,by.values()))=={2}
    assert all(x[0]^x[1]==65535 for x in by.values())
    # Min support signed representative in each total-parity coset.
    representatives={f:min(v,key=lambda x:(q.cellweight(x),q.effweight(x),x))for f,v in by.items()}
    weights={f:q.cellweight(c)for f,c in representatives.items()}
    M=[min(m for m in range(256)if q.synd(m|(m<<8))==a)for a in U[:r]]
    labels=[sum(((m>>i)&1)<<j for j,m in enumerate(M))for i in range(8)]
    groups=[[i for i in range(8)if labels[i]==a]for a in range(n)]
    assert set(map(len,groups))=={s}
    def label(z):return sum(q.dot(z,m)<<j for j,m in enumerate(M))
    assert set(by)=={z for z in range(256)if not(z.bit_count()%2)and label(z)==0}
    best=None
    for pp in it.product(*[list(it.permutations(g))for g in groups]):
        if pp[0]!=tuple(groups[0]):continue
        G=[]
        for d in range(n):
            p=[None]*8
            for i,j in it.product(range(n),range(s)):p[pp[i][j]]=pp[i^d][j]
            G.append(p)
        assert all(pm(pm(x,G[a]),G[b])==pm(x,G[a^b])for x,a,b in it.product(range(256),range(n),range(n)))
        seen={0};Os=[]
        for f in sorted(by):
            if f in seen:continue
            O={pm(f,p)for p in G};assert O<=set(by);seen|=O
            if max(weights[x]for x in O)<=5:Os.append(O)
        if len(q.xor_span([x for o in Os for x in o]))!=len(by):continue
        # Dynamic programming over spanned subspaces, minimizing sum of cell supports.
        D={frozenset({0}):(0,[])}
        for oi,O in enumerate(Os):
            span=q.xor_span(O)
            for S,(cost,inds)in list(D.items()):
                T=frozenset(x^y for x,y in it.product(S,span));val=cost+sum(weights[x]for x in O)
                if T not in D or D[T][0]>val:D[T]=(val,inds+[oi])
        val,inds=D[frozenset(by)];gens=sorted(x for i in inds for x in Os[i])
        # Deterministic tie-break: term count then supports then translation permutations.
        key=(val,len(gens),tuple(gens),tuple(tuple(p)for p in G))
        if best is None or key<best[0]:best=(key,G,gens)
    assert best is not None
    (cost,_,_,_),G,gens=best
    checks=[representatives[f]for f in gens]
    assert q.xor_span(checks+[65535])==R and len(gens)==7-r
    assert all({pm(f,p)for f in gens}==set(gens)for p in G)
    assert all(label(pm(x,G[d]))==label(x)^d for x in range(256)if x.bit_count()%2 for d in range(n))
    local_ranks={k:len(q.xor_span({65535}|{c for c in R if q.cellweight(c)<=k})).bit_length()-1 for k in range(5+1)}
    assert local_ranks[3]==1 and local_ranks[4]==(6 if r==1 else 4)and local_ranks[5]==8-r
    return R,G,checks,M,labels,dict(omission=U,encoded=r,site_labels=labels,translations=G,check_masks=checks,flip_supports=gens,
                  check_cell_weights=list(map(q.cellweight,checks)),check_majorana_weights=list(map(q.effweight,checks)),
                  check_support_cost=cost,local_stabilizer_ranks=local_ranks,
                  enlarged_4cell_code_dimension=2**(8-local_ranks[4]))

def mon_action(x,state):
    phase=1+0j
    for j in reversed(q.supp(x)):
        i=j%8
        phase*=(-1)**((state&((1<<i)-1)).bit_count())
        if j>=8:phase*=1j*(-1)**((state>>i)&1)
        state^=1<<i
    return state,phase

def test(C,signs,U):
    R,G,checks,M,L,row=optimize(C,U)
    dim=1 if len(U)==1 else 2
    n=2**dim
    label=lambda z:sum(q.dot(z,m)<<j for j,m in enumerate(M))
    states=[i for i in range(256)if i.bit_count()%2];idx={s:i for i,s in enumerate(states)}
    def mat(c,hermitian=False):
        A=np.zeros((128,128),complex)
        phase=(1j**(q.effweight(c)*(q.effweight(c)-1)//2))if hermitian else 1
        for j,z in enumerate(states):
            z2,p=mon_action(c,z)
            if z2 in idx:A[idx[z2],j]=phase*p
        return A
    H=sum((np.eye(128)-signs[c]*mat(c))/2 for c in checks)
    F=[flip(c)for c in checks]
    V=np.array([2*s.bit_count()-8 for s in states])
    # Exact signed sector gauge: initialize one root, then use stabilizer translations.
    phases=np.zeros(128,complex)
    sectors=[]
    for d in range(n):
        S=[i for i,z in enumerate(states)if label(z)==d];sectors.append(S)
        phases[S[0]]=1;todo=[S[0]]
        while todo:
            j=todo.pop()
            for c in checks:
                z2,p=mon_action(c,states[j]);k=idx[z2];phase=phases[j]*signs[c]*p
                if phases[k]:assert phases[k]==phase
                else:phases[k]=phase;todo.append(k)
        assert all(phases[i]!=0 for i in S)
    Hg=np.diag(phases.conj())@H@np.diag(phases)
    want=np.eye(128)*len(checks)/2
    for j,z in enumerate(states):
        for f in F:want[idx[z^f],j]-=.5
    assert np.array_equal(Hg,want)
    # Every affine label permutation intertwines the complete signed-gauged
    # nonflat parent and diagonal V, at every field.
    for d,p in enumerate(G):
        ii=[idx[pm(z,p)]for z in states]
        assert np.array_equal(Hg[np.ix_(ii,ii)],Hg)and np.array_equal(V[ii],V)
    data=[];error_masks=[x for x in range(65536)if q.cellweight(x)<=2 and q.effweight(x)%2==0]
    keepmask=(1<<16)-1
    # Test dressed Knill-Laflamme by monomial operator products: even products
    # on up to 2 cells. Odd products have zero fixed-parity compression.
    err=[(c,mat(c,True))for c in error_masks]
    for h in (0.,.01,.05,.1,.5,1.,4.,-4.):
        Hh=Hg-h*np.diag(V);evec=[];all_e=[]
        for S in sectors:
            vals,vec=np.linalg.eigh(Hh[np.ix_(S,S)])
            psi=np.zeros(128,complex);psi[S]=vec[:,0];evec.append(phases*psi);all_e.append(vals)
        res=max(float(np.max(abs(x-all_e[0])))for x in all_e)
        assert res<5e-12
        eig=all_e[0]
        Q=np.stack(evec,axis=1)
        # P E P - trace(P E P)/d I, exact KL scalar compression only at h=0.
        # Compute max operator norm over all physical effective even errors.
        worst=0.;worst_c=0;one=0.;best_round=-1.
        for c,npE in err:
            m=Q.conj().T@npE@Q;m=m-np.trace(m)*np.eye(n)/n
            val=float(np.linalg.norm(m,2))
            worst=max(worst,val)
            rv=round(val,10)
            if rv>best_round:best_round,worst_c=rv,c
            if q.cellweight(c)==1:one=max(one,val)
        if h==0:assert worst<1e-12
        data.append(dict(h=h,sector_eigen_residual=res,energy=float(eig[0]),gap=float(eig[1]-eig[0]),
                         worst_KL_compression=worst,worst_error_mask=worst_c,single_cell_operator_residual=one))
    row['spectra_and_KL']=data
    return row

def main():
    C,signs,codes=construct()
    rows=[test(C,signs,U)for U in codes]
    for r in (1,2):
        ss=[x for x in rows if x['encoded']==r]
        assert set(x['check_support_cost']for x in ss)==({26}if r==1 else {24})
        assert set(x['enlarged_4cell_code_dimension']for x in ss)==({4}if r==1 else {16})
    out=dict(codes=len(rows),exact_parent_count=len(rows),sector_symmetry_checks=sum(2**x['encoded']for x in rows),
             all_h_spectral_equivalences=sum((2**x['encoded']-1)*len(x['spectra_and_KL'])for x in rows),
             summary={r:dict(check_support_cost=sorted(set(x['check_support_cost']for x in rows if x['encoded']==r)),
                gaps_by_field={str(h):[min(x['spectra_and_KL'][j]['gap']for x in rows if x['encoded']==r),max(x['spectra_and_KL'][j]['gap']for x in rows if x['encoded']==r)]for j,h in enumerate((0.,.01,.05,.1,.5,1.,4.,-4.))},
                KL_by_field={str(h):[min(x['spectra_and_KL'][j]['worst_KL_compression']for x in rows if x['encoded']==r),max(x['spectra_and_KL'][j]['worst_KL_compression']for x in rows if x['encoded']==r)]for j,h in enumerate((0.,.01,.05,.1,.5,1.,4.,-4.))})for r in (1,2)},
             cases=rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
