"""Actual two-qutrit W33 context tomography and optimal graph-state verifier."""
import itertools as it,json
from pathlib import Path
from collections import Counter
import numpy as np
P=Path(__file__).parent
def read(n):return json.loads((P/('toe_20261215_'+n+'_results.json')).read_text())
def vectors(n):return np.array(list(it.product(range(3),repeat=n)),dtype=int)
def rank3(A):
    A=np.array(A,dtype=int).copy()%3;r=0
    for j in range(A.shape[1]):
        q=np.flatnonzero(A[r:,j])
        if not len(q):continue
        i=r+q[0];A[[r,i]]=A[[i,r]];A[r]=A[r]*A[r,j]%3
        A[r+1:]=(A[r+1:]-A[r+1:,j,None]*A[r])%3;r+=1
    return r
def tomography():
    pts=[tuple(a) for a in vectors(4) if np.any(a) and a[np.flatnonzero(a)[0]]==1]
    norm=lambda a:tuple((a*a[np.flatnonzero(a)[0]])%3)
    sp=lambda a,b:(np.dot(a[:2],b[2:])-np.dot(a[2:],b[:2]))%3
    lines={}
    for a,b in it.combinations(map(np.array,pts),2):
        if sp(a,b):continue
        line=tuple(sorted({norm(a),norm(b),norm((a+b)%3),norm((a+2*b)%3)}))
        lines[line]=(a,b)
    assert len(pts)==len(lines)==40
    def spread(left):
        if not left:return []
        a=min(left)
        for l in lines:
            if a in l and set(l)<=left:
                tail=spread(left-set(l))
                if tail is not None:return [l]+tail
    ls=spread(set(pts));assert len(ls)==10
    w=np.exp(2j*np.pi/3);I=np.eye(3);X=np.roll(I,1,axis=0);Z=np.diag(w**np.arange(3))
    D=9;Id=np.eye(D)
    def pauli(a):
        def one(x,z):return w**(2*x*z%3)*np.linalg.matrix_power(X,int(x))@np.linalg.matrix_power(Z,int(z))
        return np.kron(one(a[0],a[2]),one(a[1],a[3]))
    Ps=[]
    for l in ls:
        a,b=lines[l];A=pauli(a);B=pauli(b);assert np.max(abs(A@B-B@A))<1e-12
        for j,k in it.product(range(3),repeat=2):
            F=sum(w**(-j*n)*np.linalg.matrix_power(A,n) for n in range(3))/3
            G=sum(w**(-k*n)*np.linalg.matrix_power(B,n) for n in range(3))/3
            R=F@G;assert abs(np.trace(R)-1)<1e-12 and np.max(abs(R@R-R))<1e-12
            Ps.append(R)
    Ps=np.array(Ps);V=Ps.reshape(90,81).T
    gram=V.conj().T@V
    assert np.max(abs(gram.reshape(10,9,10,9)[0,:,1,:]-1/9))<1e-12
    dual=Ps-Id/10 # frame inverse: P-I/(D+1)
    U=np.diag([np.exp(1j*(np.pi/7*(i%3)+2*np.pi/3*(i//3)*(i%3))) for i in range(9)])
    assert np.max(abs(U.conj().T@U-Id))<1e-12
    t1=.63;t2=.71;middles=[.12,.37,.55];eta=t1*t2*np.prod([1-t for t in middles])
    # Trace fresh system after partial swap with maximally mixed counterpart:
    # M_sigma=(1-t)sigma+t I/D. Initial memory I/D, store at t1,
    # control U, apply three fresh mixed-system interactions, retrieve at t2.
    outs=np.array([Id/D+eta*(U@r@U.conj().T-Id/D) for r in Ps])
    H=(V.conj().T@outs.reshape(90,81).T).real
    reconstructed=(dual.reshape(90,81).T@H@dual.reshape(90,81).conj())
    # Readout & preparation duals: vec output map inferred directly.
    truth=np.kron(U,U.conj())*eta+(1-eta)*np.outer(Id.ravel(),Id.ravel())/D
    err=np.max(abs(reconstructed-truth));assert err<1e-12
    sv=np.linalg.svd(H,compute_uv=False);assert np.sum(sv>1e-10)==81
    assert np.max(abs(sv[1:81]-eta))<1e-12 and abs(sv[0]-10)<1e-12
    # Replace joint swap by two parallel *local* qutrit swaps, with
    # entangling memory control. Reconstruct without assuming isotropy.
    def dep_local(R,t):
        T=R.reshape(3,3,3,3)
        R=t*R+(1-t)*np.kron(np.eye(3)/3,np.trace(T,axis1=0,axis2=2))
        T=R.reshape(3,3,3,3)
        return t*R+(1-t)*np.kron(np.trace(T,axis1=1,axis2=3),np.eye(3)/3)
    def local_chan(R):
        R=dep_local(R,t1);R=U@R@U.conj().T
        for t in middles:R=dep_local(R,1-t)
        return dep_local(R,t2)
    localouts=np.array([local_chan(r) for r in Ps])
    HL=(V.conj().T@localouts.reshape(90,81).T).real
    reconL=dual.reshape(90,81).T@HL@dual.reshape(90,81).conj()
    trueL=np.column_stack([local_chan(e.reshape(9,9)).ravel() for e in np.eye(81)])
    errL=np.max(abs(reconL-trueL));assert errL<1e-12
    sl=np.linalg.svd(HL,compute_uv=False);assert np.sum(sl>1e-10)==81
    # In computational operator basis, Choi index (input,output).
    JL=trueL.reshape(9,9,9,9).transpose(2,0,3,1).reshape(81,81)/9
    JLpt=JL.reshape(9,9,9,9).transpose(0,3,2,1).reshape(81,81)
    evL=np.linalg.eigvalsh(JLpt)
    # Test full reconstructed channel Choi, not the latent coherent interaction.
    local={'rank':81,'smallest_nonzero_singular_value':float(sl[80]),'reconstruction_max_error':float(errL),'choi_negativity':float(-evL[evL<0].sum()),'condition_number':float(sl[0]/sl[80])}
    # A stronger-control counterexample: local model need not lose NPT.
    def good(R):
        R=dep_local(R,.92);R=U@R@U.conj().T
        for t in [.05,.1,.1]:R=dep_local(R,1-t)
        return dep_local(R,.92)
    trueG=np.column_stack([good(e.reshape(9,9)).ravel() for e in np.eye(81)])
    JG=trueG.reshape(9,9,9,9).transpose(2,0,3,1).reshape(81,81)/9
    eg=np.linalg.eigvalsh(JG.reshape(9,9,9,9).transpose(0,3,2,1).reshape(81,81))
    goodneg=float(-eg[eg<0].sum());assert goodneg>0
    local['strong_control_choi_negativity']=goodneg
    # Full joint 9-dim swap in comparison protocol; local version above.
    # Output-input Choi negativity after the corrected unitary; normalized isotropic Choi.
    phi=np.eye(D).ravel()/np.sqrt(D)
    J=eta*np.outer(phi,phi)+(1-eta)*np.eye(D*D)/(D*D)
    jpt=J.reshape(D,D,D,D).transpose(0,3,2,1).reshape(D*D,D*D)
    ev=np.linalg.eigvalsh(jpt);neg=-ev[ev<0].sum()
    assert abs(neg-(D-1)/(2*D)*max(0,(D+1)*eta-1))<1e-12
    return {'parallel_local_swap_protocol':local,'choi_negativity':float(neg),'entanglement_breaking_threshold':1/(D+1),'points':40,'lines':40,'spread':[list(map(list,l)) for l in ls],'preps':90,'joint_probabilities':8100,'rank':81,'traceless_singular_value':float(eta),'identity_singular_value':float(sv[0]),'reconstruction_max_error':float(err),'nonclifford_diagonal_phase':'exp(i*pi*(i mod3)/7) times CZ','condition_number':float(sv[0]/sv[80])}
def verifier():
    A=np.array(read('coherent_stream_gauge')['emitter']['adjacency'],dtype=int)%3
    assert np.array_equal(A,A.T) and not np.any(np.diag(A))
    pats=np.array(read('emitter_compiler')['verification']['distinctPatterns'],dtype=int)
    # Some historical artifacts encode patterns as count; use last audit instead if needed.
    if pats.ndim!=2:
        pats=np.array(json.loads((P/'toe_20261215_recursive_fault_fermion_results.json').read_text())['faults']['patterns'])
    zz=vectors(5);opts={s:zz[zz.sum(axis=1)%3==s] for s in range(3)}
    minchecks={}
    for a in vectors(4):
        if not np.any(a) or a[np.flatnonzero(a)[0]]!=1:continue
        # Cross block z is constant determined by other block sums.
        x=np.zeros(20,dtype=int);weight=0
        for b in range(4):
            sl=slice(5*b,5*b+5)
            ext=0
            for c in range(4):
                if c==b:continue
                ac=A[sl,5*c:5*c+5];assert np.all(ac==ac[0,0]);ext+=ac[0,0]*a[c]
            v=opts[a[b]];z=(v@A[sl,sl].T+ext)%3
            ws=np.count_nonzero((v!=0)|(z!=0),axis=1);i=np.argmin(ws)
            x[sl]=v[i];weight+=int(ws[i])
        z=A@x%3
        assert weight==np.count_nonzero((x!=0)|(z!=0)) and np.array_equal(x.reshape(4,5).sum(axis=1)%3,a)
        minchecks[tuple(a)]=(weight,x)
    best=None;feasible=0
    for a,b in it.combinations(minchecks,2):
        if np.any((pats@a%3==0)&(pats@b%3==0)):continue
        feasible+=1;cost=minchecks[a][0]+minchecks[b][0]
        if best is None or cost<best[0]:best=(cost,a,b)
    assert best
    # Exact local basis weight minimization by weighted matroid greedy.
    local=[]
    for b in range(4):
        sl=slice(5*b,5*b+5);v=opts[0];z=v@A[sl,sl].T%3
        ws=np.count_nonzero((v!=0)|(z!=0),axis=1);basis=[]
        for i in np.argsort(ws,kind='stable'):
            if not np.any(v[i]):continue
            if rank3(basis+[v[i]])>len(basis):
                basis.append(v[i]);x=np.zeros(20,dtype=int);x[sl]=v[i];local.append(x)
            if len(basis)==4:break
        assert len(basis)==4
    extra=[minchecks[a][1] for a in best[1:]]
    C=np.array(local+extra);assert rank3(C)==18
    weights=[int(np.count_nonzero((x!=0)|(A@x%3!=0))) for x in C]
    # local syndrome is C_local (z-Ax). For single-qudit Pauli,
    # require 160 distinct nonzero patterns (distance >=3).
    singles={}
    for i in range(20):
        for x,z in it.product(range(3),repeat=2):
            if not(x or z):continue
            e=(-x*A[:,i])%3;e[i]=(e[i]+z)%3
            s=tuple(C[:16]@e%3);assert any(s) and s not in singles
            singles[s]=(i,x,z)
    # Per block, any 1/2 known erasure correctable; exact weight3 logical witness counts.
    erasures=[]
    for b in range(4):
        sl=slice(5*b,5*b+5);B=A[sl,sl]
        hist={}
        for k in [1,2,3]:
            bad=0
            for ids in it.combinations(range(5),k):
                bad_here=False
                for q in it.product([(a,c) for a,c in it.product(range(3),repeat=2) if a or c],repeat=k):
                    x=np.zeros(5,int);z=x.copy()
                    for i,(a,c) in zip(ids,q):x[i]=a;z[i]=c
                    e=(z-B@x)%3
                    # Full encoded graph has logical X sum(x) as well as logical Z constant e.
                    if np.all(e==e[0]) and (e[0] or x.sum()%3):bad_here=True;break
                bad+=int(bad_here)
            hist[k]=bad
        assert hist[1]==hist[2]==0 and hist[3]>0
        erasures.append(hist)
    return {'feasible_two_check_pairs':feasible,'optimal_two_check_total_weight':best[0],'block_sum_checks':[list(a) for a in best[1:]],'extra_checks':extra[0].tolist()+extra[1].tolist(),'check_weights':weights,'total_weight':sum(weights),'single_pauli_distinct_syndromes':len(singles),'uncorrectable_exact_supports_by_block':erasures,'check_x':C.tolist(),'cat_preparation_SUMs':sum(w-1 for w in weights),'cat_equality_SUMs':2*sum(w-1 for w in weights),'controlled_data_Paulis':sum(weights),'cat_and_verifier_qutrits_reusable_peak':2*max(weights)-1}
if __name__=='__main__':print(json.dumps({'tomography':tomography(),'verifier':verifier()},indent=2,default=lambda v:int(v)))
