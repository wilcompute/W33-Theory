"""Exact static cycle schedule: cyclotomic graph, memory, duration and orientation tests."""
import json, math
from fractions import Fraction
from pathlib import Path
from functools import lru_cache
import numpy as np
import sympy as sp
from scipy.linalg import expm

x=sp.Symbol("x")
@lru_cache(None)
def phi(d):
    return sp.Poly(sp.cyclotomic_poly(d,x),x).all_coeffs()
@lru_cache(None)
def factors(q):
    return tuple(int(p**a) for p,a in sp.factorint(q).items())
def prime_power(d):
    return d>1 and len(factors(d))==1
def rem_zero(coeff,d):
    """Integer polynomial long division by the monic cyclotomic."""
    f=list(reversed([int(a) for a in phi(d)]))
    a=list(map(int,coeff))
    for i in range(len(a)-1,len(f)-2,-1):
        z=a[i]
        if z:
            for j,c in enumerate(f):
                a[i-len(f)+1+j]-=z*c
    return not any(a)
def collapse(coeff,d):
    a=[0]*d
    for j,c in enumerate(coeff): a[j%d]+=int(c)
    return a
def mandatory(q):
    return {r for r in range(1,q) if prime_power(q//math.gcd(q,r))}
def offsets(q,b):
    return {r for r in range(1,q) if not rem_zero(collapse(b,q//math.gcd(q,r)),q//math.gcd(q,r))}
def centered(k,q):
    return k-q if 2*k>q else k
def crt_branches(q):
    fs=factors(q)
    ans=[]
    for k in range(q):
        ans.append(sum((q//m)*centered((k*pow(q//m,-1,m))%m,m) for m in fs))
    assert all((v-k)%q==0 for k,v in enumerate(ans))
    return ans
def variance(vals):
    N=len(vals); s=sum(vals)
    return sum(v*v for v in vals)/N-(s/N)**2

def exact_tests():
    rng=np.random.default_rng(64139)
    cases=[]; random_count=0; trace_count=0; det_count=0
    for q in range(2,129):
        m=mandatory(q); b=crt_branches(q)
        assert offsets(q,b)==m
        assert len(m)==sum(z-1 for z in factors(q))
        assert max(min(r,q-r) for r in m)>=q/3
        v=variance([Fraction(z,q) for z in b])
        expected=sum((1-Fraction(1,t*t))/12 for t in factors(q))
        assert v==expected
        assert Fraction(max(b)-min(b),q)==sum(1-Fraction(1,t) for t in factors(q))
        dense=[centered(k,q) for k in range(q)]
        assert variance([Fraction(z,q) for z in dense])==(1-Fraction(1,q*q))/12
        for _ in range(6):
            b2=[k+q*int(n) for k,n in enumerate(rng.integers(-3,4,q))]
            assert m<=offsets(q,b2)
            random_count+=1
        # Exact branch polynomial achieving any individually allowed zero:
        # (Phi_d(x)-Phi_d(1))/(x-1) evaluates to Phi_d(1)/(1-zeta).
        for d in (d for d in range(2,q+1) if q%d==0):
            f=sp.Poly.from_list(list(phi(d)),x)
            P=int(f.eval(1))
            quotient=(f-sp.Poly(P,x)).exquo(sp.Poly(x-1,x))
            for D in (1,2,3,5,9):
                if D%P: # algebraic norm obstruction, since P is prime here
                    assert P>1 and prime_power(d)
                    continue
                n=[0]*q
                for (i,),c in quotient.terms(): n[i]=int(c)*(D//P)
                trace=[D*k+q*n[k] for k in range(q)]
                assert rem_zero(collapse(trace,d),d)
                trace_count+=1
        # Prime-power determinant theorem, arbitrary integer branch spectra
        if prime_power(q):
            p,a=next(iter(sp.factorint(q).items()))
            for D in (1,2,3,5,9):
                values=[]
                for k in range(q):
                    values.append(math.prod(k+q*int(v) for v in rng.integers(-3,4,D)))
                assert values[0]!=values[q//int(p)]
                assert q//int(p)>0
                assert not rem_zero(values,q)
                det_count+=1
        d=q
        cases.append({"q":q,"factor_sizes":list(factors(q)),"mandatory_offsets":len(m),
                      "minimal_edges":q*len(m)//2,
                      "minimal_range":max(min(r,q-r) for r in m),
                      "dense_var_over_4pi2":str((1-Fraction(1,q*q))/12),
                      "sparse_var_over_4pi2":str(v),
                      "sparse_spread_over_2pi":str(Fraction(max(b)-min(b),q))})
    return {"q_range":[2,128],"random_integer_logs":random_count,
            "exact_allowed_trace_zero_certificates":trace_count,
            "prime_power_determinant_certificates":det_count,"cases":cases}

def fourier(q):
    j=np.arange(q)
    return np.exp(2j*np.pi*np.outer(j,j)/q)/np.sqrt(q)
def shift(q):
    return np.roll(np.eye(q),1,axis=0)
def generator(q,branch):
    F=fourier(q)
    return (F*(2*np.pi*np.asarray(branch)/q))@F.conj().T
def random_unitary(rng,n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return np.linalg.qr(a)[0]
def schedule(q,D,V,rng):
    # arbitrary G_j with prescribed monodromy V
    gs=[random_unitary(rng,D) for _ in range(q-1)]
    p=np.eye(D,dtype=complex)
    for g in gs:p=g@p
    gs.append(V@p.conj().T)
    # Q scalar within eigenspaces; V provided diagonal for test
    theta=np.angle(np.diag(V))
    Q=np.diag(np.exp(1j*theta/q))
    frames=[np.eye(D,dtype=complex)]
    for j in range(q-1): frames.append(gs[j]@frames[-1]@Q.conj().T)
    # original U = F_j S⊗Q F_j†
    frame=spare_block(frames)
    U=np.zeros((q*D,q*D),complex)
    for j,g in enumerate(gs):U[((j+1)%q)*D:((j+1)%q+1)*D,j*D:(j+1)*D]=g
    assert np.max(abs(U-frame@np.kron(shift(q),Q)@frame.conj().T))<1e-12
    groups={}
    for i,t in enumerate(theta):groups.setdefault(round(float(t),10),[]).append(i)
    blocks=[]
    F=fourier(q)
    # Random noncommuting payload logarithm branches within degenerate holonomy groups.
    for k in range(q):
        B=np.zeros((D,D),complex)
        for ids in groups.values():
            d=len(ids)
            A=random_unitary(rng,d)
            w=2*np.pi*(k/q+rng.integers(-2,3,d))-theta[ids[0]]/q
            B[np.ix_(ids,ids)]=(A*w)@A.conj().T
        blocks.append(B)
    H=frame@np.kron(F,np.eye(D))@spare_block(blocks)@np.kron(F.conj().T,np.eye(D))@frame.conj().T
    err=float(np.max(abs(expm(-1j*H)-U)))
    assert err<2e-12
    # Trace compulsory offsets per holonomy eigenspace in dressed frame.
    Hd=frame.conj().T@H@frame
    mintrace=math.inf; ntrace=0; winding=[]
    for ids in groups.values():
        # Block norm budget of the Hermitian trigonometric extension.
        vH=sum(min(r,q-r)*np.linalg.norm(Hd[np.ix_([r*D+i for i in ids],ids)],2) for r in range(1,q))
        assert 1+vH>=q-1e-10
        winding.append(float(vH))
        for r in mandatory(q):
            p=int(next(iter(sp.factorint(q//math.gcd(q,r)))))
            if len(ids)%p:
                z=abs(np.trace(Hd[np.ix_([r*D+i for i in ids],ids)]))
                assert z>1e-9
                mintrace=min(mintrace,z);ntrace+=1
    return {"q":q,"D":D,"holonomy_multiplicities":sorted(map(len,groups.values())),
            "unitary_residual":err,"forced_trace_checks":ntrace,
            "min_forced_trace":None if not ntrace else mintrace,"per_eigenspace_weighted_hop_budget":winding}

def spare_block(A):
    z=sum(len(a) for a in A);M=np.zeros((z,z),complex);i=0
    for a in A:
        n=len(a);M[i:i+n,i:i+n]=a;i+=n
    return M

def numeric_tests():
    rng=np.random.default_rng(43117);clock=[];orient=[];gates=[];approx=[]
    for q in (2,3,4,5,6,7,8,9,10,12,15,18,20,24,30,36,60):
        b=crt_branches(q); H=generator(q,b); S=shift(q)
        err=float(np.max(abs(expm(-1j*H)-S)))
        assert err<2e-12
        off={r for r in range(1,q) if abs(H[r,0])>1e-10}
        assert off==mandatory(q)
        ev=np.linalg.eigvalsh(H)
        var=np.vdot(H[:,0],H[:,0]).real-H[0,0].real**2
        target=4*np.pi**2*float(variance([Fraction(z,q) for z in b]))
        assert abs(var-target)<1e-10
        vH=sum(min(r,q-r)*abs(H[r,0]) for r in range(1,q))
        assert 1+vH>=q-1e-10
        clock.append({"q":q,"edges":q*len(off)//2,"step_residual":err,"variance":float(var),"spectral_diameter":float(ev[-1]-ev[0]),"weighted_hop_budget":float(vH)})
        for alpha in (0.,.25,.75,.95):
            e=float(np.linalg.norm(expm(-1j*alpha*H)-S,2))
            # Exact norm of I-S at zero scale for an even cycle; avoid arcsin endpoint rounding.
            if alpha==0 and q%2==0: e=2.0
            lower=q*(1-2/np.pi*np.arcsin(min(1.,e/2)))
            assert 1+alpha*vH>=lower-1e-9
            approx.append({"q":q,"scale":alpha,"sample_error":e,"lower_budget":float(lower),"actual_budget":float(1+alpha*vH)})
        if q>=3:
            # Time reversal is branch swap + conjugation.
            HD=spare_block([H,H.conj()])
            T=np.kron(np.array([[0,1],[1,0]]),np.eye(q))
            t_err=float(np.max(abs(T@HD.conj()@T-HD)))
            assert t_err<1e-12
            # Pick a T-real orientation basis, in which HD becomes real symmetric.
            E=np.kron(np.array([[1,1j],[1,-1j]])/np.sqrt(2),np.eye(q))
            R=E.conj().T@HD@E
            rr=float(np.max(abs(R.imag)))
            assert rr<1e-12
            U=expm(-1j*HD)
            rev=float(np.max(abs(U-spare_block([S,S.T]))))
            assert rev<2e-12
            # Time reverse each clockwise basis state; orthogonal at same location,
            # and their next destinations are disjoint.
            overlap=max(abs(np.vdot(np.eye(2*q)[:,j],T@np.eye(2*q)[:,j].conj()))for j in range(q))
            assert overlap==0
            orient.append({"q":q,"time_reversal_residual":t_err,"real_basis_residual":rr,"counterpropagating_residual":rev})
    for q in (3,4,5,6,9,12):
        for phases in ([0.,.7,1.4],[.3,.3,.3],[.3,.3,1.4],[0.,.8,.8,1.5,1.5,1.5]):
            gates.append(schedule(q,len(phases),np.diag(np.exp(1j*np.array(phases))),rng))
    return {"clock":clock,"orientation":orient,"scheduled_gates":gates,"approximate_winding_controls":approx}

if __name__=="__main__":
    out={"exact":exact_tests(),"numerical":numeric_tests()}
    Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+"\n")
    print("cyclic exact counts", {k:v for k,v in out["exact"].items() if k!="cases"})
    print("max step",max(r["step_residual"] for r in out["numerical"]["clock"]),"max schedule",max(r["unitary_residual"] for r in out["numerical"]["scheduled_gates"]))
