"""Local battery preparation, cooling and passive-memory no-go; standalone NumPy/SciPy."""
import numpy as np
from scipy.linalg import eigh,expm
from scipy.special import gammaln,comb
from math import sqrt,pi
import json
def occ(n,M):
    if n==1:return [(M,)]
    return [(m,)+x for m in range(M+1) for x in occ(n-1,M-m)]
def annih(n,M):
    b0,b1=occ(n,M),occ(n,M-1); ix={x:j for j,x in enumerate(b1)}
    a=np.zeros((n,len(b1),len(b0)))
    for i in range(n):
        for j,o in enumerate(b0):
            if o[i]:
                l=list(o);l[i]-=1;a[i,ix[tuple(l)],j]=sqrt(o[i])
    return b0,a
def cond(n,M,b):
    return np.exp(.5*(gammaln(M+1)-np.sum(gammaln(np.asarray(b)+1),axis=1)-M*np.log(n)))
def make(n,M,graph='path'):
    b,a=annih(n,M);v=cond(n,M,b);d=len(b)
    edges=[(i,i+1) for i in range(n-1)]
    if graph=='cycle' and n>2:edges.append((n-1,0))
    eps=2/(M+1)
    L=[];K=[]
    for i,j in edges:
        l=(a[i]+a[j]).T@(a[i]-a[j])/2
        k=eps*l
        ev,U=eigh(np.eye(d)-k.T@k)
        assert ev[0]>=-1e-10
        q=(U*np.sqrt(np.maximum(ev,0)))@U.T
        assert np.linalg.norm(q.T@q+k.T@k-np.eye(d))<1e-10
        assert np.linalg.norm(k@v)<1e-10 and np.linalg.norm(q@v-v)<1e-10
        # local number commutation; dilation exact in reached finite sector
        C=np.diag([o[i]+o[j] for o in b])
        assert np.linalg.norm(C@k-k@C)<1e-10 and np.linalg.norm(C@q-q@C)<1e-10
        L.append(l);K.append([q,k])
    return b,a,v,edges,L,K
def apply(rho,K,adj=False):
    return sum((k.T@rho@k if adj else k@rho@k.T) for p in K for k in p)/len(K)
def cooling(n,M,graph):
    b,a,v,edges,L,K=make(n,M,graph);d=len(b);P=np.outer(v,v)
    # adjoint reachability frame by successive L† products; orthonormalize spans.
    W=v[:,None];ranks=[1]
    for step in range(M):
        X=np.column_stack([W]+[l.T@W for l in L])
        U,s,_=np.linalg.svd(X,full_matrices=False)
        W=U[:,s>1e-10];ranks.append(W.shape[1])
    assert ranks[-1]==d
    A=P.copy()
    for step in range(M):A=apply(A,K,True)
    evals=eigh((A-P+(A-P).T)/2,eigvals_only=True)
    assert abs(evals[0])<1e-9 and evals[1]>1e-12
    delta=float(evals[1])
    product=tuple([M//n+(i<M%n) for i in range(n)])
    q=np.eye(d)[b.index(product)]
    init=[np.outer(q,q),np.eye(d)/d]
    rows=[]
    for label,rho in zip(['number_product','maximally_mixed'],init):
        f0=float(v@rho@v); f=f0; snaps=[dict(step=0,f=f0)]
        for t in range(1,301):
            rho=apply(rho,K)
            new=float(v@rho@v)
            assert new>=f-1e-10 and abs(np.trace(rho)-1)<1e-9
            f=new
            if t in [M,10,25,50,100,200,300]:
                bound=1-(1-f0)*(1-delta)**(t//M)
                assert f>=bound-1e-9
                snaps.append(dict(step=t,f=f,certified_lower=bound))
        rows.append(dict(label=label,snapshots=snaps))
    return dict(n=n,M=M,graph=graph,d=d,ranks=ranks,delta=delta,rows=rows)
def refill(n,M,steps=100):
    # Start old M condensate; add one work quantum probabilistically, then local cooling in M+1 sector.
    b0=occ(n,M);v0=cond(n,M,b0);b,a,v,e,L,K=make(n,M+1,'path')
    rho=sum(np.outer(A.T@v0,A.T@v0) for A in a)/(M+n)
    f=float(v@rho@v); assert abs(f-(M+1)/(M+n))<1e-10
    NW=sum(a)/sqrt(n);nr=float(np.trace((NW.T@NW)@rho))
    assert abs((nr+1)/(M+n+1)-(M+1)/(M+n))<1e-10
    row=[dict(step=0,fidelity=f,condensate_fraction=nr/(M+1))]
    for t in range(1,steps+1):
        rho=apply(rho,K)
        if t in [1,10,25,50,100]:
            row.append(dict(step=t,fidelity=float(v@rho@v),condensate_fraction=float(np.trace((NW.T@NW)@rho))/(M+1)))
    return dict(n=n,M_before=M,rows=row)
# Balanced weighted rooted tree with unary padding.
def tree(n):
    depth=int(np.ceil(np.log2(n))); nodes=[]
    def add(count,l):
        i=len(nodes);nodes.append((count,l,[]))
        if l<depth:
            children=[count] if count==1 else [count//2,count-count//2]
            for q in children:nodes[i][2].append(add(q,l+1))
        return i
    add(n,0);H=np.zeros((len(nodes),len(nodes)));W=np.zeros((len(nodes),depth+1))
    J=[]
    for i,(count,l,children) in enumerate(nodes):
        W[i,l]=sqrt(count/n)
        for j in children:
            t=sqrt((l+1)*(depth-l));H[i,j]=H[j,i]=t*sqrt(nodes[j][0]/count)
            J.append(abs(H[i,j]))
    T=np.diag([sqrt((k+1)*(depth-k)) for k in range(depth)],1);T+=T.T
    assert np.linalg.norm(H@W-W@T)<1e-10 and np.linalg.norm(W.T@W-np.eye(depth+1))<1e-10
    ev,U=eigh(H);z=U@(np.exp(-1j*ev*pi/2)*(U.T@W[:,0]))
    f=abs(np.vdot(W[:,-1],z))**2
    assert f>1-1e-10
    return dict(n=n,depth=depth,nodes=len(nodes),max_edge=max(J),residual=float(np.linalg.norm(H@W-W@T)),single_transfer_fidelity=float(f),many_transfer_fidelity_1024=float(f**1024))
# Time average no-go for real H, integer eigenvalues so quadrature over one period exact.
rng=np.random.default_rng(512)
def passive():
    out=[]
    for n in [3,7,16]:
        for M in [1,2,4,16]:
            bound=comb(2*M,M)/4**M
            for sample in range(4):
                U,_=np.linalg.qr(rng.normal(size=(n,n))); ev=np.arange(n)
                a=U[0]*U[1];ts=np.arange(2*M*(n-1)+2)*2*pi/(2*M*(n-1)+2)
                p=abs(np.exp(-1j*ts[:,None]*ev)@a)**2
                val=np.mean(p**M)
                assert val<=bound+1e-12
                out.append(dict(n=n,M=M,sample=sample,average=float(val),bound=float(bound)))
    return out
# Local known-number aggregate, passive spread, full number-preserving Fock unitaries.
def local_history(n,M,Dtail=32):
    b,a=annih(n,M);d=len(b);ix={z:k for k,z in enumerate(b)}
    o=[M//n+(i<M%n) for i in range(n)];v0=np.eye(d)[:,ix[tuple(o)]]
    # cursor starts right, moves left; local transposition aggregates known occupation.
    gates=[];locs=[n-1];label='collect'
    for i in range(n-2,-1,-1):
        U=np.eye(d)
        if o[i+1]:
            old=(o[i],o[i+1]);new=(sum(old),0)
            for k,z in enumerate(b):
                if (z[i],z[i+1])==old:
                    zz=list(z);zz[i],zz[i+1]=new;l=ix[tuple(zz)]
                    U[k,k]=U[l,l]=0;U[k,l]=U[l,k]=1
            o[i]+=o[i+1];o[i+1]=0
        gates.append(U);locs.append(i)
    for i in range(n-1):
        theta=np.arccos(1/sqrt(n-i));G=a[i+1].T@a[i]-a[i].T@a[i+1]
        gates.append(expm(theta*G));locs.append(i+1)
    states=[v0]
    for U in gates:
        assert np.linalg.norm(U.T@U-np.eye(d))<1e-9
        states.append(U@states[-1])
    v=cond(n,M,b);fid=abs(v@states[-1])**2
    assert fid>1-1e-10
    K=len(gates);T=K+Dtail # exact history vertices 0..T
    gates+= [np.eye(d)]*Dtail;states+= [states[-1]]*Dtail
    # Verify full local clock block identity on invariant history for every edge/column.
    edge=np.sqrt(np.arange(1,T+1)*(T-np.arange(T)))/(T+1)
    res=max(np.linalg.norm(U@x-y)+np.linalg.norm(U.T@y-x) for U,x,y in zip(gates,states,states[1:]))
    # independent actual history reduced-data overlap at central plateau and time average lower bound
    rows=[]
    for f in [.15,.25,.35,.5,.65,.75,.85]:
        p=np.sin(pi*f)**2
        probs=comb(T,np.arange(T+1))*p**np.arange(T+1)*(1-p)**(T-np.arange(T+1))
        F=sum(q*abs(v@x)**2 for q,x in zip(probs,states));lb=sum(probs[K:])
        assert F>=lb-1e-10
        rows.append(dict(frac=f,fidelity=float(F),bound=float(lb)))
    # Full local replenishment: inverse split, fuse one supplied work boson at root, forward split.
    spread=gates[n-1:2*(n-1)]
    mstate=states[-1]
    for U in reversed(spread):mstate=U.T@mstate
    assert abs(mstate[ix[(M,)+(0,)*(n-1)]])>1-1e-10
    bnew,anew=annih(n,M+1);x=np.eye(len(bnew))[:,bnew.index((M+1,)+(0,)*(n-1))]
    # local exact transposition of |M_root,1_supply> with |M+1_root,0_supply> assumed; verify number count
    for i in range(n-1):
        theta=np.arccos(1/sqrt(n-i));x=expm(theta*(anew[i+1].T@anew[i]-anew[i].T@anew[i+1]))@x
    rf=abs(cond(n,M+1,bnew)@x)**2
    assert rf>1-1e-10
    return dict(n=n,M=M,d=d,prep_steps=K,tail=Dtail,full_dim=(T+1)*d,unitary_history_residual=float(res),prepared_fidelity=float(fid),refilled_fidelity=float(rf),rows=rows)
cool=[cooling(n,M,g) for n,M in [(2,3),(3,2),(3,4),(4,3),(5,3),(7,2)] for g in ['path','cycle']]
ref=[refill(n,M) for n,M in [(3,2),(3,4),(4,3),(5,2)]]
tre=[tree(n) for n in [3,7,10,16,28,64]]
hist=[local_history(n,M,T) for n,M in [(3,3),(4,4),(5,3),(7,2)] for T in [32,128]]
print(json.dumps(dict(cooling=cool,refill=ref,tree=tre,passive=passive(),history=hist),separators=(',',':')))
