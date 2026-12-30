#!/usr/bin/env python3
"""Parallel one-excitation channel fidelity vs serial mode reuse."""
import argparse, itertools, json, math
import numpy as np

def digits(n,d):
    return list(itertools.product(range(d),repeat=n))

def bound(n,d):
    return n*(d-1+1/math.sqrt(n))**2/d**(2*n)

def ent_fidelity(kraus):
    D=kraus[0].shape[0]
    return sum(abs(np.trace(a))**2 for a in kraus)/D**2

def completeness(kraus):
    D=kraus[0].shape[1]
    return float(np.max(abs(sum(a.conj().T@a for a in kraus)-np.eye(D))))

def sharp(n,d):
    ds=digits(n,d); D=len(ds); lookup={x:i for i,x in enumerate(ds)}
    # each K_r has output supported where only local receiver r may be nonzero
    # and corresponds to its own occupied arm. The rest are reset in a fixed arm.
    kk=[]
    for r in range(n):
        A=np.zeros((D,D)); A[0,0]=1/np.sqrt(n)
        for k in range(1,d):
            a=[0]*n; a[r]=k
            i=lookup[tuple(a)]; A[i,i]=1.
        kk.append(A)
    for i,x in enumerate(ds):
        if np.count_nonzero(x)>1:
            A=np.zeros((D,D)); A[0,i]=1.; kk.append(A)
    comp=completeness(kk); f=ent_fidelity(kk)
    assert comp<1e-12 and abs(f-bound(n,d))<1e-12
    # Construct actual one-photon encoder matrices in n*d modes.
    E=[]
    B=np.zeros((D,n*d))
    for r in range(n):
        for k in range(d):
            x=[0]*n; x[r]=k
            B[lookup[tuple(x)],r*d+k]=1
    for r,K in enumerate(kk[:n]):
        A=np.zeros((n*d,D))
        A[r*d:(r+1)*d,:]=B[:,r*d:(r+1)*d].T@K
        E.append(A)
    for K in kk[n:]:
        A=np.zeros((n*d,D)); A[0,:]=K[0,:]; E.append(A)
    # Occupation measurement must be retained/forgotten incoherently.
    dec=[]
    for r in range(n):
        C=np.zeros_like(B); C[:,r*d:(r+1)*d]=B[:,r*d:(r+1)*d]; dec.append(C)
    realized=[C@A for C in dec for A in E]
    assert completeness(E)<1e-12 and completeness(dec)<1e-12
    assert abs(ent_fidelity(realized)-f)<1e-12
    # Direct Choi projector calculation on tractable small dimensions.
    choi_check=None
    if D<=27:
        v=np.eye(D).reshape(-1)/np.sqrt(D)
        rho=sum(np.outer(A.reshape(-1),A.reshape(-1).conj()) for A in kk)/D
        choi_check=float(abs(v.conj()@rho@v-f))
        assert choi_check<1e-12
    return dict(n=n,d=d,D=D,sharp_ssr_fidelity=f,coherent_upper_bound=min(1,n*f),
        trace_preservation=comp,one_photon_encoding_modes=n*d,
        explicit_choi_residual=choi_check)

def randiso(rng,m,n):
    a=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
    return np.linalg.qr(a)[0]

def randprotocol(n,d,trials,seed):
    rng=np.random.default_rng(seed); D=d**n; C=n*d
    ee=max(2,math.ceil(D/C))
    le=2
    mxdiag=mxcoh=0.; mxtp=0.; mxcs=0.
    for _ in range(trials):
        # global encoder from n inputs to one excitation and hidden discarded memory
        A=randiso(rng,C*ee,D).reshape(ee,C,D)
        # each local arbitrary CPTP decoder sees vacuum or d occupied modes.
        U=[randiso(rng,le*d,d+1).reshape(le,d,d+1) for r in range(n)]
        B=[]
        for es in itertools.product(range(le),repeat=n):
            mat=np.empty((D,C),complex)
            for r in range(n):
                for j in range(d):
                    v=np.array([1.])
                    for s in range(n):
                        v=np.kron(v,U[s][es[s],:,j+1 if r==s else 0])
                    mat[:,r*d+j]=v
            B.append(mat)
        K=[mat@enc for mat in B for enc in A]
        diagonal=[]
        for mat in B:
            for enc in A:
                for r in range(n):
                    diagonal.append(mat[:,r*d:(r+1)*d]@enc[r*d:(r+1)*d,:])
        fi=ent_fidelity(diagonal); fc=ent_fidelity(K)
        mxtp=max(mxtp,completeness(K),completeness(diagonal))
        assert fi<=bound(n,d)+1e-10 and fc<=n*fi+1e-10
        mxdiag=max(mxdiag,fi);mxcoh=max(mxcoh,fc);mxcs=max(mxcs,fc/(n*fi))
    return dict(n=n,d=d,trials=trials,random_max_ssr=mxdiag,random_max_coherent=mxcoh,
        max_trace_residual=mxtp,max_Cauchy_ratio=mxcs)

def serial(n,d):
    D=d**n
    # A single photon has D modes, a digit register in its mode label.
    # Transfer each digit coherently to a fresh local output using a SWAP.
    checks=0
    reduced=np.zeros((D,D))
    for idx,x in enumerate(digits(n,d)):
        state=np.zeros((d,)*(2*n)); state[x+(0,)*n]=1.
        for j in range(n):
            state=np.swapaxes(state,j,n+j)
        z=state[(0,)*n].reshape(-1)
        assert np.count_nonzero(z)==1 and z[idx]==1
        reduced[:,idx]=z; checks+=1
    assert np.array_equal(reduced,np.eye(D))
    return dict(n=n,d=d,carrier_modes=D,basis_checks=checks,
        exact_entanglement_fidelity=ent_fidelity([reduced]))

def main():
    p=argparse.ArgumentParser();p.add_argument('--out');a=p.parse_args()
    out=dict(sharp=[sharp(n,d) for n,d in [(2,2),(2,3),(2,4),(2,5),(3,2),(3,3),(4,2),(4,3)]],
        random=[randprotocol(n,d,80,271+n+d) for n,d in [(2,2),(2,3),(3,2)]],
        serial=[serial(n,d) for n,d in [(2,2),(2,3),(3,2),(3,3),(4,2),(4,3)]],
        scope="One excitation in independent, spacelike output arms, no additional input-dependent channels, no shared entangled auxiliaries. Exact sharp SSR bound; coherent bound conservative.")
    s=json.dumps(out,indent=2)
    if a.out:
        with open(a.out,'w') as f:f.write(s+'\n')
    print(s)
if __name__=='__main__':main()

