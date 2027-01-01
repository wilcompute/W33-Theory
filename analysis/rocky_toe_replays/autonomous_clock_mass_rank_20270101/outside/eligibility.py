"""Autonomous equality selector, schedule-record tradeoff and syndrome swap."""
import itertools as it, math,json
from pathlib import Path
import numpy as np
rng=np.random.default_rng(307)
def fidelity(K):
    d=K[0].shape[0];return sum(abs(np.trace(k))**2 for k in K)/d**2
def probabilities(groups):
    return np.array([sum((abs(k)**2).sum(axis=0) for k in group) for group in groups])
def bound(p):
    d=p.shape[1];return float(np.sum(np.sum(np.sqrt(np.maximum(p,0)),axis=1)**2)/d**2)
def sr(A):
    vals,v=np.linalg.eigh((A+A.conj().T)/2)
    return (v*np.sqrt(np.maximum(vals,0)))@v.conj().T
def corrected_groups(K,d):
    # random outcome-dependent recovery unitary; probabilities unchanged.
    out=[]
    for group in K:
        V,_=np.linalg.qr(rng.standard_normal((d,d))+1j*rng.standard_normal((d,d)))
        out.append([V@k for k in group])
    return out
def random_instruments():
    results=[]
    for d in (2,3,4,7):
      for y,a in ((2,1),(d,1),(d,3),(2*d,2)):
        largest=0.;sat=0.
        for _ in range(30):
            G=rng.standard_normal((y*a*d,d))+1j*rng.standard_normal((y*a*d,d))
            V,_=np.linalg.qr(G)
            K=[[V[(r*a+b)*d:(r*a+b+1)*d] for b in range(a)] for r in range(y)]
            p=probabilities(K);F=fidelity([k for g in K for k in g]);B=bound(p)
            Fc=fidelity([k for g in corrected_groups(K,d) for k in g])
            assert np.max(abs(p.sum(axis=0)-1))<1e-12
            assert F<=B+1e-12 and Fc<=B+1e-12
            largest=max(largest,F-B,Fc-B)
            sat=max(sat,abs(fidelity([np.diag(np.sqrt(row)) for row in p])-B))
        results.append({"d":d,"outcomes":y,"environment_kraus":a,"trials":30,"max_violation":largest,"saturating_error":sat})
    return results
def equality(d,theta):
    # exact static equality Hamiltonian diagonal spectrum 0 or 1.
    h=np.diag([int(i==j) for i in range(d) for j in range(d)])
    U=np.diag(np.exp(1j*theta*np.diag(h)))
    P=np.ones(d)/np.sqrt(d)
    # conditional pointer matrix computed from full physical U
    V=np.stack([(U@np.kron(np.eye(d)[:,i],P)).reshape(d,d)[i] for i in range(d)],axis=1)
    Gram=V.conj().T@V;gamma=(d-2+2*np.cos(theta))/d
    err=float(np.max(abs(Gram-((1-gamma)*np.eye(d)+gamma*np.ones((d,d))))))
    assert err<1e-13
    # SVD polar gives orthonormal readout even at rank drop
    L,s,R=np.linalg.svd(V);Q=L@R
    amp=Q.conj().T@V;want=sr(Gram)
    assert np.max(abs(amp-want))<5e-8 # roots of tiny numerical zero modes
    p=abs(amp)**2;s=float(np.trace(p)/d)
    K=[np.diag(row) for row in amp];F=fidelity(K)
    sym=(math.sqrt(s)+math.sqrt(max(0,(d-1)*(1-s))))**2/d
    assert F<=sym+1e-12
    if gamma>=-1e-12:assert abs(F-sym)<5e-8,(d,theta,F,sym,s)
    assert abs(F-(1+(d-1)*gamma)/d)<1e-12
    return {"d":d,"theta":theta,"pointer_overlap":gamma,"correct_guess":s,"logical_entanglement_fidelity":F,"optimal_bound_at_guess":sym,"confusion":p.tolist(),"gram_residual":err}
def symmetry_and_oracle():
    rows=[]
    for d in (2,3,4,5,7,9):
        # explicit arbitrary (possibly entangled) pointer probes, bound from average real overlap
        minavg=10.
        theta0=math.acos(max(-1,1-d/2))
        for _ in range(100):
            v=rng.standard_normal((d,3))+1j*rng.standard_normal((d,3));v/=np.linalg.norm(v)
            probs=(abs(v)**2).sum(axis=1);theta=float(rng.uniform(0,2*np.pi))
            conditional=[]
            for i in range(d):
                w=v.copy();w[i]*=np.exp(1j*theta);conditional.append(w.ravel())
            W=np.array(conditional).T;G=W.conj().T@W
            check=1+(np.exp(-1j*theta)-1)*probs[:,None]+(np.exp(1j*theta)-1)*probs[None,:]
            np.fill_diagonal(check,1)
            assert np.max(abs(G-check))<1e-13
            avg=float((G.real.sum()-d)/(d*(d-1)))
            assert abs(avg-(d-2+2*np.cos(theta))/d)<1e-13
            minavg=min(minavg,avg)
        test=equality(d,theta0);rows.append({"d":d,"min_average_real_overlap":1-4/d,"sample_min":minavg,"best_orthogonality_angle":theta0,"exact_perfect_possible":d<=4,"endpoint_guess":test["correct_guess"]})
        if d<=4:assert abs(test["correct_guess"]-1)<1e-13
        else:assert test["correct_guess"]<1
    return rows
def schedule_repeated():
    rows=[]
    for d in (2,3,5):
      for p in (1/d,.6,.8,.95,1):
        p=max(p,1/d);w=(1-p)/(d-1);P=np.full((d,d),w);np.fill_diagonal(P,p)
        B=2*math.sqrt(p*w)+(d-2)*w
        for n in (1,2,3,5):
            probs=np.array([np.prod(P[list(y),:],axis=0) for y in it.product(range(d),repeat=n)])
            F=bound(probs);want=(1+(d-1)*B**n)/d
            assert abs(F-want)<1e-13
            rows.append({"d":d,"success":p,"events":n,"pair_affinity":B,"fidelity":F})
    return rows
def syndrome():
    q=3;w=np.exp(2j*np.pi/q);X=np.roll(np.eye(q),1,axis=0);Z=np.diag(w**np.arange(q))
    S=np.kron(np.kron(Z,Z),Z);T=np.kron(np.kron(X,np.eye(q)),np.eye(q));I=np.eye(27)
    P=[sum(w**(-s*r)*np.linalg.matrix_power(S,r) for r in range(q))/q for s in range(q)]
    # full space syndrome pointer SWAP, Q_s on three physical qutrits
    H=np.zeros((81,81),complex)
    for s,t in it.product(range(q),repeat=2):
        E=np.zeros((q,q));E[s,t]=1
        H+=np.kron(np.linalg.matrix_power(T,(t-s)%q)@P[s],E)
    e1=float(np.max(abs(H-H.conj().T)));e2=float(np.max(abs(H@H-np.eye(81))))
    assert max(e1,e2)<1e-13
    U=-1j*H # evolution at Jt=π/2 for involution
    V=np.zeros((27,q),complex)
    for i,j in it.product(range(q),repeat=2):
        V[j*q*q+((j+i)%q)*q+(j+2*i)%q,i]=1/np.sqrt(q)
    assert np.max(abs(P[0]@V-V))<1e-13
    checks=[]
    for s in range(q):
        D=np.linalg.matrix_power(T,s)@V;L=np.kron(D,np.eye(q)[:,0:1]);O=-1j*np.kron(V,np.eye(q)[:,s:s+1])
        err=float(np.max(abs(U@L-O)));assert err<1e-13
        # entangled logical reference (matrix intertwiner implies all, verify direct)
        ref=L@np.eye(q)/np.sqrt(q);out=U@ref
        F=float(abs(np.vdot(out,O/np.sqrt(q)))**2)
        assert abs(F-1)<1e-13
        checks.append({"syndrome":s,"intertwining_error":err,"reference_fidelity":F})
    # coherent superposition of syndrome errors: corrected state factors with record
    a=rng.standard_normal(q)+1j*rng.standard_normal(q);a/=np.linalg.norm(a)
    D=sum(a[s]*np.linalg.matrix_power(T,s)@V for s in range(q))
    err=float(np.max(abs(U@np.kron(D,np.eye(q)[:,0:1])+1j*np.kron(V,a[:,None]))))
    assert err<1e-13
    # contrasting logical label extraction from the exact same equality phase
    logical=equality(q,2*np.pi/3)
    return {"hamiltonian_dimension":81,"hermitian_error":e1,"involution_error":e2,"logical_checks":checks,"coherent_error_superposition":err,"logical_readout_fidelity":logical["logical_entanglement_fidelity"]}
def main():
    data={"random_instruments":random_instruments(),"pulse": [equality(d,t) for d in (2,3,4,5,7,9) for t in (0.,.2,.6,1.2,2*np.pi/3,np.pi)],"oracle":symmetry_and_oracle(),"record_repetition":schedule_repeated(),"syndrome":syndrome()}
    Path(__file__).with_suffix(".json").write_text(json.dumps(data,indent=2)+"\n")
    for r in data["oracle"]:print(r)
    print(data["syndrome"])
    print("PASS eligibility instrument, physical phase pulse, query obstruction, repeated records, syndrome correction")
if __name__=="__main__":main()
