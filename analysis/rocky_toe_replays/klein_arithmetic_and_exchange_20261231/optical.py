"""Native discrete optical-Majorana gates, offline injection and transient marker protection.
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
# Pauli labels from even subsets modulo full parity.
def mask(e):return sum(1<<i for i in e)
def cm(m):return min(m,m^255)
def quart(m):return {cm(mask(e+f)) for e,f in combinations(m,2)}
bil={cm(mask(e)) for e in pairs}
quad=set.union(*(quart(m) for m in native))
def pm(v):
    if not v:yield ();return
    for b in v[1:]:
        for sub in pm([x for x in v if x not in (v[0],b)]):yield ((v[0],b),)+sub
allm=list(pm(list(range(8))))
allquad=set.union(*(quart(m) for m in allm))
assert len(bil)==28 and len(quad)==21 and len(allquad)==35
def closure(S):
    S=set(S)
    while True:
        new=S|{cm(a^b) for a,b in combinations(S,2) if (a&b).bit_count()%2}
        if new==S:return S
        S=new
assert len(closure(bil))==28 and len(closure(bil|quad))==63
# All axes can be paired with a supplied anticommuting axis. Each pair supports
# a true two-dimensional Pauli algebra; two 120-degree SU2 rotations have trace 1/2.
axes=bil|quad; assert all(any((a&b).bit_count()%2 for b in axes) for a in axes)
I=np.eye(2);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
def kprod(ms):
    U=np.array([[1]],complex)
    for m in ms:U=np.kron(U,m)
    return U
G=[kprod([Z]*j+[p]+[I]*(3-j)) for j in range(4) for p in (X,Y)]
even=[i for i in range(16) if i.bit_count()%2==0]
J=np.eye(8)
def gamma_mask(a):
    s=[i for i in range(8) if a>>i&1]
    v=np.eye(16,dtype=complex)
    for i in s:v=v@G[i]
    v*=1j**(len(s)//2)
    return v[np.ix_(even,even)]
ops={a:gamma_mask(a) for a in axes}
theta=2*np.pi/3
U={a:np.cos(theta)*J+1j*np.sin(theta)*P for a,P in ops.items()}
max_group=0.
for a in axes:
    b=next(b for b in axes if (a&b).bit_count()%2)
    max_group=max(max_group,float(abs(np.trace(U[a]@U[b])/4-.5)))
    assert np.max(abs(U[a]@U[a]@U[a]-J))<1e-12
assert max_group<1e-12
# Marker phase kickback: hybrid controlled shift in b=±1 branches.
w=np.exp(2j*np.pi/3);Q=np.roll(np.eye(3),1,axis=0);D=np.diag([1,w,w*w])
Pplus=(I+Z)/2;Pminus=(I-Z)/2
S=np.kron(Pplus,Q)+np.kron(Pminus,Q.T)
kick=S.conj().T@np.kron(I,D)@S
assert np.max(abs(kick-np.kron(np.diag([w,w.conjugate()]),D)))<1e-12
# Hybrid entangler Choi Schmidt coefficients and exact product stabilizer bound 1/2.
choi=S.reshape(2,3,2,3).transpose(0,2,1,3).reshape(4,9)/np.sqrt(6)
sch=np.linalg.svd(choi,compute_uv=False)
assert np.max(abs(sch-np.array([1/np.sqrt(2),1/np.sqrt(2),0,0])))<1e-12
# Choi branch vectors themselves stabilizers (qubit computational copies and qutrit Pauli Bell).
# Likewise the |+>|0> output has Schmidt coefficients 1/sqrt2 each.
resource=np.diag([w,w.conjugate()])@np.ones(2)/np.sqrt(2)
bloch=[float(np.vdot(resource,p@resource).real) for p in (X,Y,Z)]
assert abs(sum(abs(b) for b in bloch)-(1+np.sqrt(3))/2)<1e-12
magic_fidelity=(1+max(abs(b) for b in bloch))/2
depol_threshold=1-1/sum(abs(b) for b in bloch)
# Actual offline-resource online injection. For resource U^m|+>, CNOT
# from target to resource and Z measurement give U^m or U^-m with p=1/2.
CNOT=np.zeros((4,4),complex)
for x,y in product(range(2),repeat=2):CNOT[2*x+(y^x),2*x+y]=1
Ui=np.diag([w,w.conjugate()])
injres=0.
for m in (1,2):
    res=np.linalg.matrix_power(Ui,m)@np.ones(2)/np.sqrt(2)
    V=CNOT@np.kron(np.eye(2),res[:,None])
    for b in (0,1):
        K=V.reshape(2,2,2)[:,b,:]
        injres=max(injres,float(np.max(abs(K-np.linalg.matrix_power(Ui,m if b==0 else -m)/np.sqrt(2)))))
assert injres<1e-12
# Adaptive update: exponent target 1; use m=1-current mod3. Success 0,
# failure 1 flips between accumulated exponents 0 and 2.
pending=[(0,1.)];injection_outcomes=[]
for rounds in range(1,9):
    next_pending=[];succ=0.
    for e,p in pending:
        m=(1-e)%3;assert m in (1,2)
        assert (e+m)%3==1
        succ+=p/2;next_pending.append(((e-m)%3,p/2))
    pending=next_pending
    injection_outcomes.append(dict(rounds=rounds,not_completed=sum(p for e,p in pending)))
assert all(x['not_completed']==2.**(-x['rounds']) for x in injection_outcomes)
# A qutrit quadratic polynomial in three readout labels implements 3^6
# distinct projective phases; fourth label is the central parity product up to sign.
bvals=np.array(list(product((1,2),repeat=3)),dtype=int)
basis_poly=np.column_stack([bvals]+[(bvals[:,i]*bvals[:,j]) for i,j in combinations(range(3),2)])
phase_vectors={tuple((basis_poly@np.array(c)- (basis_poly@np.array(c))[0])%3) for c in product(range(3),repeat=6)}
basis_full=np.column_stack([basis_poly,np.prod(bvals,axis=1)])
full_phases={tuple((basis_full@np.array(c)-(basis_full@np.array(c))[0])%3) for c in product(range(3),repeat=7)}
assert len(phase_vectors)==729 and len(full_phases)==2187
# Fully measured quartic and quotient measurement differ. Stabilizer measurement of
# two commuting B's then forgetting individual values kills extra off-diagonal terms.
P=ops[min(bil)];q=next(q for q in bil if q!=min(bil) and not ((q&min(bil)).bit_count()%2))
R=ops[q]
Pjoint=[((J+a*P)/2)@((J+b*R)/2) for a,b in product((-1,1),repeat=2)]
Pprod=[(J+a*P@R)/2 for a in (-1,1)]
# Entanglement fidelity w.r.t identity is sum |tr(K)|²/d².
ef_joint=sum(abs(np.trace(K))**2 for K in Pjoint)/64
ef_prod=sum(abs(np.trace(K))**2 for K in Pprod)/64
assert abs(ef_joint-.25)<1e-12 and abs(ef_prod-.5)<1e-12
# 9-qutrit concatenated code. X stabilizer space is four-dimensional;
# |0_L> has 81 words, all Z checks of this state form its orthogonal complement.
inner=np.array([0,1,2],dtype=int)
Gx=np.stack([np.repeat(np.eye(3,dtype=int)[i],3) for i in range(3)]+[np.tile(inner,3)])
lx=np.kron(inner,inner);lz=np.kron(np.array([2,1,0]),np.array([2,1,0]))
assert (lx@lz)%3==1 and np.all(Gx@lz%3==0)
word0=np.array(list(product(range(3),repeat=4)))@Gx%3
assert len({tuple(v) for v in word0})==81
codewords=[{tuple(x) for x in (word0+j*lx)%3} for j in range(3)]
assert all(not codewords[i]&codewords[j] for i,j in combinations(range(3),2))
zall=np.array(list(product(range(3),repeat=9)),int)
zall=zall[np.all(zall@Gx.T%3==0,axis=1)]
assert len(zall)==243
zs=zall[zall@lx%3==0];assert len(zs)==81
# Each |0_L> erased-region state has a stabilizer expansion. Conditional X partial
# branches have identical marginal iff every supported Z check evaluates to 0.
def mask3(x):return sum(1<<j for j,v in enumerate(x) if v)
zsupport=[mask3(z) for z in zall]
erasures=[sum(1<<j for j in c) for k in range(4) for c in combinations(range(9),k)]
supported={e:np.array([z for z,m in zip(zall,zsupport) if m&e==m]) for e in erasures}
def leak(v):
    return frozenset(e for e,A in supported.items() if np.any(A@v%3))
assert not leak(lx) and not leak(np.zeros(9,int))
# All 81 logical-X representatives, 512 possible partial masks per representative.
# For each rep dynamic minimax over sequential single-qutrit pulse orders.
represults=[];best=None;all_leak_by_size=Counter()
for coeff in product(range(3),repeat=4):
    x=(lx+np.array(coeff)@Gx)%3
    support=np.flatnonzero(x).tolist();n=len(support)
    leaks={}
    for mask in range(1<<n):
        v=np.zeros(9,int)
        for i,j in enumerate(support):
            if mask>>i&1:v[j]=x[j]
        L=leak(v);leaks[mask]=L
        all_leak_by_size.update(e.bit_count() for e in L)
    # Exact Pareto dynamic program for union of leaks encountered; only 3 inner-block erasures possible.
    dyn={0:{frozenset():()}}
    for mask in range(1,1<<n):
        states={}
        for i in range(n):
            if not mask>>i&1:continue
            prev=mask^(1<<i)
            for old,order in dyn[prev].items():
                union=old|leaks[mask]
                states.setdefault(union,order+(support[i],))
        keep={}
        for u,path in sorted(states.items(),key=lambda k:(len(k[0]),tuple(sorted(k[0])))):
            if not any(v<=u for v in keep):keep[u]=path
        dyn[mask]=keep
    # min maximum instantaneous leak count
    cost={0:0}
    for mask in range(1,1<<n):
        cost[mask]=min(max(cost[mask^(1<<i)],len(leaks[mask])) for i in range(n) if mask>>i&1)
    union,order=min(dyn[(1<<n)-1].items(),key=lambda k:(len(k[0]),tuple(k[1])))
    least=cost[(1<<n)-1]
    represults.append(dict(weight=n,union=len(union),peak=least,generator=x.tolist(),order=list(order)))
    key=(len(union),least,n,tuple(order))
    if best is None or key<best[0]:best=(key,x,order,union)
assert best[0][:3]==(2,1,4)
assert all_leak_by_size.keys()=={3}
assert min(r['union'] for r in represults)==2
# Explicit base schedule block-by-block, full ideal operations: +four controlled X,
# four marker Z, inverse-four controlled X. Track pulse gaps.
_,xb,order,union=best
zorder=np.flatnonzero(lz).tolist();assert len(zorder)==4
sequence=[('cX',j,int(xb[j])) for j in order]+[('Z',j,int(lz[j])) for j in zorder]+[('cX',j,int(-xb[j])%3) for j in reversed(order)]
prefix=[np.zeros(9,dtype=int)]
for typ,j,a in sequence:
    nxt=prefix[-1].copy()
    if typ=='cX':nxt[j]=(nxt[j]+a)%3
    prefix.append(nxt)
assert np.all(prefix[-1]==0)
# Syndrome checks for both marker code stabilizer spaces (not logical Z).
stabs_z=zs
def synd(x,z):return tuple(np.r_[stabs_z@x%3,Gx@z%3])
fault_types=[(x,z) for x,z in product(range(3),repeat=2) if (x,z)!=(0,0)]
locs=[(t,j) for t in range(len(prefix)) for j in range(9)]
single_count=0;single_bad=0;seen_response={}
for t,j in locs:
    for x,z in fault_types:
        xx=np.zeros(9,int);zz=xx.copy();xx[j]=x;zz[j]=z
        sy=synd(xx,zz);assert any(sy)
        delta=int(z*prefix[t][j]%3)
        single_count+=1;single_bad+=delta!=0
        seen_response.setdefault(sy,set()).add(delta)
# Two faults at distinct gap-site locations; only inverse errors on same site
# can pass ideal current final syndrome. Count directly exact combinatorics.
# A check at gap c samples all faults at gaps <=c.
def census(checks):
    accepted=bad=0;example=None
    for (t,j),(u,k) in combinations(locs,2):
        if j!=k:continue # no nonzero weight<=2 stabilizer or logical
        assert t<u
        if any(t<=c<u for c in checks):continue
        for x,z in fault_types:
            accepted+=1
            delta=int(z*(prefix[t][j]-prefix[u][j])%3)
            if delta:
                bad+=1
                if example is None:example=(t,u,j,x,z,delta)
    return accepted,bad,example
# check that no different-site two faults can be zero syndrome.
smap={}
for j in range(9):
    for x,z in fault_types:
        xx=np.zeros(9,int);zz=xx.copy();xx[j]=x;zz[j]=z;sy=synd(xx,zz)
        assert sy not in smap;smap[sy]=(j,x,z)
assert len(smap)==72
n2=len(locs)*(len(locs)-1)//2*64
c0=census([]);cmid=census([4,8])
mandatory=[t for t,p in enumerate(prefix[:-1]) if np.any(p!=prefix[t+1])]
assert len(mandatory)==8 and census(mandatory)[1]==0
assert all(census([t for t in mandatory if t!=r])[1]>0 for r in mandatory)
# Exact branch simulation with computational basis codeword amplitudes and modular-3 phases.
def branch(b,faults):
    states=word0.copy();phase=np.zeros(len(states),dtype=int)
    for t in range(len(prefix)):
        for j,x,z in faults.get(t,[]):
            phase=(phase+z*states[:,j])%3
            states[:,j]=(states[:,j]+x)%3
        if t==len(sequence):break
        typ,j,a=sequence[t]
        if typ=='cX':states[:,j]=(states[:,j]+a*b)%3
        else:phase=(phase+a*states[:,j])%3
    return {tuple(s):int(p) for s,p in zip(states,phase)}
for b in (1,2):
    out=branch(b,{})
    assert set(out)==codewords[0] and set(out.values())=={b}
t,u,j,x,z,delta=c0[2]
faults={t:[(j,x,z)],u:[(j,(-x)%3,(-z)%3)]}
actual=[]
for b in (1,2):
    out=branch(b,faults);assert set(out)==codewords[0] and len(set(out.values()))==1
    actual.append((next(iter(out.values()))-b)%3)
assert (actual[0]-actual[1])%3==(-delta)%3 or (actual[0]-actual[1])%3==delta%3
# Stronger obstruction: intermediate static optical checks reveal data.
# A conjugated joint check is required, and a full inner Z stabilizer at
# one gap is an undetectable THREE-location fault producing data phase.
first=1
triple=next(e for e in leak(prefix[first]) if e.bit_count()==3)
triple_sites=[j for j in range(9) if triple>>j&1]
ztrip=np.array([int(j in triple_sites) for j in range(9)])
assert not any(synd(np.zeros(9,int),ztrip)) # optical code stabilizer
alpha=int(ztrip@prefix[first]%3);assert alpha!=0
# Bare Z check response on fault-free partial branches.
for b in (1,2):
    words=(word0+b*prefix[first])%3
    assert set(words@ztrip%3)=={(b*alpha)%3}
triple_faults={first:[(j,0,1) for j in triple_sites]}
triple_phases=[]
for b in (1,2):
    out=branch(b,triple_faults);assert set(out)==codewords[0] and len(set(out.values()))==1
    triple_phases.append((next(iter(out.values()))-b)%3)
assert triple_phases==[(b*alpha)%3 for b in (1,2)]
# Conditional two-fault accepted resource states: phase errors ± equally frequent.
# Uniform accepted cases yield Bloch contraction 1-3 epsilon/2.
resource_noise=[]
for c in (c0,cmid):
    eps=c[1]/c[0];contraction=1-1.5*eps
    resource_noise.append(dict(conditional_malignant_fraction=round(eps,12),bloch_contraction=round(contraction,12),
        stabilizer_octahedron_witness=round(contraction*sum(abs(b) for b in bloch),12),
        accepted_bad_p2_coefficient=c[1]/64))
# Erasure while synchronized simultaneous physical pulses: reduced inner code
# projector on a nontrivially shifted block, branches ± under fractional X.
inner_words=[np.array([(a,a+j,(a+2*j)%3) for a in range(3)])%3 for j in range(3)]
rho=np.zeros((27,27),complex)
for ws in inner_words:
    v=np.zeros(27,complex)
    for a,b,c in ws:v[9*a+3*b+c]=1/np.sqrt(3)
    rho+=np.outer(v,v.conj())/3
F=np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
# Q Fourier eigenvalue w^{-k}; principal generator phase [0,-2pi/3,+2pi/3].
K=F@np.diag([0,-theta,theta])@F.conj().T
assert np.max(abs(expm(1j*K)-Q))<1e-12
block=next(xb[3*k:3*k+3] for k in range(3) if np.any(xb[3*k:3*k+3]))
# For powers 1,2 use signed representatives +1,-1 to obtain shortest rotations.
signed=np.where(block==2,-1,block)
fractions=[]
for t in np.linspace(0,1,9):
    V=kprod([expm(1j*t*a*K) for a in signed]);Vp=V@rho@V.conj().T;Vm=V.conj().T@rho@V
    D=.5*np.sum(abs(np.linalg.eigvalsh(Vp-Vm)))
    fractions.append([float(t),round(float(D),12)])
assert abs(fractions[0][1])<1e-12 and abs(fractions[-1][1])<1e-12 and max(v for _,v in fractions)>0.1
# Batch complete inner logical shifts: protection at the boundaries only.
batched=[np.zeros(9,int)]
for i in range(3):
    if np.any(xb[3*i:3*i+3]):
        v=batched[-1].copy();v[3*i:3*i+3]=xb[3*i:3*i+3];batched.append(v)
assert all(not leak(v) for v in batched)
# Store the marker during QND. Three independent erasure patterns within any
# branch code correct by the earlier code theorem; dynamic counterexample is distinct.
out=dict(native_contexts=28,extra_contexts=77,native_bilinear_axes=len(bil),native_quartic_axes=len(quad),all_quartic_axes=len(allquad),
    bilinear_lie_closure=len(closure(bil)),native_total_lie_closure=len(closure(axes)),discrete_order3_axis_count=len(axes),su2_trace_residual=round(max_group,14),
    Choi_Schmidt_coefficients=[round(float(x),12) for x in sch],hybrid_stabilizer_fidelity=.5,magic_bloch=[round(b,12) for b in bloch],magic_stabilizer_fidelity=round(magic_fidelity,12),
    depolarization_magic_threshold=round(depol_threshold,12),injection_matrix_residual=round(injres,14),injection_outcomes=injection_outcomes,injection_expected_resources=2,three_marker_projective_phases=len(phase_vectors),four_marker_projective_phases=len(full_phases),
    individual_measurement_efidelity=ef_joint,product_measurement_efidelity=ef_prod,
    optical_codeword_terms=81,logical_X_representatives=81,representative_census=dict(Counter(str((r['weight'],r['union'],r['peak'])) for r in represults)),
    optimal_representation=xb.tolist(),optimal_sequential_order=list(order),minimum_leak_union=2,minimum_peak_leaks=1,unsafe_erasure_weight=3,
    optimal_unsafe_erasure_supports=[[j for j in range(9) if (e>>j)&1] for e in sorted(union)],
    complete_block_shift_boundaries=len(batched),continuous_synchronized_inner_erasure_trace_distances=fractions,
    physical_pulse_count=len(sequence),fault_locations=len(locs),single_marker_fault_cases=single_count,single_marker_faults_induced_data_rotation=single_bad,
    distinct_single_syndrome_count=len(smap),ambiguous_data_phase_syndromes=sum(len(v)>1 for v in seen_response.values()),
    two_marker_fault_cases=n2,final_check_accepted=c0[0],final_check_malignant=c0[1],mid_and_pre_uncompute_check_accepted=cmid[0],mid_and_pre_uncompute_check_malignant=cmid[1],
    exact_malignant_example=list(c0[2]),example_branch_extra_phases=actual,
    ideal_checks_needed_to_remove_all_two_fault_cases=len(mandatory),necessary_check_gaps=mandatory,remaining_two_fault_malignant=census(mandatory)[1],
    intermediate_checks_require_joint_transport=True,bare_check_branch_exponents=[alpha,2*alpha%3],
    undetected_three_fault_gap=first,undetected_three_fault_support=triple_sites,undetected_three_fault_extra_phases=triple_phases,
    accepted_two_fault_resource_noise=resource_noise,
    scope="Marker-only Pauli faults and ideal transported joint syndrome checkpoints at partial shifts; no faulty shared control or hardware threshold.")
print(json.dumps(out,indent=2))
