"""Bare uniform parity field, exact local loop mediator, symmetry and errors."""
from clock_mediator import *

def clean_options(c,pattern=None):
    f=flip(c);single=q.supp(f);overlap=q.supp((c&255)&(c>>8))
    single_mon={i:(1<<i)if c>>i&1 else (1<<(i+8))for i in single}
    # Choose ordered pairs of the singly occupied cells. Doubly occupied cells
    # contribute onsite parity gates; their ordering is free.
    for gates,pr in pair_orders(c):
        if any(g and (flip(g).bit_count() not in (0,2))for g in gates):continue
        if any(g and flip(g) and any(i not in single for i in q.supp(flip(g)))for g in gates):continue
        # Enforce no pair acting on a doubly occupied cell except onsite.
        if any(g and flip(g) and any(z%8 not in single for z in q.supp(g))for g in gates):continue
        seq=tuple(flip(x)for x in pr)
        if pattern is None or seq==pattern:yield gates,pr,seq

def all_clean(c):
    out=defaultdict(list)
    for g,pr,seq in clean_options(c):out[seq].append((g,pr))
    assert out
    return out

def choose(C,signs,U,seed):
    R,G,checks,M,L,row=optimize(C,U)
    good={0,*U};bad={x for x in range(65536)if q.synd(x)in good and x not in R}
    local=[0]+[(1<<i)|(1<<(8+i))for i in range(8)]
    mixed={x^e for x,e in it.product(bad,local)}
    by={flip(c):c for c in checks}
    options={f:all_clean(c)for f,c in by.items()}
    seen=set();orbits=[]
    for f in sorted(by):
        if f in seen:continue
        orb={pm(f,p)for p in G};seen|=orb
        # Build each complete orbit of prefix parity masks (loop copies if
        # a stabilizer of f moves the chosen pair split).
        families=[]
        for seq in options[f]:
            keys=sorted({(pm(f,p),tuple(pm(x,p)for x in seq))for p in G})
            assert all(seq2 in options[f2]for f2,seq2 in keys)
            families.append(keys)
        orbits.append(sorted({tuple(k)for k in families},key=lambda x:(len(x),x)))
    rng=random.Random(seed)
    # Search all orbit structures until KL passes or cap, keeping best
    # minimum-loop structure and at least a clock-only pass if possible.
    fallback=None
    for name,forbidden in [('clock_plus_one_cell',mixed),('clock_only',bad),('data_only',set())]:
        trial=0
        for families in it.product(*orbits):
            keys=sorted(set(it.chain.from_iterable(families)))
            if len(keys)!=6:continue
            opts=[]
            for f,seq in keys:
                raw=options[f][seq]
                filtered=[(g,pr)for g,pr in raw if not any(x^y in forbidden for x,y in it.product((0,*pr),repeat=2))]
                rng.shuffle(filtered);opts.append(filtered)
            if not all(opts):continue
            ids=sorted(range(len(opts)),key=lambda i:len(opts[i]))
            def dfs(k,found,prefix):
                nonlocal trial
                if k==len(ids):return found
                i=ids[k]
                for g,pr in opts[i]:
                    trial+=1
                    if any(x^y in forbidden for x,y in it.product(pr,prefix)):continue
                    rr=dfs(k+1,{**found,i:(g,pr)},tuple(set(prefix)|set(pr)))
                    if rr is not None:return rr
                    if trial>100000:return None
                return None
            result=dfs(0,{},(0,))
            if result is not None:
                return R,G,by,keys,[result[i]for i in range(len(keys))],M,name,trial
        # No claim of an exhaustive impossibility if cap reached.
    raise AssertionError('No valid parity-covariant orbit compilation')

def check_case(C,signs,U,seed):
    R,G,by,keys,choices,M,result,trials=choose(C,signs,U,seed)
    checks=[by[f]for f,seq in keys];prefixes=[0];path=[]
    for c,(gg,pr)in zip(checks,choices):
        x={0:1}
        for g in gg:x=q.cliff_mul({g:1j if g else 1},x)
        assert set(x)=={c}
        final=signs[c]/x[c];assert final in (1,-1)
        prefixes.extend(pr)
        path.append(dict(stabilizer=c,gates=gg,final_sign=int(final.real)))
    assert len(prefixes)==19
    # Clock graph prefix parity-mask pattern is covariant under chart and
    # loop permutation; therefore bare parity field intertwines, not just
    # a specially clock-conditioned field.
    pmasks=list(map(flip,prefixes))
    label=lambda z:sum(q.dot(z,m)<<j for j,m in enumerate(M))
    S0=[z for z in range(256)if z.bit_count()%2 and label(z)==0]
    H,_=matrix_graph(checks,signs,S0)
    v=lambda zz:[2*(z^f).bit_count()-8 for f in pmasks for z in zz]
    V=np.array(v(S0));m=len(S0);n=len(G);K=len(prefixes)
    for d,p in enumerate(G):
        S=[z for z in range(256)if z.bit_count()%2 and label(z)==d]
        H2,_=matrix_graph(checks,signs,S);V2=np.array(v(S))
        pos={z:i for i,z in enumerate(S)}
        fp=[keys.index((pm(f,p),tuple(pm(x,p)for x in seq)))for f,seq in keys]
        cp=[0]+[1+3*fp[k]+s for k in range(len(keys))for s in range(3)]
        assert all(pm(pmasks[a],p)==pmasks[cp[a]]for a in range(K))
        ii=[cp[a]*m+pos[pm(z,p)]for a in range(K)for z in S0]
        assert (H2[ii,:][:,ii]-H).nnz==0 and np.array_equal(V2[ii],V)
    # Same error-correction test as the conditioned mediator.
    W={0,*U};bad=lambda x:q.synd(x)in W and x not in R
    ev=[0]+[(1<<i)|(1<<(i+8))for i in range(8)]
    mc=[(i,j)for i,j in it.product(range(K),repeat=2)if bad(prefixes[i]^prefixes[j])]
    mm=[(i,j,e)for i,j,e in it.product(range(K),range(K),ev)if bad(prefixes[i]^prefixes[j]^e)]
    if result=='clock_plus_one_cell':assert not mm
    if result=='clock_only':assert not mc
    data=[]
    if seed in (0,1,2,21,22,23):
        for h in (0.,.02,.1,.5,2.):
            eig=eigh((H-sparse.diags(h*V)).toarray().astype(float),subset_by_index=(0,2),eigvals_only=True)
            assert eig[1]>eig[0]+1e-9
            if h==0:assert abs(eig[0])<1e-10
            data.append(dict(h=h,energy=float(eig[0]),gap=float(eig[1]-eig[0])))
    return dict(omission=U,encoded=len(M),clock_vertices=K,clock_edges=4*len(checks),
                full_odd_dimension=H.shape[0]*n,compilation_class=result,search_trials=trials,
                gates=path,parity_prefixes=pmasks,exact_symmetry_checks=n,
                clock_malignant_pair_count=len(mc),mixed_malignant_pair_count=len(mm),
                first_clock_witness=mc[:1],first_mixed_witness=mm[:1],spectra=data)

if __name__=='__main__':
    C,signs,codes=construct()
    rows=[check_case(C,signs,U,i)for i,U in enumerate(codes)]
    out=dict(codes=len(rows),compilation_counts=Counter(x['compilation_class']for x in rows),
             total_exact_symmetry_checks=sum(x['exact_symmetry_checks']for x in rows),
             total_clock_error_pairs=sum(x['clock_vertices']**2 for x in rows),
             total_mixed_pairs=sum(9*x['clock_vertices']**2 for x in rows),cases=rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
