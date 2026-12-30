#!/usr/bin/env python3
"""All-lag calibrated single-memory collision tests (restricted comparator)."""
import json, math
import numpy as np

def dm(x):
    return np.outer(x,np.conj(x))
def basis(d,k):
    x=np.zeros(d,complex); x[k]=1; return x
def swap(d):
    X=np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
    return X
def red(x,dims,drop):
    dims=list(dims)
    for axis in sorted(drop,reverse=True):
        n=len(dims)
        x=np.trace(x.reshape(dims+dims),axis1=axis,axis2=axis+n)
        dims.pop(axis)
        D=math.prod(dims)
        x=x.reshape(D,D)
    return x

def kraus(d,t,v=1.,sign=1):
    # v is the coherence visibility of exchange routing. v=0 is random SWAP, v=1 unitary.
    X=swap(d); I=np.eye(d*d)
    U=math.sqrt(1-t)*I+1j*sign*math.sqrt(t)*X
    return [math.sqrt(v)*U,math.sqrt((1-v)*(1-t))*I,math.sqrt((1-v)*t)*X]

def evolve(x,ks,ref=1):
    ys=[np.kron(np.eye(ref),k) if ref>1 else k for k in ks]
    return sum(y@x@y.conj().T for y in ys)

def pair(d, t, m, v=1., sign=1):
    I=np.eye(d)/d
    omega=np.eye(d).reshape(d*d)/math.sqrt(d)
    bell=dm(omega)
    ks=kraus(d,t,v,sign)
    early=evolve(np.kron(bell,I),ks,d) # R,A,M
    direct=red(early,[d,d,d],[2]) # R,A
    rm=red(early,[d,d,d],[1])
    for _ in range(m):
        rm=red(evolve(np.kron(rm,I),ks,d),[d,d,d],[2])
    late=evolve(np.kron(rm,I),ks,d) # R,M,B
    rb=red(late,[d,d,d],[1])
    return direct,rb,bell

def phase_pair(d,t,m,v=1.,sign=1):
    I=np.eye(d)/d
    ks=kraus(d,t,v,sign)
    a=[dm(basis(d,k)) for k in [0,1]]
    bp=(basis(d,0)+basis(d,1))/math.sqrt(2)
    b=dm(bp)
    Y=np.zeros((d,d),complex);Y[0,1]=-1j;Y[1,0]=1j
    y=[]
    for A in a:
        M=red(evolve(np.kron(A,I),ks),[d,d],[0])
        for _ in range(m):
            M=red(evolve(np.kron(M,I),ks),[d,d],[1])
        # B,M, fixed B preparation. Pulse sign is specified by the same KS.
        B=red(evolve(np.kron(b,M),ks),[d,d],[1])
        y.append(float(np.trace(Y@B).real))
    return .5*(y[0]-y[1])

def negativity(x,d):
    a=x.reshape(d,d,d,d).transpose(0,3,2,1).reshape(d*d,d*d)
    return float(-np.minimum(np.linalg.eigvalsh(a),0).sum())

def run():
    # Direct numerical density-matrix propagation, not closed-form implementation only.
    maxres={'unitary':0.,'trace':0.,'marginals':0.,'direct':0.,'late':0.,'negativity':0.,
            'phase':0.,'causal':0.,'positivity':0.}
    count={'bell_density_comparisons':0,'phase_contrasts':0,'causality_tests':0,'calibration_tests':0}
    rows=[]
    for d in (2,3,4,6):
        I=np.eye(d)/d
        maxim=np.eye(d*d)/d**2
        ts=(0.,.2,.5,.6,.75,.9,1.)
        for t in ts:
            for v in (0.,.37,1.):
                ks=kraus(d,t,v)
                maxres['unitary']=max(maxres['unitary'],float(np.max(abs(sum(k.conj().T@k for k in ks)-np.eye(d*d)))))
                # Independent single-slot calibration for complex, noncommuting preparations.
                A=dm((basis(d,0)+1j*basis(d,1))/math.sqrt(2))
                x=red(evolve(np.kron(A,I),ks),[d,d],[1])
                maxres['direct']=max(maxres['direct'],float(np.max(abs(x-((1-t)*A+t*I)))))
                count['calibration_tests']+=1
                for m in ((0,1,2,4) if d<=4 else (0,1,2)):
                    direct,late,bell=pair(d,t,m,v)
                    lam=t*t*(1-t)**m
                    F=float(np.trace(bell@late).real)
                    N=negativity(late,d)
                    expected=(1+(d*d-1)*lam)/(d*d)
                    N0=max(0.,(d-1)*((d+1)*lam-1)/(2*d))
                    maxres['direct']=max(maxres['direct'],float(np.max(abs(direct-((1-t)*bell+t*maxim)))))
                    maxres['late']=max(maxres['late'],abs(F-expected),float(np.max(abs(late-(lam*bell+(1-lam)*maxim)))))
                    maxres['negativity']=max(maxres['negativity'],abs(N-N0))
                    maxres['trace']=max(maxres['trace'],abs(float(np.trace(late).real)-1))
                    maxres['positivity']=max(maxres['positivity'],float(max(0.,-np.linalg.eigvalsh(late).min())))
                    for idx in [0,1]:
                        maxres['marginals']=max(maxres['marginals'],float(np.max(abs(red(late,[d,d],[idx])-I))))
                    count['bell_density_comparisons']+=1
                    for sign in (-1,1):
                        W=phase_pair(d,t,m,v,sign)
                        W0=-sign*v*t*math.sqrt(t*(1-t))*(1-t)**m
                        maxres['phase']=max(maxres['phase'],abs(W-W0))
                        count['phase_contrasts']+=1
                    if d==3 and v==1 and t in (.6,.75) and m in (0,1,2,4):
                        rows.append(dict(d=d,t=t,spacers=m,lambda_lag=lam,F_bell=F,negativity=N,
                                         phase=phase_pair(d,t,m),null_F=1/d**2))
                # Earlier A marginal cannot depend on arbitrary later B preparations.
                A=dm((basis(d,0)+1j*basis(d,1))/math.sqrt(2))
                am=evolve(np.kron(A,I),ks)
                a0=red(am,[d,d],[1])
                for j in range(d):
                    B=dm((basis(d,j)+1j*basis(d,(j+1)%d))/math.sqrt(2))
                    future=evolve(np.kron(am,B),ks,d) # keep earlier A, act M,B only
                    ar=red(future,[d,d,d],[1,2])
                    maxres['causal']=max(maxres['causal'],float(np.max(abs(ar-a0))))
                    count['causality_tests']+=1
    # Exact optimization, dimensions first allowing quantum retrieval, and finite-budget identity.
    maxlags=[]
    for m in range(1,13):
        op=2/(m+2)
        lam=4*m**m/(m+2)**(m+2)
        # d+1 > 1/lambda strictly; smallest integer d is floor(1/lambda).
        dmin=int(math.floor(1/lam))
        assert lam*(dmin+1)>1-1e-14 and lam*dmin<=1+1e-14
        maxlags.append(dict(m=m,t_opt=op,lambda_max=lam,first_dimension=dmin))
    budget=[]
    for t in (.001,.2,.6,.75,.999,1.):
        for L in (0,1,4,20,100):
            u=(1-t)+sum(t*t*(1-t)**m for m in range(L))
            z=1-t*(1-t)**L
            assert abs(u-z)<1e-13
            budget.append(abs(u-z))
    assert max(x['lambda_max'] for x in maxlags)<.25
    assert max(maxres.values())<1e-10, maxres
    W=.75*math.sqrt(.75*.25)
    # conservative two-sided Hoeffding, bounded observable [-1,1], ideal iid trials.
    trials=math.ceil(8*math.log(2/.01)/(W*W))
    return dict(description='Restricted common-memory partial-SWAP collision comparator, not a cosmological photon identification.',
                counts=count,max_residuals=maxres,representative_rows=rows,lag_optima=maxlags,
                max_budget_residual=max(budget),phase_ideal_iid_trials_at_t075_99pct=trials,
                threshold_abs_phase=W/2,
                independent_null={'lambda_lag':0.,'phase':0.,'F_qutrit':1/9},
                incoherent_shared_swap_null={'same_lag_channel':True,'phase':0.,'may_carry_quantum_memory':True})
if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
