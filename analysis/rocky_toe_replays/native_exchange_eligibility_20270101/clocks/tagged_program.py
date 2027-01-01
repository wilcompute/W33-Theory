"""Error-transparent optical logical exchange and self-verifying tagged program clocks.
No physical hardware claims: actual effective optical code matrices plus exact
history intertwiners and independent finite shared-seed witness.
"""
import json,itertools as it,math
from pathlib import Path
import numpy as np
from scipy.linalg import expm,eigh
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from scipy.stats import binom
import optical_codes as oc
import transparent_optical as to
import shared_seed_witness as sw
import native_exchange as ne

HERE=Path(__file__).parent
D=256
def mono(m):
    states=np.arange(D,dtype=int);x=states.copy();a=np.ones(D,complex)
    for j in reversed(oc.supp(m)):
        i=j%8;phase=np.array([(-1)**(int(t)&((1<<i)-1)).bit_count() for t in x])
        a*=phase
        if j>=8:a*=1j*(1-2*((x>>i)&1))
        x^=(1<<i)
    M=np.zeros((D,D),complex);M[x,states]=a
    return M

def herm(m):return 1j**(m.bit_count()*(m.bit_count()-1)//2)*mono(m)
def subspace(U,rows,signs,example,logical_basis):
    Q=sum(signs[m]*mono(m)for m in rows)/len(rows)
    assert np.max(abs(Q@Q-Q))<1e-13
    P=Q.copy()
    for x,z in logical_basis:P=P@(np.eye(D)+herm(z))/2
    assert abs(np.trace(P)-1)<1e-12
    v=P[:,int(np.argmax(P.diagonal().real))];v/=np.linalg.norm(v)
    cols=[]
    for a in it.product(range(2),repeat=len(logical_basis)):
        u=v.copy()
        for bit,(x,z) in zip(a,logical_basis):
            if bit:u=herm(x)@u
        cols.append(u)
    V=np.array(cols).T;k=V.shape[1]
    assert np.max(abs(V@V.conj().T-Q))<1e-12
    E=[herm(m) for m in to.E];EV=[e@V for e in E];W=np.concatenate(EV,axis=1)
    assert np.max(abs(W.conj().T@W-np.eye(25*k)))<1e-12
    err=0.;H=[]
    for case in example['cases']:
        l=case['representative'];L=herm(l)
        Ht=np.zeros_like(L)
        for m,a in case['coeffs'].items():
            s=int(m)^l
            Ht+=float(to.F(a))*signs[s]*(1j**(l.bit_count()*(l.bit_count()-1)//2))*oc.cliff_sign(l,s)*mono(int(m))
        assert np.max(abs(Ht-Ht.conj().T))<1e-12
        Llog=V.conj().T@L@V
        h=Ht@W-W@np.kron(np.eye(25),Llog)
        err=max(err,float(np.max(abs(h))))
        H.append((l,Ht,Llog))
    assert err<1e-12
    return V,E,W,H,err

def physical():
    examples=json.loads((HERE/'transparent_examples.json').read_text())
    ex=[]
    for U,R,signs in to.all_codes():
        if list(U)==examples['edge']['omission']:
            edge=subspace(U,R,signs,examples['edge'],[[43,774]])
        if list(U)==examples['theta']['omission']:
            theta=subspace(U,R,signs,examples['theta'],examples['theta_example']['basis'])
    V,E,W,H,err=edge; HX=next(h for a,h,l in H if a==43);HZ=next(h for a,h,l in H if a==774)
    # Hamiltonian pulse, not extension of the algebraic gate outside the correctable span.
    std=sw.native();axes=[]
    for p in sw.sw:
        S=sw.B.T@np.eye(3)[list(p)]@sw.B
        axes.append(S)
    HXlog=V.conj().T@HX@V;HZlog=V.conj().T@HZ@V
    assert np.max(abs(HXlog-sw.pauli[0]))<1e-12
    assert np.max(abs(HZlog-sw.pauli[2]))<1e-12
    HS=[s[0,1]*HX+s[0,0]*HZ for s in axes]
    up=[expm(1j*np.pi/3*(np.eye(D)-h))for h in HS]
    resid=max(np.max(abs(u@W-W@np.kron(np.eye(25),a)))for u,a in zip(up,std));assert resid<1e-11
    # Actual pulse-time single-cell monomial faults, then continuation without recovery.
    pulse_tests=0;phase_res=0
    for i,h in enumerate(HS):
        for z in (0.,.25,.5,.9,1.):
            U0=expm(1j*z*np.pi/3*(np.eye(D)-h));U1=expm(1j*(1-z)*np.pi/3*(np.eye(D)-h))
            for e in E:
                got=U1@e@U0@V
                target=e@V@std[i]
                phase_res=max(phase_res,float(np.max(abs(got-target))));pulse_tests+=1
    assert phase_res<1e-11
    # Selected full compiled shared-seed table (physical encoded actual pulses).
    rec=json.loads((HERE/'shared_seed_witness.json').read_text())['compiled'][1]
    detector=V@np.diag([1.,-1.])@V.conj().T
    val=0.;maxerr=0.;count=0;rep_tests=0
    for i,a in enumerate(rec['prep']):
        for j,b in enumerate(rec['measure']):
            w=[2]*(rec['padding_lengths'][0]-len(a))+a+b+[2]*(rec['padding_lengths'][1]-len(b))
            state=V[:,0]
            for k in w:state=up[k]@state
            z=np.vdot(state,detector@state).real
            val+=int(sw.C[i,j])*z
            maxerr=max(maxerr,abs(z-float(to.F(rec['exact_expectations'][i][j]))));count+=1
            # Sample insertion across all 25 errors on one full trajectory.
            if (i,j)==(2,4):
                for ee in E:
                    for cut in (0,5,len(w)):
                        state=V[:,0]
                        for r in range(len(w)+1):
                            if r==cut:state=ee@state
                            if r<len(w):state=up[w[r]]@state
                        z2=np.vdot(ee.conj().T@state,detector@(ee.conj().T@state)).real
                        assert abs(z-z2)<1e-10;rep_tests+=1
    assert abs(val-float(to.F(rec['exact_twice_witness'])))<1e-10
    return dict(edge_orthogonal_syndromes=25,edge_err_span=50,theta_orthogonal_syndromes=25,theta_err_span=100,
                logical_ET_residuals=[err,theta[-1]],native_gate_residual=float(resid),
                pulse_time_fault_tests=pulse_tests,pulse_time_max_residual=phase_res,encoded_probability_tables=count,
                encoded_witness=val,encoded_max_entry_residual=maxerr,full_word_repeated_insertions=rep_tests)

def prefix_classes(words):
    rows=[]
    for w in words:
        pref=[ne.ga()]
        for j in w:pref.append(ne.ga_mul(ne.u(sw.sw[j]),pref[-1]))
        groups=[]
        for i,x in enumerate(pref):
            found=False
            for r in groups:
                t=ne.exact_standard_trace(ne.ga_mul(ne.ga_dag(pref[r[0]]),x))
                z=ne.mul(t,ne.conj(t))
                assert z[1]==0
                if z[0]==4:r.append(i);found=True;break
            if not found:groups.append([i])
        rows.append(dict(word=list(w),vertices=len(pref),projectively_distinct_prefixes=len(groups),tag_classes=groups))
    return rows

def cooldown(n,q):
    xs=[w for w in range(2**n)if not w&(w<<1)]
    idx={x:i for i,x in enumerate(xs)};H=np.zeros((len(xs),len(xs)))
    for j,x in enumerate(xs):
        for i in range(n):
            if i and x>>(i-1)&1 or i<n-1 and x>>(i+1)&1:continue
            z=q**(i+1);H[j,j]+=(1 if x>>i&1 else z)/(1+z)
            H[j,idx[x^(1<<i)]]-=math.sqrt(z)/(1+z)
    g=np.array([q**(sum(i+1 for i in range(n)if x>>i&1)/2)for x in xs])
    g/=np.linalg.norm(g);assert np.linalg.norm(H@g)<1e-12
    return xs,H,g

def path(L):
    K=L+1;j=np.sqrt(np.arange(1,K)*np.arange(L,0,-1));Jmax=j.max();A=np.diag(j/Jmax,1)+np.diag(j/Jmax,-1)
    T=np.pi*Jmax/2
    return A,T,Jmax
def coupled(L,n,q,beta):
    K=L+1;A,T,Jmax=path(L);v,R=np.linalg.eigh(A)
    xs,H,g=cooldown(n,q);f=np.array([x>>(n-1)&1 for x in xs]);D0=np.diag(1+beta*f)
    # Positive path parent A+L/Jmax; shift is a cooldown potential, included consistently.
    Hp=A+L/Jmax*np.eye(K);e= v+L/Jmax
    layers=[]
    for lam in e:
        ev,M=eigh(H+lam*D0);c=M.T@g
        layers.append((ev,M,c))
    # Mean-rate calibration; search a small interval, deterministic coarse grid.
    mu=float(f@(g*g));Tbar=T/(1+beta*mu)
    def evolve(t):
        parts=np.stack([M@(np.exp(-1j*t*ev)*c)for ev,M,c in layers])
        arr=(R@(R[0,:,None]*parts)).T
        return arr
    cand=[(float(np.linalg.norm(evolve(t)[:,-1])**2),float(t))for t in np.linspace(.94*Tbar,1.06*Tbar,121)]
    success,t=max(cand);w=evolve(t)
    # independently assemble full finite matrix at selected time.
    M=sparse.kron(H,np.eye(K))+sparse.kron(D0,Hp)
    ini=np.kron(g,np.eye(K)[0]);w2=expm_multiply(-1j*t*M,ini).reshape(len(xs),K)
    assert np.max(abs(w-w2))<1e-10
    p=np.linalg.norm(w2[:,-1])**2;assert abs(p-success)<1e-12
    w0=evolve(t/2.);purity=np.trace((w0.conj().T@w0)@(w0.conj().T@w0)).real
    if beta==0:assert p>1-1e-10 and abs(purity-1)<1e-10
    return dict(contacts=L,legal_cooldown_states=len(xs),stages=n,q=q,beta=beta,mean_last_occupation=mu,
                calibrated_duration=t,perfect_uncoupled_duration=T,max_edge_cost=1,endpoint_success=float(success),
                halfway_path_purity=float(purity),joint_state_check=float(np.max(abs(w-w2))))

def tagged_matrix(word):
    U=sw.native();K=len(word)+1;A,T,Jmax=path(len(word));pref=[np.eye(2,dtype=complex)]
    for j in word:pref.append(U[j]@pref[-1])
    # one excitation in each of two rail registers, x=clock and y=tag.
    # Difference x!=y is inert up to a known mismatch potential.
    H0=np.eye(K*K)*(K-1)/Jmax;H=np.kron(H0,np.eye(2)).astype(complex);H0=H0.astype(float)
    for x in range(K):
        for y in range(K):
            if x!=y:
                H0[x*K+y,x*K+y]+=1
                H[2*(x*K+y):2*(x*K+y)+2,2*(x*K+y):2*(x*K+y)+2]+=np.eye(2)
    for x in range(K-1):
        a=x*K+x;b=(x+1)*K+x+1;j=A[x,x+1]
        H0[b,a]=H0[a,b]=j
        H[2*b:2*b+2,2*a:2*a+2]=j*U[word[x]]
        H[2*a:2*a+2,2*b:2*b+2]=j*U[word[x]].conj().T
    # Dressing controlled only by tag, independent of (possibly faulty) clock.
    S=sparse.block_diag([pref[y]for x in range(K)for y in range(K)]).toarray()
    err=float(np.max(abs(H@S-S@np.kron(H0,np.eye(2)))));assert err<1e-12
    assert np.linalg.eigvalsh(H).min()>-1e-10
    # All arbitrary clock matrix units exactly commute with dressing.
    errs=[]
    for i,j in it.product(range(K),repeat=2):
        E=np.zeros((K,K));E[i,j]=1
        E=np.kron(E,np.eye(2*K));errs.append(float(np.max(abs(E@S-S@E))))
    assert max(errs)<1e-12
    # Early/later multiple arbitrary clock faults, endpoint success varies but
    # accepted logical state remains correct. Include coherent permutations.
    rng=np.random.default_rng(1331)
    trials=0;bad=0.;min_p=1.
    a=np.array([1.,.8j]);a/=np.linalg.norm(a);s0=np.zeros(2*K*K,complex);s0[:2]=a
    target=pref[-1]@a
    def gate(t):return expm(-1j*t*H)
    for t1,t2 in ((.2,.7),(.3,.6),(.4,.9)):
        f1=gate(t1*T);f2=gate((t2-t1)*T);f3=gate((1-t2)*T)
        for r in range(10):
            P=rng.permutation(K);ph=np.exp(2j*np.pi*rng.random(K));F1=np.zeros((K,K),complex);F1[P,np.arange(K)]=ph
            P=rng.permutation(K);ph=np.exp(2j*np.pi*rng.random(K));F2=np.zeros((K,K),complex);F2[P,np.arange(K)]=ph
            out=f3@np.kron(F2,np.eye(K*2))@f2@np.kron(F1,np.eye(K*2))@f1@s0
            valid=out[-2:];p=float(np.linalg.norm(valid)**2)
            min_p=min(min_p,p)
            bad=max(bad,float(np.linalg.norm(valid-target*np.vdot(target,valid))))
            assert np.linalg.norm(out)-1<1e-10;trials+=1
    assert bad<1e-10
    z=gate(T)@s0
    assert np.linalg.norm(z[-2:])>1-1e-10
    return dict(word=list(word),tag_vertices=K,unary_tag_logical_qubits=K,binary_tag_qubits=math.ceil(math.log2(K)),
                logical_rails_dimension=K*K*2,intertwiner_residual=err,clock_matrix_unit_checks=len(errs),clock_fault_replays=trials,
                max_wrong_accepted_norm=bad,minimum_accepted_fault_probability=min_p,uncoupled_perfect_transfer=float(np.linalg.norm(z[-2:])**2))

def shots(W):
    # On uniformly sampled nonzero coefficient pairs, the signed binary outcome
    # has classical Bernoulli p0 and ideal p1; choices can be generated independently
    # on both sides, and zero-coefficient settings ignored by fixed rule.
    p0=.5+30/96;p1=.5+W/96
    # Find a conservative iid design, one-sided false positive <=.01 and miss <=.01.
    # Decision threshold fixed midpoint of probabilities.
    for n in range(1000,1000000,100):
        k=math.ceil(n*(p0+p1)/2)
        a=float(binom.sf(k-1,n,p0));b=float(binom.cdf(k-1,n,p1))
        if max(a,b)<=.01:return dict(nonzero_weight_trials=n,classical_p=p0,ideal_p=p1,threshold=k,type1=a,type2=b,expected_total_independent_uniform_trials=n/.8)
    raise AssertionError('shot search failed')

def main():
    rec=json.loads((HERE/'shared_seed_witness.json').read_text())['compiled'][1]
    prep=[(2,)*(rec['padding_lengths'][0]-len(a))+tuple(a)for a in rec['prep']]
    measure=[tuple(b)+(2,)*(rec['padding_lengths'][1]-len(b))for b in rec['measure']]
    pc=prefix_classes(prep+measure+[(1,0,0)*7,(0,1,1)*7])
    no_tag=pc[-2]
    print('prefix counts',[(r['vertices'],r['projectively_distinct_prefixes'])for r in pc],flush=True)
    clocks=[tagged_matrix(prep[0]),tagged_matrix(measure[0])]
    print('tagged matrices passed',flush=True)
    rate=[coupled(L,n,q,b)for L,n,q,b in it.product((5,6),(4,6),(.8,1.),(0.,.03,.1,.3,1.))]
    W=float(to.F(rec['exact_twice_witness']))
    best=[]
    for n,q,b in it.product((4,6),(.8,1.),(0.,.03,.1,.3,1.)):
        joint=math.prod(r['endpoint_success']for r in rate if r['stages']==n and r['q']==q and r['beta']==b)
        best.append(dict(stages=n,q=q,beta=b,joint_success=joint,twice_unconditional_witness_random_replacement=joint*W,
                         certified_against_shared_trit=joint*W>30))
    print('coupled program',best,flush=True)
    phys=physical();print('physical',phys,flush=True)
    out=dict(prefix_class_controls=pc,strict_tag_lower_on_full_V7=no_tag['projectively_distinct_prefixes'],
             tagged_programs=clocks,cooldown_program_rate=rate,joint_experiment=best,
             physical_code=phys,binomial_stat_design=shots(W))
    (HERE/'tagged_program.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':main()
