"""Sharp finite-mode support polynomial for dephased occupation communication."""
import itertools as it
import math
import random
import json
from fractions import Fraction
import numpy as np

def support_family(n, maximal):
    return {s for s in range(1 << n) if any(s & ~m == 0 for m in maximal)}

def theorem(ds, ms, family, survival=None):
    c = [min(m*m,d*d-1) for d,m in zip(ds,ms)]
    D2 = math.prod(d*d for d in ds)
    return sum(Fraction(math.prod(c[i] for i in range(len(ds)) if s >> i & 1),D2)
               * (1 if survival is None else survival(s)) for s in family)

def count(ds, ms, family, available):
    c = [min(m*m,d*d-1) for d,m in zip(ds,ms)]
    good = total = 0
    for word in it.product(*(range(d*d) for d in ds)):
        total += 1
        mask = sum((w != 0)<<i for i,w in enumerate(word))
        if mask in family and mask & ~available == 0 and all(w<=v for w,v in zip(word,c)):
            good += 1
    return Fraction(good,total), total

def dense_basis(m):
    phi=np.eye(m,dtype=complex)/np.sqrt(m)
    v=[]
    for a,b in it.product(range(m),repeat=2):
        W=np.roll(np.diag(np.exp(2j*np.pi*b*np.arange(m)/m)),a,axis=0)
        v.append((W@phi).ravel())
    V=np.array(v)
    return np.max(np.abs(V@V.conj().T-np.eye(m*m)))

def iso(rng,n,k):
    z=rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))
    return np.linalg.qr(z)[0]

def random_tests(ntrial=96):
    rng=np.random.default_rng(186117)
    # Fresh Bell pair inputs R1,R2. Sender's auxiliary dimension 4;
    # receivers have one auxiliary qubit each. Occupancy family {},{1},{2}.
    # Arm 1 has a one-dimensional occupied sector, arm 2 two-dimensional.
    # Total message dimension 1+1+2=4; discarded environment dimension 4.
    max_ns=0.; max_f=0.; max_dom=0.; max_proof=0.; trials=0
    for _ in range(ntrial):
        res=rng.normal(size=(4,2,2))+1j*rng.normal(size=(4,2,2))
        res/=np.linalg.norm(res)
        phi=np.eye(2)/np.sqrt(2)
        psi=np.einsum('ai,bj,cuv->abijcuv',phi,phi,res).reshape(4,16,4)
        E=iso(rng,16,16).reshape(4,4,16)
        out=np.einsum('rsb,mes->rbme',psi,E)
        flat=out.reshape(16,16)
        marginal=flat@flat.conj().T
        rB=res.reshape(4,4).T
        max_ns=max(max_ns,float(np.max(np.abs(marginal-np.kron(np.eye(4)/4,rB@rB.conj().T)))))
        local=[{},{}]
        for i,m in [(0,1),(1,2)]:
            for occupied in (0,1):
                dim=m if occupied else 1
                local[i][occupied]=iso(rng,4*dim,2*dim).reshape(2,2*dim,2,dim)
        F=0.; bound=0.
        for s,sl in [(0,slice(0,1)),(1,slice(1,2)),(2,slice(2,4))]:
            ma=1; mb=2 if s==2 else 1
            v=out[:,:,sl,:].reshape(2,2,2,2,ma,mb,4)
            V1,V2=local[0][int(s==1)],local[1][int(s==2)]
            final=np.einsum('abijxyh,puix,qvjy->abpquvh',v,V1,V2,optimize=True)
            F+=np.sum(np.abs(np.einsum('ababuvh->uvh',final)/2)**2)
            # Vacuum counterfactual tests all arms if neither occupied,
            # only unaffected arms if saturated arm 2 occupied.
            # Arm 1 is retained in the test, including its distinct occupied decoder.
            if s==2:
                v2=np.einsum('abijxyh,puix->abpuyjh',v,V1,optimize=True)
                # Direct projected amplitude on R1 and output 1 only.
                bound+=np.sum(np.abs(np.einsum('abauyjh->buyjh',v2)/np.sqrt(2))**2)
            else:
                bound+=np.sum(np.abs(np.einsum('ababuvh->uvh',final)/2)**2)
            if s==2:
                w=v.transpose(5,0,1,2,3,4,6).reshape(2*16,4)
                rho=w@w.conj().T
                tr=np.trace(rho.reshape(2,16,2,16),axis1=0,axis2=2)
                mine=np.linalg.eigvalsh(2*np.kron(np.eye(2),tr)-rho).min()
                max_dom=max(max_dom,float(max(0,-mine)))
        max_f=max(max_f,float(F))
        max_proof=max(max_proof,float(max(0,F-bound,bound-5/16)))
        assert F<=bound+1e-11 and bound<=5/16+1e-11
        trials+=1
    assert max_ns<1e-12 and max_dom<1e-12
    return dict(random_quantum_trials=trials,max_no_signaling_residual=max_ns,
                max_operator_domination_violation=max_dom,max_fidelity=max_f,max_bound_violation=max_proof)

def limited_random_tests(ntrial=64):
    rng=np.random.default_rng(82715)
    max_dom=max_f=max_replacement=0.
    for _ in range(ntrial):
        res=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        res/=np.linalg.norm(res)
        psi=np.einsum('ai,cb->aicb',np.eye(3)/np.sqrt(3),res).reshape(3,6,2)
        E=iso(rng,6,6).reshape(3,2,6)
        out=np.einsum('rsb,mes->rbme',psi,E)
        F=0.; replacement=0.
        for sl,m in [(slice(0,1),1),(slice(1,3),2)]:
            v=out[:,:,sl,:]
            D=iso(rng,6*m,2*m).reshape(3,2*m,2,m)
            y=np.einsum('rbmh,oubm->rouh',v,D,optimize=True)
            actual=float(np.sum(np.abs(np.einsum('rruh->uh',y)/np.sqrt(3))**2))
            F+=actual
            z=v.transpose(2,0,1,3).reshape(m*6,2)
            rho=z@z.conj().T
            red=np.trace(rho.reshape(m,6,m,6),axis1=0,axis2=2)
            upper=m*np.kron(np.eye(m),red)
            mine=np.linalg.eigvalsh(upper-rho).min()
            max_dom=max(max_dom,float(max(0,-mine)))
            # Bell pullback on message, reference, reservoir.
            # Compute the replaced-state expectation from a PSD eigendecomposition.
            vals,vecs=np.linalg.eigh(np.kron(np.eye(m)/m,red))
            repl=0.
            for val,vec in zip(vals,vecs.T):
                if val<1e-14: continue
                vf=vec.reshape(m,3,2).transpose(1,2,0)
                yf=np.einsum('rbm,oubm->rou',vf,D,optimize=True)
                repl+=val*np.sum(np.abs(np.einsum('rru->u',yf)/np.sqrt(3))**2)
            max_replacement=max(max_replacement,float(max(0,actual-m*m*repl)))
            replacement+=m*m*repl
        max_f=max(max_f,F)
        assert F<=replacement+1e-12 and replacement<=5/9+1e-12
    assert max_replacement<1e-12 and max_dom<1e-12
    return dict(limited_quantum_trials=ntrial,max_limited_fidelity=max_f,
                max_limited_operator_violation=max_dom,max_replacement_violation=max_replacement)

def qbinom(n,j,q):
    if j<0 or j>n: return Fraction(0)
    z=Fraction(1)
    for i in range(1,j+1):
        z*= (1-q**(n-i+1))/(1-q**i)
    return z

def pascal_checks():
    checks=0
    for n in range(1,13):
        for q in (Fraction(1,2),Fraction(2,3),Fraction(3,4)):
            for j in range(n+1):
                full=Fraction(0); excl=Fraction(0)
                for S in it.combinations(range(n),j):
                    v=q**sum(S); full+=v
                    if all(b-a>1 for a,b in zip(S,S[1:])): excl+=v
                assert full==q**(j*(j-1)//2)*qbinom(n,j,q)
                assert excl==q**(j*(j-1))*qbinom(n-j+1,j,q)
                checks+=2
    return checks

def main():
    ncase=0; words=0; rng=random.Random(6351)
    for _ in range(48):
        n=rng.randrange(2,6)
        ds=[rng.randrange(2,4) for i in range(n)]
        ms=[rng.randrange(1,5) for i in range(n)]
        F=support_family(n,[rng.randrange(1<<n) for j in range(rng.randrange(1,6))])
        # Correlated input-independent availability distribution.
        As=[rng.randrange(1<<n) for j in range(4)]
        p=[1,2,3,4]; Z=sum(p)
        survive=lambda s:sum(Fraction(w,Z) for a,w in zip(As,p) if s & ~a == 0)
        obs=0
        for a,w in zip(As,p):
            g,total=count(ds,ms,F,a); words+=total
            obs += Fraction(w,Z)*g
        assert obs==theorem(ds,ms,F,survive)
        ncase+=1
    # Conflict graph = path, each arm M=2 and target d=3.
    # Polynomial partition function obeys the weighted Fibonacci recurrence.
    seq=[1,5]; path_checks=0
    for n in range(2,17):
        seq.append(seq[-1]+4*seq[-2])
    for n in range(1,17):
        allowed={s for s in range(1<<n) if not s & (s<<1)}
        num=theorem([3]*n,[2]*n,allowed)*9**n
        assert num==seq[n]
        path_checks+=1
    # Partition matroid: two groups of three competing receivers,
    # at most one occupied in each. This is not a uniform total count.
    F={s for s in range(1<<6) if (s&7).bit_count()<=1 and (s>>3).bit_count()<=1}
    part=theorem([3]*6,[2]*6,F)
    assert part==Fraction(13**2,9**6)
    rows=[]
    for m1,m2 in [(1,1),(1,2),(2,2),(2,3),(3,3)]:
        f=theorem([3,3],[m1,m2],{0,1,2})
        rows.append(dict(modes=[m1,m2],sharp=str(f),decimal=float(f)))
    r=dict(exact_family_loss_cases=ncase,enumerated_correction_words=words,
           dense_coding_orthogonality_residual=float(max(dense_basis(m) for m in range(1,9))),
           path_checks=path_checks,weighted_fibonacci_partition=seq,
           path16_fidelity=str(Fraction(seq[16],9**16)),
           partition_matroid_fidelity=str(part),two_qutrit_one_carrier=rows)
    r.update(random_tests())
    r.update(limited_random_tests())
    r['exact_q_pascal_checks']=pascal_checks()
    print(json.dumps(r,indent=2))
if __name__=='__main__':
    main()
