"""Pair-bilinear propagation-graph realization of symmetric nonflat parents."""
from symmetry_parent import *
from scipy import sparse
from scipy.linalg import eigh
from scipy.sparse.linalg import eigsh
import random

def pair_orders(c):
    def rec(S):
        if not S:
            yield []
        else:
            for a,b in it.combinations(S,2):
                rest=tuple(x for x in S if x not in (a,b))
                for rr in rec(rest):yield [(1<<a)|(1<<b)]+rr
    for pairs in rec(q.supp(c)):
        # Pad short holonomy to the common four-edge circumference.
        pairs=pairs+[0]*(4-len(pairs))
        pr=[0]
        for p in pairs[:-1]:pr.append(pr[-1]^p)
        yield pairs,tuple(pr[1:])

def search_pair_compilation(R,U,checks,seed):
    W={0,*U};bad={x for x in range(65536)if q.synd(x)in W and x not in R}
    # Error pair from clock-only E and one-cell data F is an arbitrary
    # clock matrix unit times an even one-cell Majorana product Z_i.
    even_local=[0]+[(1<<i)|(1<<(8+i))for i in range(8)]
    bad_mixed={x^e for x,e in it.product(bad,even_local)}
    def candidates(c,forbidden):
        out=[]
        seen=set()
        for p,pr in pair_orders(c):
            # Equivalent masks mod retained stabilizers may be merged.
            ps=tuple(sorted({min(x^s for s in R)for x in pr}))
            if ps in seen:continue
            seen.add(ps)
            if any((x^y)in forbidden for x,y in it.product((0,*pr),repeat=2)):continue
            out.append((p,pr))
        return out
    rng=random.Random(seed)
    counts={}
    for name,forbid in [('clock_plus_one_cell',bad_mixed),('clock_only',bad)]:
        C=[candidates(c,forbid)for c in checks]
        counts[name]=list(map(len,C))
        if not all(C):continue
        ids=sorted(range(len(C)),key=lambda i:len(C[i]))
        for cc in C:rng.shuffle(cc)
        trial=0
        def dfs(z,found,seen):
            nonlocal trial
            if z==len(ids):return found
            i=ids[z]
            for pairs,pr in C[i]:
                trial+=1
                if all((x^y)not in forbid for x,y in it.product(pr,seen)):
                    rr=dfs(z+1,{**found,i:(pairs,pr)},tuple(set(pr)|set(seen)))
                    if rr is not None:return rr
                if trial>200000:return None
            return None
        result=dfs(0,{},(0,))
        if result is not None:
            return name,[result[i]for i in range(len(checks))],counts,trial
    # No claim of exhaustive failure if search capped.
    return 'data_only',[next(pair_orders(c))for c in checks],counts,trial

def matrix_graph(checks,signs,states):
    # Gauge frame removes edge gates except closing edges S_j; independent
    # code-sector phases remove stabilizer signs. Label clock vertices 0 plus
    # three per loop. Under this exact isometry, the graph Laplacian is scalar
    # on clock hops except closing edges which translate parity configurations.
    idx={z:j for j,z in enumerate(states)};m=len(states);K=1+3*len(checks)
    rr=[];cc=[];xx=[]
    def add(a,b,f):
        for i,z in enumerate(states):
            j=idx[z^f];r=a*m+i;c=b*m+j
            rr.extend([r,c,r,c]);cc.extend([c,r,r,c]);xx.extend([-1,-1,1,1])
    for k,c in enumerate(checks):
        a=1+3*k;add(0,a,0);add(a,a+1,0);add(a+1,a+2,0);add(a+2,0,flip(c))
    H=sparse.csr_matrix((xx,(rr,cc)),shape=(K*m,K*m))
    V=np.tile(np.array([2*z.bit_count()-8 for z in states]),K)
    return H,V

def run_one(C,signs,U,seed):
    R,G,checks,M,L,row=optimize(C,U)
    name,choices,counts,trials=search_pair_compilation(R,U,checks,seed)
    prefixes=[0];path=[]
    # Each gate is +iγ_aγ_b (or identity). Final common scalar normalizes
    # product to signed stabilizer S_j (unit modulus ±1 because monomials commute).
    for c,(gates,pr)in zip(checks,choices):
        x={0:1}
        for t in gates:x=q.cliff_mul({t:1j if t else 1},x)
        assert set(x)=={c}
        final=signs[c]/x[c];assert final in [1,-1]
        prefixes.extend(pr);path.append(dict(stabilizer=c,gates=gates,final_sign=int(final.real)))
    assert len(prefixes)==1+3*len(checks)
    W={0,*U};bad=lambda x:q.synd(x)in W and x not in R
    ev=[0]+[(1<<i)|(1<<(i+8))for i in range(8)]
    # Clock error witness, mixed data/clock. The phases of the gates are
    # irrelevant to whether a monomial compresses to scalar.
    malclock=[(i,j)for i,j in it.product(range(len(prefixes)),repeat=2)if bad(prefixes[i]^prefixes[j])]
    malmixed=[(i,j,e)for i,j,e in it.product(range(len(prefixes)),range(len(prefixes)),ev)if bad(prefixes[i]^prefixes[j]^e)]
    assert bool(malclock)==(name=='data_only') or name=='data_only'
    if name=='clock_plus_one_cell':assert not malmixed
    # All pure data errors are conjugated at each prefix into their signed
    # selves, so original KL holds, including arbitrary physical parity.
    label=lambda z:sum(q.dot(z,m)<<j for j,m in enumerate(M))
    states=[z for z in range(256)if z.bit_count()%2 and label(z)==0]
    H,V=matrix_graph(checks,signs,states)
    # Exact symmetry is witnessed by parity-label translations and loop
    # permutations. No target eigenstate supplied to solver (deterministic
    # vector with all entries distinct).
    allsym=0
    m=len(states);K=1+3*len(checks)
    for d,p in enumerate(G):
        S=[z for z in range(256)if z.bit_count()%2 and label(z)==d]
        H2,V2=matrix_graph(checks,signs,S)
        pos={z:i for i,z in enumerate(S)}
        fp=[next(j for j,c2 in enumerate(checks)if flip(c2)==pm(flip(c),p))for c in checks]
        cp=[0]+[1+3*fp[k]+s for k in range(len(checks))for s in range(3)]
        ii=[cp[a]*m+pos[pm(z,p)]for a in range(K)for z in states]
        H3=H2[ii,:][:,ii]
        assert (H3-H).nnz==0 and np.array_equal(V2[ii],V)
        allsym+=1
    data=[]
    for h in [0.,.02,.1,.5,2.]:
        eig=eigh((H-sparse.diags(h*V)).toarray().astype(float),subset_by_index=(0,2),eigvals_only=True)
        eig=np.sort(eig)
        if h==0:assert abs(eig[0])<1e-10
        data.append(dict(h=h,energy=float(eig[0]),gap=float(eig[1]-eig[0])))
    return dict(omission=U,encoded=len(M),clock_vertices=K,clock_edges=4*len(checks),
                representative_sector_dimension=H.shape[0],full_odd_dimension=H.shape[0]*len(G),
                exact_permutation_checks=allsym,compilation_class=name,candidate_counts=counts,search_trials=trials,
                prefix_masks=prefixes,gates=path,clock_malignant_pair_count=len(malclock),
                mixed_malignant_pair_count=len(malmixed),first_clock_witness=malclock[:1],first_mixed_witness=malmixed[:1],spectra=data)

if __name__=='__main__':
    C,signs,codes=construct()
    # All 49 for exact fault census. Spectra calculated in one sector,
    # remaining ones exactly identified by intertwiner matrices.
    rows=[run_one(C,signs,U,i)for i,U in enumerate(codes)]
    out=dict(codes=len(rows),compilation_counts=Counter(x['compilation_class']for x in rows),
             total_exact_symmetry_checks=sum(x['exact_permutation_checks']for x in rows),
             total_clock_pair_checks=sum(x['clock_vertices']**2 for x in rows),
             total_mixed_clock_cell_checks=sum(9*x['clock_vertices']**2 for x in rows),cases=rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
