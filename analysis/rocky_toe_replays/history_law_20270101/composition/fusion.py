"""Shared complex frame fusion of independently realified states; NumPy only."""
from pathlib import Path
from itertools import product
from fractions import Fraction
import math,json
import numpy as np
RNG=np.random.default_rng(44821)
V=np.array([[1,1],[-1j,1j]])/np.sqrt(2) # J eigenvectors +i,-i
J=np.array([[0,-1],[1,0]])
I=np.eye(2)
def kron(xs):
    a=np.ones((1,1))
    for x in xs:a=np.kron(a,x)
    return a
def realify(rho):
    return (np.kron(I,rho.real)+np.kron(J,rho.imag))/2
def trans_kraus(d):
    out=[]
    for i in range(d):
        for j in range(i,d):
            A=np.zeros((d,d))
            if i==j:A[i,i]=np.sqrt(2/(d+1))
            else:A[i,j]=A[j,i]=1/np.sqrt(d+1)
            out.append(A)
    return out
def transpose_channel(X):return (np.trace(X)*np.eye(len(X))+X.T)/(len(X)+1)
def pure(d):
    x=RNG.normal(size=d)+1j*RNG.normal(size=d);x/=np.linalg.norm(x)
    return np.outer(x,x.conj())
def fin(dims,bits,o):
    a=Fraction(1)
    for d,b in zip(dims,bits):
        if b!=o:a*=Fraction(2,d+1)
    return a
def orient(dims,bits):
    a,b=fin(dims,bits,0),fin(dims,bits,1)
    return (0 if a>b else 1) if a!=b else bits[0]
def score_table(dims):
    ss=[max(fin(dims,s,0),fin(dims,s,1)) for s in product(range(2),repeat=len(dims))]
    return sorted(ss,reverse=True)
def frontier(dims,p):
    scores=score_table(dims);M=len(scores);x=p*M
    n=int(x);y=sum(scores[:n],Fraction(0))
    if n<M:y+=(x-n)*scores[n]
    return y/M
def chan(dims,exact=False):
    """Real Kraus construction from complex-conjugate sector pair blocks."""
    k=len(dims);M=2**k;D=math.prod(dims)
    Pin=np.kron(kron([V]*k),np.eye(D));Pout=np.kron(V,np.eye(D))
    Ks=[];counts=[]
    for s in product(range(2),repeat=k):
        if s[0]!=0:continue # one representative per conjugate pair
        if exact and any(s):continue
        sc=tuple(1-b for b in s);o=orient(dims,s)
        i=sum(b*2**(k-1-j) for j,b in enumerate(s));ic=M-1-i
        factors=[trans_kraus(d) if b!=o else [np.eye(d)] for d,b in zip(dims,s)]
        count=0
        for a in product(*factors):
            K=kron(a);L=np.zeros((2*D,M*D),complex)
            L[o*D:(o+1)*D,i*D:(i+1)*D]=K
            L[(1-o)*D:(2-o)*D,ic*D:(ic+1)*D]=K.conj()
            Q=Pout@L@Pin.conj().T
            assert np.max(abs(Q.imag))<1e-12
            Ks.append(Q.real);count+=1
        counts.append(dict(bits=s,output_sign=o,kraus_count=count))
    gram=sum(K.T@K for K in Ks)
    if not exact:assert np.max(abs(gram-np.eye(M*D)))<1e-11
    return Ks,Pin,counts,gram
def input_state(rs,Pin):
    k=len(rs);D=math.prod(len(r) for r in rs);M=2**k
    W=np.zeros((M*D,M*D),complex)
    for i,s in enumerate(product(range(2),repeat=k)):
        W[i*D:(i+1)*D,i*D:(i+1)*D]=kron([r if not b else r.conj() for r,b in zip(rs,s)])/M
    a=Pin@W@Pin.conj().T
    assert np.max(abs(a.imag))<1e-12
    return a.real
def test_channel(dims):
    d=math.prod(dims);Ks,P,counts,gram=chan(dims)
    Ex,_,_,eg=chan(dims,True)
    total=Fraction(sum(score_table(dims)),2**len(dims))
    exprob=Fraction(1,2**(len(dims)-1))
    errors=[];prob_errors=[];target_errors=[]
    for _ in range(12):
        rs=[pure(d) for d in dims];r=input_state(rs,P)
        target=realify(kron(rs));S=2*target
        output=sum(K@r@K.T for K in Ks)
        h=sum(K@r@K.T for K in Ex)
        f=float(np.sum(output*S.T));p=float(np.trace(h))
        errors.append(abs(f-float(total)));prob_errors.append(abs(p-float(exprob)))
        target_errors.append(float(np.max(abs(h/p-target))))
        assert max(errors+prob_errors+target_errors)<1e-11
    assert np.linalg.matrix_rank(eg,tol=1e-9)==2*d
    return dict(dimensions=dims,exact_success=str(exprob),deterministic_fidelity=str(total),kraus_count=len(Ks),trace_residual=float(np.max(abs(gram-np.eye(len(gram))))),max_fidelity_residual=max(errors),max_exact_success_residual=max(prob_errors),max_conditional_target_residual=max(target_errors),sector_kraus_count=counts)
def verify_moments(d):
    sw=np.zeros((d*d,d*d),dtype=int)
    for i in range(d):
        for j in range(d):sw[i*d+j,j*d+i]=1
    vec=np.eye(d).ravel()
    # exact Haar numerators for average Choi payoff. A=I+|I><I|, B=I+SWAP.
    A=np.eye(d*d,dtype=int)+np.outer(vec,vec).astype(int)
    B=np.eye(d*d,dtype=int)+sw
    assert np.array_equal(B@B,2*B)
    assert np.array_equal((A-np.eye(d*d,dtype=int))@(A-np.eye(d*d,dtype=int)),d*(A-np.eye(d*d,dtype=int)))
    # exact spectral upper bounds (largest A=d+1,B=2); verify traces of channel Choi.
    assert np.trace(B)==d*(d+1)
    Ks=trans_kraus(d);C=sum(np.outer(k.ravel(),k.ravel()) for k in Ks)
    assert np.max(abs(C-B/(d+1)))<1e-12
    return dict(d=d,trace_A=int(np.trace(A)),trace_B=int(np.trace(B)),preserve_dual=1,transpose_dual=str(Fraction(2,d+1)))
def design(d):
    if d==2:
        states=[np.eye(2)[:,i] for i in range(2)]
        states += [np.array([1,z])/np.sqrt(2) for z in [1,-1,1j,-1j]]
    else:
        # computational basis and d chirp bases for odd prime d.
        states=[np.eye(d)[:,i] for i in range(d)]
        for a,b in product(range(d),repeat=2):
            states.append(np.exp(2j*np.pi*np.array([(a*x*x+b*x)%d for x in range(d)])/d)/np.sqrt(d))
    rs=[np.outer(z,z.conj()) for z in states]
    m=sum(np.kron(r,r) for r in rs)/len(rs)
    sw=np.zeros((d*d,d*d))
    for i,j in product(range(d),repeat=2):sw[i*d+j,j*d+i]=1
    err=float(np.max(abs(m-(np.eye(d*d)+sw)/(d*(d+1)))))
    assert err<1e-12
    return rs,err
def finite_design_test():
    out=[]
    for d in [2,3,5,7]:
        rs,err=design(d)
        o=dict(d=d,states=len(rs),haar_moment_residual=err)
        if d in [2,3]:
            K,P,_,_=chan((d,d));E,_,_,_=chan((d,d),True)
            f=0.;p=0.;fe=0.
            for a,b in product(rs,repeat=2):
                r=input_state([a,b],P);T=2*realify(np.kron(a,b))
                x=sum(k@r@k.T for k in K);h=sum(k@r@k.T for k in E)
                f+=float(np.sum(x*T.T));p+=float(np.trace(h));fe+=float(np.sum(h*T.T))
            M=len(rs)**2;f/=M;p/=M;fe/=M
            target=(1+2/(d+1))/2
            assert abs(f-target)<1e-11 and abs(p-.5)<1e-11 and abs(fe-p)<1e-11
            o.update(test_pairs=M,deterministic_fidelity=f,herald_success=p,herald_correct_numerator=fe)
        out.append(o)
    return out

def main():
    moments=[verify_moments(d) for d in range(2,10)]
    cases=[test_channel(d) for d in [(2,2),(2,3),(3,3),(2,2,2),(2,2,3),(2,2,2,2),(3,3,3)]]
    fronts=[]
    # rational finite success frontier.
    for d in [2,3,4]:
        for k in [2,3,4,6,8,12]:
            dims=[d]*k
            ss=score_table(dims)
            val=sum(ss,Fraction(0))/len(ss)
            closed=sum((Fraction(math.comb(k,l),2**k)*Fraction(2,d+1)**min(l,k-l) for l in range(k+1)),Fraction(0))
            assert val==closed
            row=[]
            for p in sorted(set([Fraction(1,2**(k-1)),Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(1)])):
                f=frontier(dims,p)/p
                row.append(dict(success=str(p),conditional_fidelity=str(f),float_fidelity=float(f)))
            fronts.append(dict(d=d,k=k,deterministic_fidelity=str(val),frontier=row))
    return dict(moment_controls=moments,channel_controls=cases,frontiers=fronts,finite_design_controls=finite_design_test())
if __name__=="__main__":
    x=main();Path(__file__).with_suffix(".json").write_text(json.dumps(x,indent=2)+"\n")
    print("PASS",len(x["moment_controls"]),len(x["channel_controls"]),len(x["frontiers"]))
