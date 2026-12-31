"""Heawood optical matching contexts, parity contextuality, coherent Majorana readout and triality transfer.
Standalone: reconstructs toroidal face systems and maps, reads no previous result.
"""
from itertools import combinations, permutations, product
from collections import Counter
import json
import numpy as np
from scipy.linalg import expm

A=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
edges=[(p,7+a) for a,s in enumerate(A) for p in sorted(s)]
adj=[[v for v in range(14) if tuple(sorted((u,v))) in edges] for u in range(14)]
def canon(v):
    v=tuple(v);w=v[::-1]
    return min([v[i:]+v[:i] for i in range(len(v))]+[w[i:]+w[:i] for i in range(len(v))])
darts=[(u,v) for u in range(14) for v in adj[u]]
didx={e:i for i,e in enumerate(darts)}
nxt=[[didx[(v,adj[v][(adj[v].index(u)+s)%3])] for s in (1,-1)] for u,v in darts]
tori={}
for bits in range(1<<14):
    visited=set();cycles=[]
    for i in range(42):
        if i in visited:continue
        j=i;cyc=[]
        while j not in visited:
            visited.add(j);u,v=darts[j];cyc.append(u);j=nxt[j][(bits>>v)&1]
        if len(cyc)!=6:break
        cycles.append(canon(cyc))
    if len(cycles)==7:tori.setdefault(tuple(sorted(cycles)),[]).append(bits)
assert len(tori)==8 and all(len(x)==2 for x in tori.values())
tori=sorted(tori)
pairs=list(combinations(range(8),2))
noninc=[(p,7+a) for p in range(7) for a,s in enumerate(A) if p not in s]
# Graph automorphism group, including duality.
coll=[]
for p in permutations(range(7)):
    ss=[{p[x] for x in a} for a in A]
    if all(a in A for a in ss):coll.append(p+tuple(7+A.index(a) for a in ss))
assert len(coll)==168
bsets=[{j for j,s in enumerate(A) if u in s} for u in range(7)]
for p in permutations(range(7)):
    ss=[{p[x] for x in a} for a in A]
    if all(s in bsets for s in ss):
        pol=tuple(7+j for j in p)+tuple(bsets.index(s) for s in ss);break
full=coll+[tuple(pol[x] for x in p) for p in coll]
gt=[tuple(tori.index(tuple(sorted(canon([g[v] for v in c]) for c in t))) for t in tori) for g in full]
assert len(set(gt))==336
# Equivariant dictionary by stabilizers, independently reconstructed.
s0={i for i,g in enumerate(gt) if {g[0],g[1]}=={0,1}}
candidates=[p for p in noninc if {i for i,g in enumerate(full) if set(g[v] for v in p)==set(p)}==s0]
assert len(candidates)==1
Nmap={tuple(sorted((h[v] for v in candidates[0]))):tuple(sorted((g[0],g[1]))) for g,h in zip(gt,full)}
assert len(Nmap)==28 and len(set(Nmap.values()))==28
assert all(Nmap[tuple(sorted(g[v] for v in n))]==tuple(sorted(t[v] for v in m)) for t,g in zip(gt,full) for n,m in Nmap.items())
hexmap={c:tuple(i for i,t in enumerate(tori) if c in t) for t in tori for c in t}
assert len(hexmap)==28 and set(hexmap.values())==set(pairs)
def paths(a,b):
    return [(a,7+next(j for j,T in enumerate(A) if a in T and q in T),q,b) for q in sorted(A[b-7])]
contexts=[]
for n in sorted(Nmap):
    p=paths(*n);c=[canon(x+y[2:0:-1]) for x,y in combinations(p,2)]
    ext=[hexmap[x] for x in c];central=Nmap[n]
    m=tuple(sorted([central]+ext))
    assert len({v for e in m for v in e})==8
    contexts.append(dict(endpoints=n,central=central,paths=p,cycles=c,relative_pairs=ext,matching=m))
native=[x['matching'] for x in contexts]
assert len(set(native))==28
assert Counter(e for m in native for e in m)=={e:4 for e in pairs}
# Context signs determined by crossing sign of ordered Majoranas.
def signbit(m):
    f=sum(m,())
    return sum(a>b for i,a in enumerate(f) for b in f[i+1:])%2
def row(m):return np.array([int(e in m) for e in pairs],dtype=np.uint8)
M=np.stack([row(m) for m in native]);s=np.array([signbit(m) for m in native],dtype=np.uint8)
def affine(A,b):
    R=np.column_stack([A,b]).copy()%2; nr,nc=A.shape;r=0;pv=[]
    for c in range(nc):
        nz=np.flatnonzero(R[r:,c])
        if not len(nz):continue
        j=r+nz[0];R[[r,j]]=R[[j,r]]
        for i in range(nr):
            if i!=r and R[i,c]:R[i]^=R[r]
        pv.append(c);r+=1
    if np.any(R[r:,-1]):return r,None,[]
    x=np.zeros(nc,dtype=np.uint8);x[pv]=R[:r,-1]
    ker=[]
    for c in set(range(nc))-set(pv):
        y=np.zeros(nc,dtype=np.uint8);y[c]=1;y[pv]=R[:r,c];ker.append(y)
    return r,x,ker
rank,x,ker=affine(M,s)
assert rank==21 and x is not None and len(ker)==7
sols=[x^np.bitwise_xor.reduce(np.stack([np.zeros(28,dtype=np.uint8)]+[v for bit,v in zip(bs,ker) if bit]),axis=0) for bs in product(range(2),repeat=7)]
assert len({tuple(x) for x in sols})==128
def pm(v):
    if not v:yield ();return
    for b in v[1:]:
        for sub in pm([x for x in v if x not in (v[0],b)]):
            yield ((v[0],b),)+sub
allm=list(pm(list(range(8))))
assert len(allm)==105
extra=[m for m in allm if m not in native]
assert len(extra)==77
witnesses=[]
for m in extra:
    assert all((row(m)@v)%2!=signbit(m) for v in sols)
    r,z,k=affine(M.T,row(m));assert r==21 and len(k)==7 and z is not None
    solution_vectors=[z^np.bitwise_xor.reduce(np.stack([np.zeros(28,dtype=np.uint8)]+[v for bit,v in zip(bs,k) if bit]),axis=0) for bs in product(range(2),repeat=7)]
    assert all((u@s)%2!=signbit(m) for u in solution_vectors)
    best=min(solution_vectors,key=lambda u:(int(u.sum()),tuple(u)))
    witnesses.append(dict(extra_matching=m,extra_sign=(-1)**signbit(m),native_contexts=np.flatnonzero(best).tolist(),context_count=int(best.sum())+1))
witness_sizes=dict(Counter(w['context_count'] for w in witnesses))
assert sum(witness_sizes.values())==77
# Matrix CAR and matching sign identity.
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
def kronlist(A):
    out=np.array([[1]],complex)
    for a in A:out=np.kron(out,a)
    return out
G=[kronlist([Z]*j+[p]+[I]*(3-j)) for j in range(4) for p in (X,Y)]
even=[j for j in range(16) if j.bit_count()%2==0];odd=[j for j in range(16) if j.bit_count()%2]
B={e:(1j*G[e[0]]@G[e[1]])[np.ix_(even,even)] for e in pairs}
J=np.eye(8,dtype=complex)
def matprod(lst):
    v=J.copy()
    for a in lst:v=v@a
    return v
for m in allm:assert np.array_equal(matprod([B[e] for e in m]),(-1)**signbit(m)*J)
for c in contexts:
    assert np.array_equal(matprod([B[e] for e in c['relative_pairs']]),(-1)**signbit(c['matching'])*B[c['central']])
# QND optical path qutrit gate exp(i 2pi/3 diag(0,1,-1) tensor B);
# optical |+> becomes a Fourier marker for eigenvalue ±1, and F† yields 1 or 2.
F=np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
maxread=0.;maxquart=0.;quartics=set();quart_checks=0
for e,b in B.items():
    U=expm(2j*np.pi/3*np.kron(np.diag([0,1,-1]),b))
    V=np.kron(F.conj().T,J)@U@np.kron(np.ones((3,1))/np.sqrt(3),J)
    Ks=V.reshape(3,8,8)
    maxread=max(maxread,float(np.max(abs(Ks-np.stack([np.zeros((8,8)),(J+b)/2,(J-b)/2])))))
    # Exact coherent readout then optical phase and inverse.
    D=np.diag(np.exp(1j*.37*np.array([0,1,-1])))
    maxread=max(maxread,float(np.max(abs(V.conj().T@np.kron(D,J)@V-expm(1j*.37*b)))))
assert maxread<1e-12
for c in contexts:
    ext=c['relative_pairs'];ranks=[]
    for bs in product((-1,1),repeat=3):
        P=matprod([(J+b*B[e])/2 for e,b in zip(ext,bs)])
        assert np.array_equal(P@P,P)
        assert np.trace(P)==1
        assert np.array_equal(B[c['central']]@P,((-1)**signbit(c['matching'])*np.prod(bs))*P)
        ranks.append(int(np.trace(P).real))
    assert ranks==[1]*8
    # A two-marker phase pulse gives any product of two commuting parities.
    for e,f in combinations(c['matching'],2):
        mask=sum(1<<i for i in e+f);quartics.add(min(mask,mask^255))
        # Build ideal coherent isometry from commuting readout Kraus products.
        labels=[(a,b) for a,b in product((-1,1),repeat=2)]
        V=np.vstack([((J+a*B[e])/2)@((J+b*B[f])/2) for a,b in labels])
        D=np.diag([np.exp(1j*.37*a*b) for a,b in labels])
        err=np.max(abs(V.conj().T@np.kron(D,J)@V-expm(1j*.37*B[e]@B[f])))
        maxquart=max(maxquart,float(err));quart_checks+=1
assert maxquart<1e-12
# Recover which quartics are present from mod-3 winding ranks, not a count guess.
# Tree gauge leaves eight chords.
tree=set();seen={0};q=[0]
for u in q:
    for v in adj[u]:
        if v not in seen:
            seen.add(v);q.append(v);tree.add(tuple(sorted((u,v))))
chords=[e for e in edges if e not in tree]
ci={e:i for i,e in enumerate(chords)}
def facevec(c):
    out=np.zeros(8,int)
    for u,v in zip(c,c[1:]+c[:1]):
        e=tuple(sorted((u,v)))
        if e in ci:out[ci[e]]+=1 if u<v else -1
    return out
def rank3(M):
    M=np.array(M,dtype=int)%3;r=0
    for c in range(M.shape[1]):
        nz=np.flatnonzero(M[r:,c])
        if not len(nz):continue
        k=r+nz[0];M[[r,k]]=M[[k,r]];M[r]*=pow(int(M[r,c]),-1,3);M[r]%=3
        for j in range(r+1,len(M)):M[j]=(M[j]-M[j,c]*M[r])%3
        r+=1
    return r
field=np.array(list(product(range(3),repeat=8)))
bases=[]
for t in tori:
    f=np.stack([facevec(c) for c in t])
    flat=field[np.all(field@f.T%3==0,axis=1)]
    assert len(flat)==9
    b=[flat[1]]
    b.append(next(v for v in flat if rank3(b+[v])==2))
    bases.append(b)
rank7=set()
for c in combinations(range(8),4):
    if 0 not in c:continue
    mask=sum(1<<i for i in c)
    r=rank3(np.array([bases[i] for i in c]).reshape(8,8))
    if r==7:rank7.add(min(mask,mask^255))
    else:assert r==8
assert quartics==rank7 and len(rank7)==21
# An orbit census of all perfect matchings under native graph automorphisms.
def act_match(g,m):return tuple(sorted(tuple(sorted(g[i] for i in e)) for e in m))
seen=set();orbits=[]
for m in allm:
    if m in seen:continue
    orbit={act_match(g,m) for g in gt};seen|=orbit
    if m in native:
        assert orbit<=set(native);wsize=0
    else:
        assert not orbit&set(native)
        wsize=next(w['context_count'] for w in witnesses if w['extra_matching']==m)
        assert all(next(w['context_count'] for w in witnesses if w['extra_matching']==a)==wsize for a in orbit)
    orbits.append((len(orbit),wsize))
assert len(seen)==105
# Missing quartic contexts follow the graph incidence itself.
def qlabels(m):
    return {min(sum(1<<i for i in e+f),255^sum(1<<i for i in e+f)) for e,f in combinations(m,2)}
def act_mask(g,m):
    r=sum(1<<g[i] for i in range(8) if (m>>i)&1);return min(r,r^255)
allq=set.union(*(qlabels(m) for m in allm))
assert len(allq)==35
vlabels=allq-rank7
# Generic exact stabilizer dictionary.
def dictionary(orb,action,target,acttarget):
    a=min(orb);st={i for i,g in enumerate(gt) if action(g,a)==a}
    match=[b for b in target if {i for i,g in enumerate(full) if acttarget(g,b)==b}==st]
    if not match:return None
    b=match[0]
    D={action(t,a):acttarget(g,b) for t,g in zip(gt,full)}
    assert len(D)==len(orb) and len(set(D.values()))==len(orb)
    assert all(D[action(t,a)]==acttarget(g,D[a]) for a in orb for t,g in zip(gt,full))
    return D
pv=dictionary(vlabels,act_mask,list(range(14)),lambda g,v:g[v])
pe=dictionary(rank7,act_mask,edges,lambda g,e:tuple(sorted(g[v] for v in e)))
assert pv is not None and pe is not None
ext14={w['extra_matching'] for w in witnesses if w['context_count']==8}
ext21={w['extra_matching'] for w in witnesses if w['context_count']==10 and len(qlabels(w['extra_matching'])-rank7)==2}
ext42=set(extra)-ext14-ext21
mv=dictionary(ext14,act_match,list(range(14)),lambda g,v:g[v])
me=dictionary(ext21,act_match,edges,lambda g,e:tuple(sorted(g[v] for v in e)))
md=dictionary(ext42,act_match,edges+[e[::-1] for e in edges],lambda g,e:tuple(g[v] for v in e))
assert mv is not None and me is not None and md is not None
v_geometry=[sorted(pv[q] for q in qlabels(m))==sorted(adj[v]) for m,v in mv.items()]
e_geometry=[{pv[q] for q in qlabels(m) if q in pv}==set(e) and {pe[q] for q in qlabels(m) if q in pe}=={e} for m,e in me.items()]
d_geometry=[(sorted(pv[q] for q in qlabels(m) if q in pv),[pe[q] for q in sorted(qlabels(m)) if q in pe],e) for m,e in md.items()]
assert all(v_geometry) and all(e_geometry)
assert all(vs==[e[0]] and {tuple(f) for f in es}=={tuple(sorted((a,e[1]))) for a in adj[e[1]] if a!=e[0]} for vs,es,e in d_geometry)
native_geometry=[{pe[q] for q in qlabels(c['matching'])}=={tuple(sorted(p[1:3])) for p in c['paths']} for c in contexts]
assert all(native_geometry)
# Genuine Spin(8)-equivariant triality transfer V ⊗ S+ -> S-.
W=[g[np.ix_(odd,even)] for g in G]
T=np.hstack(W)
assert np.array_equal(T@T.conj().T,8*J)
cov=0.;comm=0.
for a,b in pairs:
    spin=G[a]@G[b]/2
    sm=spin[np.ix_(odd,odd)];sp=spin[np.ix_(even,even)]
    R=np.zeros((8,8));R[a,b]=1;R[b,a]=-1
    cov=max(cov,float(np.max(abs(sm@T-T@(np.kron(R,J)+np.kron(J,sp))))))
    # Direct same-axis vector vs spinor generator spectral contradiction.
    assert np.linalg.matrix_rank(R)==2 and np.linalg.matrix_rank(sp)==8
assert cov==0.
# Physical parity-preserving bilinear ηγ_i across extra ancillary mode (η JW).
P4=kronlist([Z]*4);eta=np.kron(P4,X);Gt=[np.kron(g,I) for g in G];P5=np.kron(P4,Z)
src=[2*i for i in even];dst=[2*i+1 for i in odd]
C=[]
for i,g in enumerate(Gt):
    h=1j*eta@g
    assert np.array_equal(h,h.conj().T) and np.array_equal(h@P5,P5@h)
    C.append(h[np.ix_(dst,src)])
    assert np.array_equal(C[-1],-1j*W[i])
Tphys=np.hstack(C)
# Photon occupation in 8 source modes or one sink; supplied local parity-even coupling.
H=np.block([[np.zeros((64,64)),Tphys.conj().T],[Tphys,np.zeros((8,8))]])
Pbright=Tphys.conj().T@Tphys/8
assert np.array_equal(Pbright@Pbright,Pbright)
ev=np.linalg.eigvalsh(H)
assert sum(abs(ev)<1e-10)==56
assert sum(abs(ev-np.sqrt(8))<1e-10)==8
assert sum(abs(ev+np.sqrt(8))<1e-10)==8
U=expm(-1j*np.pi/(2*np.sqrt(8))*H)
assert np.max(abs(U[64:,:64]+1j*Tphys/np.sqrt(8)))<1e-12
rng=np.random.default_rng(831992);real_probs=[];complex_probs=[];transfer_err=0.
for _ in range(40):
    psi=rng.normal(size=8)+1j*rng.normal(size=8);psi/=np.linalg.norm(psi)
    v=rng.normal(size=8);v/=np.linalg.norm(v)
    w=U[64:,:64]@np.kron(v,psi)
    real_probs.append(float(np.vdot(w,w).real))
    transfer_err=max(transfer_err,float(np.max(abs(w-(-1j*Tphys@np.kron(v,psi)/np.sqrt(8))))))
    v=rng.normal(size=8)+1j*rng.normal(size=8);v/=np.linalg.norm(v)
    w=U[64:,:64]@np.kron(v,psi);complex_probs.append(float(np.vdot(w,w).real))
assert np.max(abs(np.array(real_probs)-1/8))<1e-12
assert max(complex_probs)<=.25+1e-12
# Singular values of complex v=(e0+i e1)/sqrt2 extreme.
v=np.zeros(8,complex);v[0]=1/np.sqrt(2);v[1]=1j/np.sqrt(2)
T_v=Tphys@np.kron(v[:,None],J)
extremes=np.linalg.eigvalsh(T_v.conj().T@T_v/8)
assert np.max(abs(extremes-np.array([0]*4+[.25]*4)))<1e-12
# Deterministic inverse on bright states. GHZ is non-Gaussian, optical marginal maximally mixed.
def reduced_spectrum(psi):
    v=(Tphys.conj().T@psi/np.sqrt(8)).reshape(8,8)
    return np.linalg.eigvalsh(v@v.conj().T).tolist()
vac=np.zeros(8,complex);vac[0]=1
ghz=vac.copy();ghz[-1]=1;ghz/=np.sqrt(2)
vacsp=reduced_spectrum(vac);ghzsp=reduced_spectrum(ghz)
assert np.max(abs(np.array(vacsp)-np.array([0]*4+[.25]*4)))<1e-12
assert np.max(abs(np.array(ghzsp)-1/8))<1e-12
# Verify triality outer transformation at Cartan weights and D4 roots.
# H maps vector weights to one spinor weights, and swaps the other parity appropriately.
Had=np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]],dtype=int)/2
vec={tuple(a) for j in range(4) for a in [np.eye(4)[j],-np.eye(4)[j]]}
sp1={tuple(np.array(bs)/2) for bs in product((-1,1),repeat=4) if np.prod(bs)==1}
sp2={tuple(np.array(bs)/2) for bs in product((-1,1),repeat=4) if np.prod(bs)==-1}
roots={tuple(a*np.eye(4)[i]+b*np.eye(4)[j]) for i,j in combinations(range(4),2) for a,b in product((-1,1),repeat=2)}
assert {tuple(Had@v) for v in vec}==sp1 and {tuple(Had@v) for v in sp1}==vec
assert {tuple(Had@v) for v in sp2}==sp2 and {tuple(Had@v) for v in roots}==roots
reflection=np.diag([-1,1,1,1]);Tau=Had@reflection
assert np.array_equal(Tau@Tau@Tau,np.eye(4))
assert [{tuple(Tau@v) for v in w}==nextw for w,nextw in [(vec,sp1),(sp1,sp2),(sp2,vec)]]==[True]*3 or [{tuple(Tau@v) for v in w}==nextw for w,nextw in [(vec,sp2),(sp1,vec),(sp2,sp1)]]==[True]*3
# Output only deterministic fields; tiny roundoff shown as rounded values.
out=dict(tori=8,automorphisms=336,hexagons=28,contexts=contexts,matching_incidence_census=dict(Counter(Counter(p for m in native for p in m).values())),
    native_rank=rank,native_negative_contexts=int(s.sum()),native_sign_assignments=len(sols),additional_matchings=77,additional_contexts_inconsistent=77,
    minimum_contextual_witness_sizes=witness_sizes,witnesses=witnesses,majorana_product_checks=105,commuting_matching_joint_rank1_cases=224,
    qutrit_readout_cases=28,readout_max_residual=round(maxread,14),phase_kickback_product_checks=quart_checks,quartic_labels=len(quartics),quartic_labels_equal_rank7_partitions=True,perfect_matching_orbits=sorted(orbits),vertex_matching_neighbor_quartics=sum(v_geometry),edge_matching_incidence_quartics=sum(e_geometry),directed_matching_geometry=d_geometry,native_middle_edge_quartic_checks=sum(native_geometry),quartic_residual=round(maxquart,14),
    triality_generators=28,covariance_residual=cov,vector_generator_rank=2,spinor_generator_rank=8,bright_dimension=8,dark_dimension=56,
    joint_hilbert_dimension=72,parity_preserving_couplings=8,real_input_transfer_probability=round(np.mean(real_probs),14),real_transfer_tests=len(real_probs),
    complex_transfer_probability_range=[round(min(complex_probs),12),round(max(complex_probs),12)],complex_optimum=.25,transfer_residual=round(transfer_err,14),
    inverse_vacuum_optical_spectrum=[round(x,12) for x in vacsp],inverse_ghz_optical_spectrum=[round(x,12) for x in ghzsp],
    D4_triality_order=3,D4_roots=len(roots))
print(json.dumps(out,indent=2))
