"""Hidden real phase correlation, causal alignment cost; numpy only."""
from pathlib import Path
from itertools import product
import json, math
import numpy as np
R=np.random.default_rng(8731)
I=np.eye(2,dtype=np.int64); J=np.array([[0,-1],[1,0]],dtype=np.int64)
X=np.array([[0,1],[1,0]],dtype=np.int64); Z=np.diag([1,-1])
U=(np.eye(4)-np.kron(J,X))/np.sqrt(2)

def kron(xs):
    a=np.ones((1,1),dtype=np.int64)
    for x in xs:a=np.kron(a,x)
    return a

def evenword(n,bits):
    return kron([J if b else I for b in bits])

def align_num(n, signs=None):
    # unnormalized joint code projector (scale 2^(n-1))
    if signs is None:signs=[1]*(n-1)
    a=np.zeros((2**n,2**n),dtype=np.int64)
    for tail in product(range(2),repeat=n-1):
        k=sum(tail);bits=(k%2,)+tail
        coef=(-1)**(k+k//2)
        for b,s in zip(tail, signs):
            if b:coef*=s
        a+=coef*evenword(n,bits)
    return a

def trace_product(A,B):return np.sum(A*B.T)
def apply_local(psi,G,inds,n):
    inds=list(inds);order=inds+[j for j in range(n) if j not in inds]
    a=psi.reshape([2]*n).transpose(order).reshape(2**len(inds),-1)
    return (G@a).reshape([2]*n).transpose(np.argsort(order)).ravel()

def project(psi,inds,n):
    a=psi.copy()
    for v in inds[1:]:
        a=(a-apply_local(a,np.kron(J,J),[inds[0],v],n))/2
    return a

def prob(psi,inds,n):
    a=project(psi,inds,n);return float(a@a)

def prepare(n,root,b):
    psi=np.zeros(2**n);psi[b*(2**(n-1-root))]=1
    reached=[root];schedule=[]
    while len(reached)<n:
        tasks=[];busy=set()
        for i in sorted(reached):
            for j in (i-1,i+1):
                if 0<=j<n and j not in reached and not {i,j}&busy:
                    tasks.append((i,j));busy.update((i,j));break
        for i,j in tasks:psi=apply_local(psi,U,[i,j],n);reached.append(j)
        schedule.append(tasks)
    return psi,schedule

def entropy(eigs):
    return -sum(float(p)*math.log2(float(p)) for p in eigs if p>1e-15)
def binary_div(p,q):
    return sum(x*math.log2(x/y) for x,y in [(p,q),(1-p,1-q)] if x>0)

def test():
    cases=[];basis_count=0;product_count=0;lo=0.;basis_mismatch=0
    for n in range(2,9):
        M=2**(n-1); A=align_num(n); dim=2**n
        assert np.array_equal(A.T,A) and np.array_equal(A@A,M*A)
        assert np.trace(A)==dim
        # Reference state rho_plus=A/dim. Orthogonal syndrome states span I.
        if n<=6:
            total=np.zeros_like(A);states=[]
            for s in product([-1,1],repeat=n-1):
                B=align_num(n,s);assert np.array_equal(B@B,M*B)
                assert np.trace(B)==dim;total+=B
                states.append(B)
            assert np.array_equal(total,M*np.eye(dim,dtype=np.int64))
            for B in states:
                assert trace_product(B,A)==(M*dim if np.array_equal(A,B) else 0)
            # All product real symmetric Pauli basis contractions match product maximally mixed.
            for word in product([0,1,2],repeat=n):
                B=kron([[I,X,Z][i] for i in word]);v=trace_product(A,B)
                target=dim if all(i==0 for i in word) else 0
                assert v==target;basis_count+=1
        for _ in range(16):
            local=[R.integers(-3,4,(2,2),dtype=np.int64) for i in range(n)]
            local=[x@x.T+I for x in local];rho=kron(local)
            assert trace_product(A,rho)==np.trace(rho);product_count+=1
        for p in [0.,.1,.5,.8,1.]:
            # density eigenvalues: 2 per syndrome; all local marginals I/2.
            spectrum=[p/2]*2+[(1-p)/(2*(M-1))]*(2*(M-1))
            total_corr=n-entropy(spectrum)
            target=binary_div(p,1/M)
            assert abs(total_corr-target)<1e-12
            lo=max(lo,abs(total_corr-target))
        a,sched=prepare(n,(n-1)//2,0);b,_=prepare(n,(n-1)//2,1)
        p0=float(np.linalg.norm(A@a/M-a));p1=float(np.linalg.norm(A@b/M-b))
        err=float(np.max(abs((np.outer(a,a)+np.outer(b,b))/2-A/dim)))
        assert max(p0,p1,err)<1e-12
        cases.append(dict(n=n,alignment_rank=2,independent_alignment_probability=1/M,
                          perfect_hidden_correlation_bits=n-1,orthogonal_parent_gate_residual=float(np.max(abs(U.T@U-np.eye(4)))),
                          preparation_depth=len(sched),preparation_error=err))
    # random real local circuits: packing of distant sites gives exact selected alignment.
    circuit_cases=[];maxerr=0.;max_slack=0.
    for n in [6,8,10,12]:
        for depth in [0,1,2,3]:
            pack=list(range(0,n,2*depth+1));upper=2.**(1-len(pack))
            for _ in range(12):
                psi=kron([a/np.linalg.norm(a) for a in R.normal(size=(n,2))]).ravel()
                for t in range(depth):
                    for e in range(t%2,n-1,2):
                        G=np.linalg.qr(R.normal(size=(4,4)))[0]
                        psi=apply_local(psi,G,[e,e+1],n)
                pp=prob(psi,pack,n);pg=prob(psi,list(range(n)),n)
                maxerr=max(maxerr,abs(pp-upper));max_slack=max(max_slack,pg-upper)
                assert abs(pp-upper)<1e-10 and pg<=upper+1e-10
                circuit_cases.append(dict(n=n,depth=depth,packing_size=len(pack),upper=upper,p_selected=pp,p_global=pg))
    # General even-dimensional source blocks (2,4,6) with independent complex structures.
    ds=[2,4,6];js=[np.kron(np.eye(d//2,dtype=np.int64),J) for d in ds]
    Is=[np.eye(d,dtype=np.int64) for d in ds];dims=math.prod(ds)
    S01=-kron([js[0],js[1],Is[2]]);S02=-kron([js[0],Is[1],js[2]])
    C=(np.eye(dims,dtype=np.int64)+S01)@(np.eye(dims,dtype=np.int64)+S02)
    assert np.array_equal(C@C,4*C) and np.trace(C)==dims
    for _ in range(32):
        local=[R.integers(-3,4,(d,d),dtype=np.int64) for d in ds]
        rho=kron([a@a.T+ii for a,ii in zip(local,Is)])
        assert trace_product(C,rho)==np.trace(rho)
    return dict(reference_cases=cases,product_pauli_basis_checks=basis_count,integer_product_density_checks=product_count+32,
                general_source_block_dimensions=ds,relative_entropy_identity_residual=lo,
                causal_circuit_cases=len(circuit_cases),maximum_packing_probability_residual=maxerr,
                maximum_global_bound_violation=max_slack,circuit_cases=circuit_cases)
if __name__=="__main__":
    result=test();Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print("PASS",result["product_pauli_basis_checks"],result["integer_product_density_checks"],result["causal_circuit_cases"])
