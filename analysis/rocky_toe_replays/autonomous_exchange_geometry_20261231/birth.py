"""Autonomous local quiet-heir cursor and repeated memory resource bounds."""
import json, math,itertools
import numpy as np
from scipy.linalg import eigh
from scipy.stats import binom

def ball(d,R):
    coords=[x for x in itertools.product(range(-R,R+1),repeat=d) if sum(map(abs,x))<=R]
    coords.sort(key=lambda x:(sum(map(abs,x)),x));ids={x:i for i,x in enumerate(coords)}
    adj=[[] for _ in coords]
    for i,x in enumerate(coords):
        for ax in range(d):
            for z in [-1,1]:
                y=list(x);y[ax]+=z;y=tuple(y)
                if y in ids:adj[i].append(ids[y])
    return adj

def w33():
    def norm(x):
        a=next(z for z in x if z);return tuple(a*z%3 for z in x)
    pts=sorted(set(norm(x) for x in itertools.product(range(3),repeat=4) if any(x)))
    ids={x:i for i,x in enumerate(pts)}
    def symp(x,y):return (x[0]*y[2]+x[1]*y[3]-x[2]*y[0]-x[3]*y[1])%3
    lines=set()
    for i,x in enumerate(pts):
        for j,y in enumerate(pts):
            if i<j and symp(x,y)==0:
                line=tuple(sorted(set(ids[norm(tuple((a*p+b*q)%3 for p,q in zip(x,y)))] for a,b in itertools.product(range(3),repeat=2) if a or b)))
                assert len(line)==4;lines.add(line)
    assert len(pts)==len(lines)==40
    adj=[[] for _ in range(80)]
    for j,line in enumerate(sorted(lines)):
        for i in line:adj[i].append(j+40);adj[j+40].append(i)
    assert set(map(len,adj))=={4}
    return adj

def schedule(adj):
    M=len(adj);children=[[] for _ in adj];par=[-1]*M;par[0]=0;order=[0];depth=[0]*M
    for j in order:
        for k in sorted(adj[j]):
            if par[k]<0:
                par[k]=j;depth[k]=depth[j]+1;order.append(k);children[j].append(k)
    assert len(order)==M
    size=[1]*M
    for j in reversed(order):size[j]+=sum(size[k] for k in children[j])
    path=[0];ops=[]
    def walk(j):
        rem=size[j]
        for k in children[j]:
            c=np.sqrt((rem-size[k])/rem);s=np.sqrt(size[k]/rem)
            path.append(k);ops.append((j,k,c,s));walk(k)
            path.append(j);ops.append((k,j,1.,0.));rem-=size[k]
        assert rem==1
    walk(0);assert len(ops)==2*(M-1)
    G=len(ops);path+=path[1:G+1]
    ops += [(a,b,1.,0.) for a,b in zip(path[G:-1],path[G+1:])]
    L=len(ops);assert L==4*(M-1)
    ident=[]
    visits=[0]*M;edges={}
    for j in path:
        ident.append((j,visits[j]));visits[j]+=1
    assert len(set(ident))==L+1 and max(visits)<=2*max(map(len,adj))+1
    for a,b in zip(path[:-1],path[1:]):
        assert b in adj[a]
        e=tuple(sorted([a,b]));edges[e]=edges.get(e,0)+1
    assert max(edges.values())==4
    return path,ops,visits,depth

def apply(a,op):
    i,j,c,s=op
    a=a.copy();a[i],a[j]=c*a[i]-s*a[j],s*a[i]+c*a[j]
    return a
def matrix(M,op):
    i,j,c,s=op;U=np.eye(M);U[np.ix_([i,j],[i,j])]=[[c,-s],[s,c]];return U

def clock(L,J=1.):
    g=np.sqrt(np.arange(1,L+1)*np.arange(L,0,-1));lam=J/g.max();weights=lam*g
    C=np.diag(weights,1)+np.diag(weights,-1)
    v,V=eigh(C)
    T=np.pi/(2*lam)
    return C,weights,lam,T,v,V

def trial(adj,label,full=False):
    M=len(adj);path,ops,visits,depth=schedule(adj);L=len(ops);G=L//2
    a=np.eye(1,M,0)[0];states=[a.copy()]
    for op in ops:a=apply(a,op);states.append(a)
    states=np.array(states)
    assert np.max(abs(states[G:]-1/np.sqrt(M)))<1e-13
    C,w,lam,T,v,V=clock(L)
    times=[0,.25*T,.5*T,2*T/3,.8*T,T,1.2*T,4*T/3,1.5*T,2*T]
    rows=[];maxprob=0.
    for t in times:
        psi=V@(np.exp(-1j*t*v)*V[0,:]);p=abs(psi)**2
        exact=binom.pmf(np.arange(L+1),L,np.sin(lam*t)**2)
        maxprob=max(maxprob,float(np.max(abs(p-exact))))
        done=float(p[G:].sum())
        F=float(np.sum(p*abs(states@np.ones(M)/np.sqrt(M))**2))
        assert F+1e-10>=done
        if 2*T/3-1e-12<=t<=4*T/3+1e-12:assert done+1e-10>=1-np.exp(-L/8)
        rows.append(dict(t_over_T=t/T,clock_done=done,record_packet_fidelity=F,endpoint_probability=float(p[-1])))
    assert maxprob<2e-11
    direct=None
    if full:
        # Direct autonomous Feynman Hamiltonian on one packet number sector
        H=np.zeros(((L+1)*M,(L+1)*M))
        for j,op in enumerate(ops):
            U=matrix(M,op);H[(j+1)*M:(j+2)*M,j*M:(j+1)*M]=w[j]*U
            H[j*M:(j+1)*M,(j+1)*M:(j+2)*M]=w[j]*U.T
        ev,W=eigh(H);maxerr=0
        for t in [0,T/3,2*T/3,T,4*T/3,2*T]:
            actual=(W@(np.exp(-1j*t*ev)*W[0,:])).reshape(L+1,M)
            ps=V@(np.exp(-1j*t*v)*V[0,:]);expect=ps[:,None]*states
            maxerr=max(maxerr,float(np.max(abs(actual-expect))))
        assert maxerr<5e-12
        direct=maxerr
    return dict(label=label,M=M,tree_height=max(depth),L=L,clock_local_states_max=max(visits)+1,readout_T_times_J=T,alpha_clock=lam,plateau_lower_bound=1-math.exp(-L/8),max_clock_probability_residual=maxprob,direct_H_residual=direct,times=rows)

def memory():
    cases=[]
    for D,n in [(2,1),(3,1),(5,2)]:
        for k in [1,2,4,8,16,32,64,128]:
            N=k*n;trial=1
            while math.comb(trial+N-1,N)<D**k:trial+=1
            assert math.comb(trial+N-1,N)>=D**k
            assert trial==1 or math.comb(trial+N-2,N)<D**k
            cases.append(dict(D=D,n=n,k=k,N=N,minimum_storage_modes=trial,ratio=trial/k,capacity=math.comb(trial+N-1,N)))
    # exact entropy-density threshold at M~a*k, N=n*k by Stirling.
    from scipy.optimize import brentq
    slopes=[]
    for D,n in [(2,1),(3,1),(5,2)]:
        def entropy(a):return (a+n)*math.log(a+n)-a*math.log(a)-n*math.log(n)
        a=brentq(lambda a:entropy(a)-math.log(D),1e-12,100)
        slopes.append(dict(D=D,n=n,asymptotic_min_mode_ratio=a))
    # Single total excitation among successive vacuum/one-quantum records, rank K.
    one=[]
    for K in [4,10,32,80]:
        for M in [1,K//2,K]:
            C=M;D=K;Fcap=min(1,(C/D)**2)
            one.append(dict(K=K,M=M,one_excitation_dimension=K,storage_dimension=M,fidelity_upper_without_side_channel=Fcap))
    return dict(fixed_number=cases,asymptotic=slopes,single_excitation=one)

if __name__=='__main__':
    trials=[trial(ball(1,1),'1D radius1',True),trial(ball(1,2),'1D radius2',True),trial(ball(2,2),'2D radius2'),trial(ball(3,2),'3D radius2'),trial(ball(3,4),'3D radius4'),trial(w33(),'W33 incidence')]
    print(json.dumps(dict(trials=trials,memory=memory(),assertions_passed=True),indent=2))
