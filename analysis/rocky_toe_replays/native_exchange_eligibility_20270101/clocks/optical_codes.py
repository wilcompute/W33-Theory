"""Native Heawood optical theta geometry classifies Cayley-cell parity codes.

Replay: python optical_codes.py > optical_codes.json
Pure Python exact binary and Gaussian-integer Clifford identities; no external data.
The prior Life 0.204 chart masks / two affine charts are retained, checked from face cycles.
"""
from itertools import combinations,permutations,product
from collections import Counter,defaultdict
import json

A=[0,1,2,4,3,5,7,6]; B=[0,1,2,4,5,7,6,3]
MASKS=[127,6714,7384,5910,3357,4563,2955,1742]
ALL14=(1<<14)-1
LINES=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
EDGES=[(p,7+l)for l,L in enumerate(LINES)for p in sorted(L)]
NBR=[sorted([v for u,v in EDGES if u==i]+[u for u,v in EDGES if v==i])for i in range(14)]

def mask(xs):return sum(1<<i for i in xs)
def supp(x):return tuple(i for i in range(x.bit_length())if x>>i&1)
def dot(a,b):return (a&b).bit_count()%2
def xor_span(vs):
    S={0}
    for x in vs:S|={y^x for y in S}
    return S
def parity(xs):return sum(xs[i]>xs[j]for i in range(len(xs))for j in range(i+1,len(xs)))%2

def action(g,m):
    t=0
    for i in range(14):
        f=parity([NBR[g[i]].index(g[j])for j in NBR[i]])
        t|=(((m>>i)&1)^f)<<g[i]
    if t not in MASKS:t^=ALL14
    assert t in MASKS
    return MASKS.index(t)

def auto():
    out=[]
    for pg in permutations(range(7)):
        ls=[{pg[x]for x in L}for L in LINES]
        if not all(L in LINES for L in ls):continue
        g=pg+tuple(7+LINES.index(L)for L in ls)
        out.append((g,tuple(action(g,m)for m in MASKS)))
    assert len(out)==168 and len({p for _,p in out})==168
    return out

def aff(perm,L):
    t=[L[perm[L.index(j)]]^L[perm[L.index(0)]]for j in range(8)]
    assert len(set(t))==8 and all(t[x^y]==t[x]^t[y]for x,y in product(range(8),repeat=2))
    return t

def faces(m):
    seen=set();out=set()
    for uv in [(u,v)for u in range(14)for v in NBR[u]]:
        if uv in seen:continue
        cur=uv;e=set()
        while cur not in seen:
            u,v=cur;seen.add(cur);e.add(tuple(sorted((u,v))))
            k=NBR[v].index(u);cur=v,NBR[v][(k+(1 if not((m>>v)&1)else -1))%3]
        assert cur==uv and len(e)==6
        out.add(frozenset(e))
    assert len(out)==7
    return out

def stabilizer_geometry():
    autos=auto()
    assert all(parity(p)==0 for g,p in autos)
    # Fix the actual signed torsion quartet orbit convention of the prior packet:
    # transport orientation from lexicographic seed using native even group.
    seed=[tuple(c)for c in combinations(range(8),4)]
    seen=set();forms=[];orbits=[]
    for S in seed:
        if S in seen:continue
        rows=defaultdict(set)
        for g,p in autos:
            r=[p[i]for i in S];rows[tuple(sorted(r))].add((-1)**parity(r))
        seen|=set(rows)
        oriented=all(len(v)==1 for v in rows.values())
        orbits.append((len(rows),oriented))
        if oriented:forms.append({k:next(iter(v))for k,v in sorted(rows.items())})
    assert orbits==[(42,False),(14,True),(14,True)]
    forms[1]={k:-v for k,v in forms[1].items()}
    def affine_code(L):
        return xor_span([255]+[mask(i for i,x in enumerate(L)if x>>j&1)for j in range(3)])
    CA,CB=map(affine_code,(A,B))
    assert CA&CB=={0,255}
    for C,F in zip((CA,CB),forms):
        assert len(C)==16 and Counter(x.bit_count()for x in C)=={0:1,4:14,8:1}
        assert all(dot(x,y)==0 for x,y in product(C,repeat=2))
        assert {supp(x)for x in C if x.bit_count()==4}==set(F)
    # Difference labeling via fixed vectors of actual point/line stabilizers.
    aa=[(g,aff(p,A),aff(p,B))for g,p in autos]
    labels=[]
    for which in (1,2):
        labels.append([[j for j in range(1,8)if all(t[which][j]==j for t in aa if t[0][i]==i)]for i in range(14)])
    assert all(not t for t in labels[0][:7]+labels[1][7:])
    assert all(len(t)==1 for t in labels[0][7:]+labels[1][:7])
    LL=[v[0]for v in labels[0][7:]];PL=[v[0]for v in labels[1][:7]]
    for g,fa,fb in aa:
        assert all(fa[LL[i]]==LL[g[i+7]-7]and fb[PL[i]]==PL[g[i]]for i in range(7))
    # Exact binary pairing, zero on incidence flags.
    missing={(LL[v-7],PL[p])for p,v in EDGES}
    ppairs={(A[i]^A[j],B[i]^B[j]):(i,j)for i,j in combinations(range(8),2)}
    assert len(ppairs)==28
    assert missing==set(product(range(1,8),repeat=2))-set(ppairs)
    bil=[]
    for m in range(512):
        def inner(a,b):
            return sum(((a>>i)&1)*((b>>j)&1)*((m>>(3*i+j))&1)for i,j in product(range(3),repeat=2))%2
        if all(inner(a,b)==int((a,b)in ppairs)for a,b in product(range(1,8),repeat=2)):bil.append(m)
    assert bil==[377]
    # Show every used pair is precisely the central pair of a native optical antiflag:
    # three length-three paths from a point to a nonincident line, their 3 hexagons
    # each appear on two disjoint charts, leaving two charts.
    ff=list(map(faces,MASKS));opt={}
    for p,l in product(range(7),repeat=2):
        if p in LINES[l]:continue
        paths=[((p,u),(u,v),(v,l+7))for u in NBR[p]for v in NBR[u]if l+7 in NBR[v]]
        assert len(paths)==3
        hexes={frozenset(tuple(sorted(e))for e in paths[i]+paths[j])for i,j in combinations(range(3),2)}
        pairs=sorted(tuple(i for i,S in enumerate(ff)if h in S)for h in hexes)
        assert len(pairs)==3 and all(len(t)==2 for t in pairs)and len(set(sum((list(t)for t in pairs),[])))==6
        central=tuple(sorted(set(range(8))-set(sum((list(t)for t in pairs),[]))))
        assert central==ppairs[LL[l],PL[p]]
        mids=sorted((v,u-7)for (_,u),(u0,v),_ in paths if u==u0)
        assert len(mids)==3 and all((x,y+7) in EDGES for x,y in mids)
        opt[p,l]=dict(point=p,line=l,central_chart_pair=central,arm_chart_pairs=pairs,middle_flags=mids,
                      middle_differences=sorted((LL[y],PL[x])for x,y in mids))
    assert len(opt)==28
    # Two disjoint affine translation matchings form one 8-cycle for every missing flag.
    triangles=Counter();cycles=[]
    for a,b in sorted(missing):
        pa=[A.index(x^a)for x in A];pb=[B.index(x^b)for x in B]
        assert all(pa[i]!=pb[i]and pa[i]!=i and pb[i]!=i for i in range(8))
        seq=[0]
        for j in range(8):
            nxt=(pa if j%2==0 else pb)[seq[-1]];seq.append(nxt)
        assert seq[-1]==seq[0] and len(set(seq[:-1]))==8
        for i in range(8):triangles[tuple(sorted((i,pa[i],pb[i])))]+=1
        cycles.append(dict(line_difference=a,point_difference=b,alternating_cycle=seq))
    assert len(triangles)==56 and set(triangles.values())=={3}
    return forms,CA,CB,LL,PL,missing,opt,dict(
        automorphisms=len(autos),affine_code_intersection=sorted(CA&CB),quartet_orbits=orbits,
        point_difference_labels=PL,line_difference_labels=LL,bilinear_matrix=[[bil[0]>>(3*i+j)&1 for j in range(3)]for i in range(3)],
        incidence_flags=sorted(missing),optical_antiflags=list(opt.values()),alternating_cycles=cycles,pointed_triples=sum(triangles.values()),different_unpointed_triples=len(triangles))

# Exact sparse Clifford algebra for local 8-mode H. Coefficients are Gaussian integers
# represented by Python complex (small integers exactly); no floating error enters products.
def cliff_sign(a,b):
    n=0
    for i in supp(a):n+=(b&((1<<i)-1)).bit_count()
    return (-1)**n
def cliff_mul(A,B):
    o=defaultdict(complex)
    for a,x in A.items():
        for b,y in B.items():o[a^b]+=x*y*cliff_sign(a,b)
    return {k:v for k,v in o.items()if v}
def cliff_add(*As):
    o=defaultdict(complex)
    for A in As:
        for k,v in A.items():o[k]+=v
    return {k:v for k,v in o.items()if v}
def scale(a,s):return {k:v*s for k,v in a.items()if v*s}
def comm(A,B):return cliff_add(cliff_mul(A,B),scale(cliff_mul(B,A),-1))
def anti(A,B):return cliff_add(cliff_mul(A,B),cliff_mul(B,A))

def cell_algebra(forms):
    I={0:1};P={255:1};HA,HB=({mask(s):v for s,v in F.items()}for F in forms)
    QA=cliff_add(I,scale(P,-1),scale(HA,-1));QB=cliff_add(I,P,scale(HB,-1))
    assert cliff_mul(QA,QA)==scale(QA,16)and cliff_mul(QB,QB)==scale(QB,16)and not cliff_mul(QA,QB)
    R=cliff_add(QA,QB) # 16 times rank-2 projector
    assert R[0]==2 and cliff_mul(R,R)==scale(R,16)
    H=cliff_add(HA,HB);assert H==cliff_add(scale(I,2),scale(R,-1))
    N={1<<i:1 for i in range(8)};M=scale(cliff_mul(N,P),1j)
    assert cliff_mul(N,N)=={0:8}and cliff_mul(M,M)=={0:8}and not anti(N,M)
    assert not comm(H,N)and not comm(H,M)and cliff_mul(P,P)==I
    assert cliff_mul(N,M)==scale(P,8j)
    # The four restricted operators I, N, M, P are independent by trace pairing;
    # each nonidentity has zero trace on R (rank 2) and norms nonzero.
    ops=[I,N,M,P]
    metric=[[cliff_mul(R,cliff_mul(x,y)).get(0,0)for y in ops]for x in ops]
    assert metric==[[2,0,0,0],[0,16,0,0],[0,0,16,0],[0,0,0,2]]
    return dict(local_H_spectrum={'-14':2,'2':14},effective_CAR_operators=['sum(gamma)/sqrt8','i sum(gamma) P /sqrt8'],rank_two_projector_trace=2,exact_local_operator_basis_trace_gram=[2,16,16,2])

# C = CA on zeta_j, CB on eta_j. 16 effective Majoranas in chart cells.
# Code C is self-dual, R=annihilator of omitted syndrome subspace W. Use coordinates
# (parity_A, A difference, parity_B, B difference) in eight-bit syndrome.
def synd(x):
    sa=sb=0
    for i in range(8):
        if x>>i&1:sa^=8|A[i]
        if x>>(i+8)&1:sb^=8|B[i]
    return sa|(sb<<4)
def cellweight(x):return ((x&255)|(x>>8)).bit_count()
def effweight(x):return x.bit_count()
def syn_pair(a,b):return a|(b<<4)
def desyn(s):return s&15,s>>4

def qec_geometry(CA,CB,LL,PL,missing,opt,forms):
    C={x|(y<<8)for x,y in product(CA,CB)}
    assert len(C)==256 and all(dot(x,y)==0 for x,y in product(C,repeat=2))
    # Parent sign convention is the product of the *actual* two opposite
    # Cayley spinor projectors in the effective zeta/eta groups.
    signsA={0:1,255:-1,**{mask(S):-v for S,v in forms[0].items()}}
    signsB={0:1,255:1,**{mask(S):-v for S,v in forms[1].items()}}
    assert set(signsA)==CA and set(signsB)==CB
    signs={a|(b<<8):sa*sb for (a,sa),(b,sb) in product(signsA.items(),signsB.items())}
    assert signs[65535]==-1
    assert all(signs[a]*signs[b]*cliff_sign(a,b)==signs[a^b]for a,b in product(C,repeat=2))
    assert cliff_mul(signs,signs)==scale(signs,len(signs))
    assert {x for x in range(1<<16)if synd(x)==0}==C
    assert min(cellweight(c)for c in C if c)==4
    assert synd(65535)==0
    parity_compatible=[s for s in range(1,256)if ((s>>3)^(s>>7))&1==0]
    assert len(parity_compatible)==127
    E=[0]+[x for i in range(8)for x in (1<<i,1<<(i+8),(1<<i)|(1<<(i+8)))]
    assert len(E)==25 and len({synd(e)for e in E})==25
    # All distinct one-cell monomial pairs have nonzero syndrome in the parent C.
    # Pairwise products up to their irrelevant scalar phase are xor.
    products2={e^f for e,f in product(E,repeat=2)}
    assert products2=={x for x in range(1<<16)if cellweight(x)<=2}
    bad={synd(x)for x in products2 if x}
    assert 0 not in bad
    GOOD=set(parity_compatible)-bad
    assert GOOD=={syn_pair(a,b)for a,b in missing}and len(GOOD)==21
    # Every one-dimensional parity-compatible omitted code tested for arbitrary
    # one-cell errors using all 25 basis errors, not just even parity errors.
    controls=[]
    for s in parity_compatible:
        R={c for c in C if dot(s, # evaluate character on affine code coefficient vector; below
             coeff_vector(c))==0}
        assert len(R)==128 and 65535 in R
        ws=[x for x in products2 if x and synd(x)==s]
        assert bool(ws)==(s not in GOOD)
        controls.append(dict(omitted_syndrome=desyn(s),corrects_unknown_cell=s in GOOD,
                            nontrivial_two_cell_witness_count=len(ws),first_witness=min(ws)if ws else None))
    # All two-dimensional subspaces in GOOD.
    sub2={tuple(sorted((x,y,x^y)))for x,y in combinations(GOOD,2)if x^y in GOOD}
    assert len(sub2)==28
    assert Counter(t for U in sub2 for t in U)==Counter({t:4 for t in GOOD})
    from_opt={tuple(sorted(syn_pair(a,b)for a,b in v['middle_differences']))for v in opt.values()}
    assert from_opt==sub2
    # All possible 3-D subspaces would have injective projections into two F2^3's;
    # explicitly test every extension of a good 2-space, and recover no good one.
    ext=0
    for U in sub2:
        for s in GOOD-set(U):
            ext+=1;assert not all(s^u in GOOD for u in U)
    # All 21 good r=1 and 28 good r=2 codes: exact upper/lower distance and
    # normalizer support enumerator with one-/two-cell correction.
    masks_by_synd=defaultdict(list)
    for x in range(1<<16):masks_by_synd[synd(x)].append(x)
    ca_rows=coeff_table(CA,A);cb_rows=coeff_table(CB,B)
    allcodes=[]
    for U in [(x,)for x in sorted(GOOD)]+sorted(sub2):
        W={0,*U};r=1 if len(U)==1 else 2
        R={c for c in C if all(dot(s,coeff_vector(c))==0 for s in U)}
        assert len(R)==1<<(8-r) and 65535 in R
        Q={c:signs[c]for c in R}
        assert cliff_mul(Q,Q)==scale(Q,len(R))
        assert cliff_mul({65535:1},Q)==scale(Q,-1)
        assert Q[0]==1 and 256//len(Q)==1<<r
        norm={x for s in W for x in masks_by_synd[s]}
        # Check equivalence with binary orthogonal normalizer via dimension
        # and independent stabilizer basis.
        basis,_=light_basis(R)
        assert len(basis)==8-r
        assert len(norm)==1<<(8+r)
        assert all(all(dot(x,c)==0 for c in basis)for x in norm)
        logical=norm-R
        assert min(cellweight(x)for x in logical)==3
        assert min(effweight(x)for x in logical)==4
        assert not (logical&products2)
        triples={((x&255)|(x>>8))for x in logical if cellweight(x)==3}
        counts=Counter((cellweight(x),effweight(x))for x in logical)
        allcodes.append(dict(syndrome_space=[desyn(s)for s in U],encoded_qubits=r,
              stabilizer_rank=len(basis),logical_monomials=len(logical),minimum_cell_distance=3,
              minimum_effective_majorana_distance=4,malignant_three_cell_sets=len(triples),
              min_cell_weight_check_basis=basis,min_cell_weight_check_sizes=list(map(cellweight,basis)),
              logical_weight_enumerator={str(k):v for k,v in sorted(counts.items())}))
    assert len(allcodes)==49
    summary={}
    for r in (1,2):
        rows=[d for d in allcodes if d['encoded_qubits']==r]
        assert len({tuple(d['logical_weight_enumerator'].items())for d in rows})==1
        summary[str(r)]=dict(codes=len(rows),logical_weight_enumerator=rows[0]['logical_weight_enumerator'],
             malignant_three_cell_sets=sorted(set(d['malignant_three_cell_sets']for d in rows)),
             minimum_check_weight_patterns=sorted(set(tuple(d['min_cell_weight_check_sizes'])for d in rows)))
    return dict(parent_code_dimension=8,parity_compatible_omissions=len(parity_compatible),all_single_cell_basis_errors=len(E),
        exact_error_pair_checks=len(E)**2,nontrivial_product_masks=len(products2)-1,good_one_dimensional_omissions=len(GOOD),
        good_two_dimensional_omissions=len(sub2),three_dimensional_extension_attempts=ext,
        max_protected_logical_qubits=2,exact_signed_projector_checks=len(allcodes)+1,
        signed_parent_product_checks=len(C)**2,natural_total_parity=-1,
        one_dimensional_controls=controls,all_protected_codes=allcodes,summary=summary)

def coeff_table(C,L):
    # first component = affine constant, next bits linear coordinates.
    # Encode c(v)=k+v·u; syndrome s=parity*8+sum addresses.
    T={mask(i for i,v in enumerate(L)if ((k>>3)&1)^dot(k&7,v)):k for k in range(16)}
    assert set(T)==C
    return T
CAT={mask(i for i,v in enumerate(A)if ((k>>3)&1)^dot(k&7,v)):k for k in range(16)}
CBT={mask(i for i,v in enumerate(B)if ((k>>3)&1)^dot(k&7,v)):k for k in range(16)}
def coeff_vector(c):return CAT[c&255]|(CBT[c>>8]<<4)
def light_basis(R):
    S={0};b=[]
    for x in sorted(R,key=lambda x:(cellweight(x),effweight(x),x)):
        if x not in S:b.append(x);S|={y^x for y in S}
    assert S==R
    return b,S

if __name__=='__main__':
    forms,CA,CB,LL,PL,missing,opt,g=stabilizer_geometry()
    out=dict(geometry=g,physical_cell=cell_algebra(forms),codes=qec_geometry(CA,CB,LL,PL,missing,opt,forms))
    print(json.dumps(out,indent=2))
