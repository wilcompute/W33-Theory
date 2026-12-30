#!/usr/bin/env python3
"""Singer phase-comb witnesses for dimension of a time-homogeneous retained memory."""
import itertools,json, math
import numpy as np

def singer(q):
    # Monic cubic x^3+c2*x^2+c1*x+c0, irreducible iff no field root.
    for c0,c1,c2 in itertools.product(range(q),repeat=3):
        if c0 and all((x**3+c2*x*x+c1*x+c0)%q for x in range(q)): break
    else: raise RuntimeError(q)
    poly=(c0,c1,c2)
    def mul(a,b):
        v=[0]*5
        for i in range(3):
            for j in range(3): v[i+j]+=a[i]*b[j]
        for i in (4,3):
            for j,c in enumerate(poly): v[i-3+j]-=c*v[i]
        return tuple(x%q for x in v[:3])
    N=q**3-1; n=q*q+q+1
    def power(a,k):
        r=(1,0,0)
        while k:
            if k&1:r=mul(r,a)
            a=mul(a,a);k//=2
        return r
    factors=[]
    k=N; p=2
    while p*p<=k:
        if k%p==0:
            factors.append(p)
            while k%p==0:k//=p
        p+=1
    if k>1:factors.append(k)
    for g in itertools.product(range(q),repeat=3):
        if g!=(0,0,0) and all(power(g,N//p)!=(1,0,0) for p in factors):break
    else:raise RuntimeError(q)
    # The F_q^* cosets correspond to powers modulo n. Take trace-zero cosets.
    D=[]
    for j in range(n):
        x=power(g,j); y=power(x,q);z=power(y,q)
        tr=tuple((x[i]+y[i]+z[i])%q for i in range(3))
        assert tr[1:]==(0,0)
        if tr[0]==0:D.append(j)
    assert len(D)==q+1
    cnt=np.bincount([(a-b)%n for a in D for b in D if a!=b],minlength=n)
    assert np.array_equal(cnt,np.r_[0,np.ones(n-1,dtype=int)])
    return D,poly,g,n

def cert(D,n):
    d=len(D); phase=np.exp(2j*np.pi*np.array(D)/n); U=np.diag(phase)
    psi=np.ones(d)/math.sqrt(d);rho=np.outer(psi,psi);r0=rho.astype(complex).copy();r1=np.eye(d,dtype=complex)/d
    arr=[];arr_base=[]
    f=np.full(n,(d-1)/d**2);f[0]=1.
    p0=np.eye(n)[0];p1=np.ones(n)/n
    classerr=0.
    for m in range(2*n-1):
        y0=float(np.trace(rho@r0).real);y1=float(np.trace(rho@r1).real)
        arr.append(y0-y1);arr_base.append(y1)
        classerr=max(classerr,abs(p0@f-y0),abs(p1@f-y1))
        p0=np.roll(p0,1);p1=np.roll(p1,1)
        r0=U@r0@U.conj().T;r1=U@r1@U.conj().T
    m=np.arange(2*n-1)
    pred=np.where(m%n==0,n-1,-1)/d**2
    H=np.array([[arr[i+j] for j in range(n)] for i in range(n)])
    P=np.array([[(i+j)%n==0 for j in range(n)] for i in range(n)],float)
    expected=(n*P-np.ones((n,n)))/d**2
    sv=np.linalg.svd(H,compute_uv=False)
    specerr=float(np.max(abs(sv-np.r_[np.full(n-1,n/d**2),0.])))
    herr=float(np.max(abs(H-expected)))
    err=float(np.max(abs(np.array(arr)-pred)))
    assert max(specerr,herr,err,classerr)<5e-11
    # Exact lower bounds from robust rank D²-1 and C-1 for a classical memory.
    quantum_min=math.ceil(math.sqrt(n)); classical_min=n
    assert quantum_min==d
    target_rank=n-1; smaller_rank=(d-1)**2-1
    # If approximating ideal data entrywise by host of at most d-1 quantum levels:
    # Eckart-Young bound via Frobenius tail of exact target.
    eps_tail=math.sqrt(target_rank-smaller_rank)/d**2
    return dict(d=d,n=n,phases=list(map(int,D)),lag_points=len(arr),
                predicted_nonzero_singular_value=n/d**2,rank=target_rank,
                error=dict(phase_model=err,hankel=herr,singular=specerr,classical=classerr,
                           mixed_reference_baseline=float(np.max(abs(np.array(arr_base)-1/d)))),
                minimum_quantum_dimension=quantum_min,minimum_classical_states=classical_min,
                per_entry_spectral_margin=1/d**2,per_entry_tail_margin_vs_one_fewer_level=eps_tail)

def run():
    rows=[cert([0,1],3)]
    rows[0]['construction']='d=2 elementary'
    for q in (2,3,5,7,11):
        D,p,g,n=singer(q)
        r=cert(D,n)
        r.update(q=q,cubic_coefficients_low_to_high=p,primitive_generator=g)
        rows.append(r)
    d4=cert([0,1,3,9],13)
    ec=.03
    # IID independent binary observations of each of 2 preps at each lag.
    # simultaneous error <=ec using union bound and Hoeffding for 2*(2N-1) means.
    n_per_mean=math.ceil(2*math.log(4*(2*13-1)/.01)/ec**2)
    assert d4['per_entry_tail_margin_vs_one_fewer_level']==.125
    return dict(description='Exact rank and memory-dimension discrimination in a homogeneous, fully counted memory comparator.',
                singer_controls=rows,specific_4level_control=d4,
                fourlevel_ideal_sampling_example=dict(simultaneous_lag_error=ec,confidence=.99,
                                                      trials_per_preparation_per_lag=n_per_mean,
                                                      settings=2*(2*13-1),total_trials=n_per_mean*2*(2*13-1)))
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
