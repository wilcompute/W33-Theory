"""Sharp joint classical/quantum memory witness at a temporal causal cut.

Run: python temporalwitness.py
Output: deterministic JSON on stdout; NumPy/SciPy only.
"""
from fractions import Fraction
from itertools import product
import json
import numpy as np

def cap(D,q,K,C):
    return min(Fraction(1),Fraction(q,D),
               Fraction(C*q*min(q,D),K*D*D))

def score(D,K,C,enc,dec):
    # E[alpha][a]: list of q x D Kraus operators.
    # B[a][alpha]: list of D x q Kraus operators.
    return sum(abs(np.trace(b @ a))**2 for x in range(K)
               for m in range(C) for a in enc[x][m]
               for b in dec[m][x])/(K*D*D)

def check_tp(instrument,n):
    operators=[A for branch in instrument for A in branch]
    t=sum((A.conj().T@A for A in operators),np.zeros((n,n),complex))
    assert np.max(abs(t-np.eye(n)))<2e-12

def basis_matrix(n,m,i,j):
    v=np.zeros((n,m),complex);v[i,j]=1;return v

def optimal_protocol(D,q,K,C):
    assert D%q==0 or q%D==0
    E=[[[] for _ in range(C)] for _ in range(K)]
    B=[[[] for _ in range(K)] for _ in range(C)]
    if q<=D:
        slots=[(x,b) for x in range(K) for b in range(D//q)]
        used=[set() for _ in range(K)]
        for m,(x,b) in enumerate(slots[:C]):
            A=np.zeros((q,D),complex)
            A[:,b*q:(b+1)*q]=np.eye(q)
            E[x][m].append(A);B[m][x].append(A.conj().T)
            used[x].update(range(b*q,(b+1)*q))
        for m in range(min(C,len(slots)),C):
            T=np.zeros((D,q),complex);T[:q]=np.eye(q)
            B[m][0].append(T)
        # Nonassigned components enter a branch as measured, discarded levels.
        for x in range(K):
            for j in range(D):
                if j not in used[x]:
                    E[x][0].append(basis_matrix(q,D,0,j))
    else:
        slots=[(m,b) for m in range(C) for b in range(q//D)]
        occupied=[set() for _ in range(C)]
        for x,(m,b) in enumerate(slots[:K]):
            A=np.zeros((q,D),complex)
            A[b*D:(b+1)*D,:]=np.eye(D)
            E[x][m].append(A);B[m][x].append(A.conj().T)
            occupied[m].update(range(b*D,(b+1)*D))
        for x in range(min(K,len(slots)),K):
            E[x][0]+=[basis_matrix(q,D,0,j) for j in range(D)]
        for m in range(C):
            for z in range(q):
                if z not in occupied[m]:
                    B[m][0].append(basis_matrix(D,q,0,z))
    for a in E:check_tp(a,D)
    for b in B:check_tp(b,q)
    return score(D,K,C,E,B)

def random_instrument(rng, n, m, outcomes, multiplicity):
    z=rng.normal(size=(outcomes*m*multiplicity,n))+1j*rng.normal(size=(outcomes*m*multiplicity,n))
    isom=np.linalg.qr(z)[0]
    assert isom.shape[1]==n
    A=isom.reshape(outcomes,multiplicity,m,n)
    inst=[list(A[i]) for i in range(outcomes)]
    check_tp(inst,n)
    return inst

def choi_fidelity(K,D):
    return sum(abs(np.trace(a))**2 for a in K)/D**2

def operator_transfer(U, first=True):
    """Independent maximally mixed qutrit; desired output is other port."""
    d=3
    U=U.reshape(d,d,d,d)  # out1,out2,in1,in2
    if first:
        # Input A at in1, blank M at in2, output desired M, A discarded
        return [U[a,:,:,m]/np.sqrt(d) for a,m in product(range(d), repeat=2)]
    # input M at in2, blank B at in1, desired B at out1, M discarded
    return [U[:,m,b,:]/np.sqrt(d) for m,b in product(range(d), repeat=2)]

def depol_kraus(lam,d):
    return [np.sqrt(lam)*np.eye(d)]+[
        np.sqrt((1-lam)/d)*basis_matrix(d,d,i,j) for i,j in product(range(d),repeat=2)]

def compose(B,A):
    return [b@a for b in B for a in A]

def erase_and_recover(site):
    """Physical ternary 3-share encoding and two-survivor permutation decoder."""
    d=3
    V=np.zeros((d,d,d,d),complex)
    for j,a in product(range(d),repeat=2): V[a,(a+j)%d,(a+2*j)%d,j]=1/np.sqrt(d)
    keep=[i for i in range(3) if i!=site]; h,k=keep
    # Decoder uses two surviving values to recover j and the lost value z.
    R=np.zeros((d,d,d,d),complex)
    for x,y in product(range(d),repeat=2):
        j=((y-x)*pow(k-h,-1,d))%d; a=(x-h*j)%d; z=(a+site*j)%d
        R[j,z,x,y]=1
    R=R.reshape(9,9)
    K=[]
    for lost in range(d):
        A=np.take(V,lost,axis=site).reshape(9,3)
        RA=(R@A).reshape(3,3,3)
        K.extend(RA[:,g,:] for g in range(3))
    check_tp([K],d)
    return K

def pauli_local_readout(K):
    # Joint Bell test by independent local Weyl eigenvalue measurements.
    d=3;om=np.exp(2j*np.pi/3)
    X=np.roll(np.eye(d),1,axis=0);Z=np.diag(om**np.arange(d));I=np.eye(d)
    phi=np.eye(d).reshape(-1)/np.sqrt(d)
    J=sum(np.outer(v,v.conj()) for v in [(np.kron(I,k)@phi) for k in K])
    pd=np.zeros(3); projector_sum=np.zeros((9,9),complex)
    for a,b in product(range(3),repeat=2):
        W=np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)
        V=np.kron(W,W.conj())
        projector_sum+=V/9
        for k in range(3):
            P=(np.eye(9)+om**(-k)*V+om**(-2*k)*(V@V))/3
            # This spectral projector equals grouping local outcomes by sum.
            p=float(np.trace(P@J).real)
            assert p>=-1e-12
            pd[k]+=p/9
    assert np.max(abs(projector_sum-np.outer(phi,phi.conj())))<1e-12
    both=np.array([sum(pd[i]*pd[(k-i)%3] for i in range(3)) for k in range(3)])
    value=both[0]-(both[1]+both[2])/2
    assert abs(value-choi_fidelity(K,d)**2)<1e-12
    return dict(probabilities=both.tolist(),joint_score=value,
                settings=81,score_min=-.5,score_max=1.)

def main():
    rng=np.random.default_rng(20270101)
    count=0; maxres=0.; caps=[]
    # Integer exact predictions across all powers of 3, arbitrary tested K,C.
    for D,q,K,C in product((1,3,9,27),(1,3,9),(1,2,3,5),(1,2,3,5,9,12)):
        expected=float(cap(D,q,K,C));got=optimal_protocol(D,q,K,C)
        assert abs(got-expected)<1e-12,(D,q,K,C,got,expected)
        maxres=max(maxres,abs(got-expected));count+=1
        if D==9 and q==3 and K==3:caps.append([C,str(cap(D,q,K,C)),got])
    # General non-divisible dimensions too: random channels obey the converse.
    tests=0; largest_fraction=0
    for D,q,K,C in product((2,3,5),(1,2,4),(1,2,3),(1,3)):
        for _ in range(4):
            E=[random_instrument(rng,D,q,C,max(2,(D+C*q-1)//(C*q))) for x in range(K)]
            B=[random_instrument(rng,q,D,K,max(2,(q+K*D-1)//(K*D))) for a in range(C)]
            got=score(D,K,C,E,B); expected=float(cap(D,q,K,C))
            assert got<=expected+1e-12
            largest_fraction=max(largest_fraction,got/expected);tests+=1
    d=3;omega=np.exp(2j*np.pi/3)
    S=np.zeros((9,9))
    for i,j in product(range(3),repeat=2):S[j*3+i,i*3+j]=1
    U=(np.eye(9)+S)/2+omega*(np.eye(9)-S)/2
    assert np.max(abs(U@U@U-np.eye(9)))<1e-12
    write=operator_transfer(U,True);read=operator_transfer(U@U,False)
    check_tp([write],3);check_tp([read],3)
    # Verify the transfer and inverse retrieval exact depolarizing contraction.
    channel=compose(read,write)
    eta=Fraction(9,16); f=Fraction(11,18); joint=f*f
    assert abs(choi_fidelity(channel,3)-float(f))<1e-12
    for i,j in product(range(3),repeat=2):
        A=basis_matrix(3,3,i,j)
        out=sum(k@A@k.conj().T for k in channel)
        ref=float(eta)*A+(1-float(eta))*np.trace(A)*np.eye(3)/3
        assert np.max(abs(out-ref))<1e-12
    # Physical code recovery after losing any one share of each of the two
    # memories. The recovered logical channel is checked independently.
    recoveries=[erase_and_recover(i) for i in range(3)]
    losses=[]; max_kl=0.
    for R in recoveries:
        for i,j in product(range(3),repeat=2):
            A=basis_matrix(3,3,i,j)
            err=np.max(abs(sum(k@A@k.conj().T for k in R)-A))
            max_kl=max(max_kl,err)
            assert err<1e-12
    # Kraus traces factor exactly across the two independent memory ports.
    single=[]
    for R in recoveries:
        single.append(choi_fidelity(compose(read,compose(R,write)),3))
    for s,t in product(range(3),repeat=2):
        value=single[s]*single[t]
        assert abs(value-float(joint))<1e-12
        losses.append([s,t,value])
    assert joint>Fraction(1,3)
    # Calibrated isotropic per-port contraction lambda during gap:
    # F_joint=[(1+8(9/16)lambda)/9]^2.
    lam_min=Fraction(2,9)*(3*np.sqrt(3)-1)
    dep=[]
    for lam in (0.,.5,.9,.95,1.):
        K=compose(read,compose(depol_kraus(lam,3),write))
        got=choi_fidelity(K,3)**2
        theory=((1+4.5*lam)/9)**2
        assert abs(got-theory)<1e-12
        dep.append([lam,got])
    # Conservative Hoeffding independent-trial target, no accepted-event filtering.
    delta=float(joint-Fraction(1,3))
    trials=int(np.ceil(np.log(1/.01)/(2*delta*delta)))
    local=pauli_local_readout(channel)
    local["hoeffding_trials_99pct_at_predicted_mean"]=int(np.ceil(2.25*np.log(1/.01)/(2*delta*delta)))
    return dict(local_Weyl_test=local,sharp_constructive_protocols=count,max_score_residual=maxres,
        random_general_dimension_protocols=tests,max_random_fraction_of_bound=largest_fraction,
        D9q3K3_caps=caps,one_port_fidelity=str(f),two_port_joint_score=str(joint),
        coherent_qutrit_only_cap=str(Fraction(1,3)),
        one_share_loss_cases=losses,max_recovery_residual=max_kl,
        depolarization_cases=dep,min_lambda_to_reject_q3=float(lam_min),
        minimum_full_trial_acceptance_if_loss_independent=float(Fraction(1,3)/joint),
        predicted_margin=delta,hoeffding_trials_99pct_at_predicted_mean=trials)
if __name__=='__main__':print(json.dumps(main(),indent=2))
