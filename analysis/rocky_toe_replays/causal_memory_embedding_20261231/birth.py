"""Conserving quiet-heir tree routing, Pascal support bound, memory energy."""
import math,json,itertools
import numpy as np
from collections import deque

def tree_schedule(adj,root=0):
    M=len(adj);children=[[] for _ in adj];dep=[-1]*M;dep[root]=0;order=[root]
    for j in order:
        for k in sorted(adj[j]):
            if dep[k]<0:
                dep[k]=dep[j]+1;children[j].append(k);order.append(k)
    assert len(order)==M
    size=[1]*M
    for j in reversed(order):
        size[j]+=sum(size[k] for k in children[j])
    delta=max(map(len,children))
    gates=[]
    for j in order:
        rem=size[j]
        for z,k in enumerate(children[j]):
            c=math.sqrt((rem-size[k])/rem);s=math.sqrt(size[k]/rem)
            gates.append((dep[j]*delta+z,j,k,c,s))
            rem-=size[k]
        assert rem==1
    gates.sort()
    a=np.zeros(M);a[root]=1
    used={}
    for layer,j,k,c,s in gates:
        used.setdefault(layer,set())
        assert j not in used[layer] and k not in used[layer]
        used[layer].update((j,k))
        a[j],a[k]=c*a[j]-s*a[k],s*a[j]+c*a[k]
    err=float(np.max(abs(a-M**(-.5))))
    for layer,j,k,c,s in reversed(gates):
        a[j],a[k]=c*a[j]+s*a[k],-s*a[j]+c*a[k]
    rev=float(np.max(abs(a-np.eye(1,M,root)[0])))
    assert max(err,rev)<1e-13 and len(gates)==M-1
    return dict(M=M,gates=len(gates),height=max(dep),max_children=delta,scheduled_layers=max(used)+1 if gates else 0,nonempty_layers=len(used),uniform_residual=err,reverse_residual=rev)

def ball(d,R):
    coords=[x for x in itertools.product(range(-R,R+1),repeat=d) if sum(map(abs,x))<=R]
    coords.sort(key=lambda x:(sum(map(abs,x)),x));ids={a:i for i,a in enumerate(coords)}
    adj=[[] for _ in coords]
    for i,x in enumerate(coords):
        for ax in range(d):
            for s in [-1,1]:
                y=list(x);y[ax]+=s;y=tuple(y)
                if y in ids:adj[i].append(ids[y])
    return adj

def w33():
    def normalize(x):
        p=next(a for a in x if a)
        return tuple((p*a)%3 for a in x)
    pts=sorted(set(normalize(x) for x in itertools.product(range(3),repeat=4) if any(x)));assert len(pts)==40
    ids={x:i for i,x in enumerate(pts)}
    def omega(x,y):return (x[0]*y[2]+x[1]*y[3]-x[2]*y[0]-x[3]*y[1])%3
    lines=set()
    for i,x in enumerate(pts):
        for j,y in enumerate(pts):
            if i<j and omega(x,y)==0:
                z=tuple(sorted(set(ids[normalize(tuple((a*xi+b*yi)%3 for xi,yi in zip(x,y)))] for a,b in itertools.product(range(3),repeat=2) if a or b)))
                assert len(z)==4
                lines.add(z)
    assert len(lines)==40
    adj=[[] for _ in range(80)]
    for j,z in enumerate(sorted(lines)):
        for i in z:
            adj[i].append(40+j);adj[40+j].append(i)
    assert set(map(len,adj))=={4}
    return adj

def gate_checks(N=8):
    maxunit=0.;maxcomm=0.;maxerr=0.
    for theta in [.1,.7,1.4]:
        D=(N+1)**2;U=np.eye(D);H=np.zeros((D,D),complex)
        for n in range(1,N+1):
            a=n*(N+1);b=n
            U[np.ix_([a,b],[a,b])]=[[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]]
            H[a,b]=-1j;H[b,a]=1j
        number=np.array([a+b for a in range(N+1) for b in range(N+1)])
        maxunit=max(maxunit,float(np.max(abs(U@U.T-np.eye(D)))))
        maxcomm=max(maxcomm,float(np.max(abs((number[:,None]-number[None,:])*U))),float(np.max(abs((number[:,None]-number[None,:])*H))))
        maxerr=max(maxerr,float(np.linalg.norm(H,2)-1))
    assert maxunit<1e-13 and maxcomm==0 and maxerr<1e-13
    return dict(N=N,unitarity_residual=maxunit,energy_commutator=maxcomm,generator_norm_upper_residual=maxerr)

def channel_checks():
    rng=np.random.default_rng(91);worst=0.;tp=0.;energy=0.;results=[]
    for d in [3,5,9]:
        for f in [.02,.125,.5,.9]:
            for j in range(6):
                p=rng.dirichlet(np.ones(d))
                K=[np.diag(np.r_[1,np.full(d-1,np.sqrt(1-f))])]
                for a in range(1,d):
                    k=np.zeros((d,d));k[0,a]=np.sqrt(f);K.append(k)
                tp=max(tp,float(np.max(abs(sum(k.T@k for k in K)-np.eye(d)))))
                state=np.diag(np.sqrt(p)).reshape(-1)
                fidelity=sum(abs(state@np.kron(np.eye(d),k)@state)**2 for k in K)
                expect=(p[0]+np.sqrt(1-f)*(1-p[0]))**2
                worst=max(worst,abs(fidelity-expect))
                rho=np.diag(p);out=sum(k@rho@k.T for k in K)
                energy=max(energy,abs(np.diag(out)@np.arange(d)-(1-f)*(p@np.arange(d))))
                results.append(dict(d=d,f=f,p0=p[0],fidelity=fidelity))
    assert max(worst,tp,energy)<1e-13
    return dict(cases=len(results),worst_fidelity_residual=worst,trace_preservation_residual=tp,energy_residual=energy,examples=results[:4])

def pascal_checks():
    rows=[];worst=0.
    for k in [1,2,3,4]:
        for n in range(1,7):
            D=math.comb(n+k-1,k-1)
            for M in [D,D+3,2*D]:
                W=np.exp(2j*np.pi*np.arange(M)[:,None]*np.arange(D)/M)/np.sqrt(M)
                diag=np.sum(abs(W)**2,axis=1)
                err=max(float(np.max(abs(W.conj().T@W-np.eye(D)))),float(np.max(abs(diag-D/M))))
                worst=max(worst,err)
                # Construct pure input that attains compressed row's operator norm.
                x=W[0,:].conj()/np.linalg.norm(W[0,:])
                assert abs(abs((W@x)[0])**2-D/M)<1e-12
                rows.append(dict(k=k,n=n,D=D,M=M,worst_case_site_occupancy=D/M))
    assert worst<1e-12
    return dict(cases=len(rows),max_isometry_and_row_residual=worst,examples=rows[-6:])

def energy_minimum(T,M):
    # TMS infinite Schmidt p_n=(1-lambda)lambda^n. Exact sum tail levels, numerically truncated.
    lam=np.tanh(T)**2
    s=0.;j=1
    while True:
        rank=math.comb(M+j-1,j-1)
        term=lam**rank
        s+=term
        if term<1e-16: break
        j+=1
    return s
def thermal_examples():
    rows=[]
    for T in [.5,1.,2.]:
        lam=np.tanh(T)**2;nbar=np.sinh(T)**2
        for M in [1,2,4,8,16,40,80,129,1000]:
            E=energy_minimum(T,M)
            assert lam-1e-12<=E<=nbar+1e-12
            if M==1:assert abs(E-nbar)<1e-10
            rows.append(dict(r=T,M=M,total_conserved_energy_in_omega=nbar,cat_local_mean=nbar/M,cat_local_nonvac=lam/M,passive_local_nonvac=nbar/(M+nbar),unrestricted_min_total_number=E,one_mode_erasure_reference_fidelity=(1-lam+np.sqrt(1-1/M)*lam)**2))
    return rows
if __name__=='__main__':
    trees=[]
    for d in [1,2,3]:
        for R in [1,2,4,6]:
            trees.append(dict(graph='ball',dimension=d,R=R,**tree_schedule(ball(d,R))))
    trees.append(dict(graph='W33 incidence',**tree_schedule(w33())))
    print(json.dumps(dict(trees=trees,local_gate=gate_checks(),erasure=channel_checks(),pascal=pascal_checks(),thermal=thermal_examples(),assertions_passed=True),indent=2))
