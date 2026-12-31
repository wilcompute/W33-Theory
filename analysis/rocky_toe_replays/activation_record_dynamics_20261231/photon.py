#!/usr/bin/env python3
"""Unbiased compact lift quadratic controls and independent tree rounding obstruction."""
import numpy as np, scipy.sparse as sp, itertools as it, math,json,collections
def graph(L):
    vs=list(it.product(range(L),repeat=3));idx={x:i for i,x in enumerate(vs)};edges=[]
    for x in vs:
        for a in range(3):
            y=list(x);y[a]=(y[a]+1)%L;edges.append((idx[x],idx[tuple(y)],a,x))
    N=len(vs);M=len(edges)
    D=sp.coo_matrix((np.tile([-1,1],M),(np.array([(a,b) for a,b,_,_ in edges]).ravel(),np.repeat(np.arange(M),2))),shape=(N,M)).tocsr()
    return vs,edges,D

def rounding(x,edges,D,rng,det=False,mode=None):
    # Fractional cycle rounding preserving integer divergence and sign.
    z=x.copy();lo=np.floor(x+1e-9);hi=np.ceil(x-1e-9);cost=np.sign(x)
    q=np.rint(D@x);trace=0.;fm=0.;cm2=0.;cm4=0.
    for step in range(len(x)+1):
        fractional=np.flatnonzero(abs(z-np.rint(z))>1e-8)
        if len(fractional)==0:break
        G={};emap={}
        for e in fractional:
            a,b,*_=edges[e];G.setdefault(a,[]).append(b);G.setdefault(b,[]).append(a);emap[frozenset((a,b))]=e
        # Walk without immediate backtracking until a vertex repeats; fractional degree>=2.
        a=next(iter(G));path=[a];seen={a:0}
        while True:
            b=next(v for v in G[a] if len(path)==1 or v!=path[-2])
            if b in seen:
                nodes=path[seen[b]:]+[b];cy=list(zip(nodes[:-1],nodes[1:]));break
            seen[b]=len(path);path.append(b);a=b
        # find_cycle gives ordered edges.
        es=[];sign=[]
        for a,b in cy:
            e=emap[frozenset((a,b))];es.append(e);sign.append(1 if edges[e][:2]==(a,b) else -1)
        es=np.array(es);sg=np.array(sign)
        dp=min(np.where(sg>0,hi[es]-z[es],z[es]-lo[es]))
        dm=min(np.where(sg>0,z[es]-lo[es],hi[es]-z[es]))
        assert min(dp,dm)>1e-9
        trace+=dp*dm*len(es);cm2+=dp*dm*len(es)**2;cm4+=dp*dm*len(es)**4
        if mode is not None:fm+=dp*dm*abs(np.dot(mode[es].conjugate(),sg))**2
        slope=np.dot(cost[es],sg)
        choose= (slope<=0) if det else (rng.random()<dm/(dp+dm))
        z[es]+=sg*(dp if choose else -dm)
    zz=np.rint(z).astype(int);assert np.max(abs(z-zz))<1e-7
    assert np.max(abs(D@zz-q))<1e-7 and np.all(zz>=lo-1e-8) and np.all(zz<=hi+1e-8)
    if det:assert abs(zz).sum()<=abs(x).sum()+1e-7
    return zz,dict(trace=trace,mode=fm,cycle2=cm2,cycle4=cm4)


def restore(x,n,L,edges,D,rng):
    N=L**3
    d=x.reshape(-1,3).sum(0)-n.reshape(-1,3).sum(0)
    w=np.rint(d/L).astype(int);assert np.max(abs(d/L-w))<1e-8
    extra=np.zeros(len(n),dtype=int)
    for i in range(3):
        q,r=divmod(abs(w[i]),L**2)
        cols=np.full(L**2,q,dtype=int)
        if r:cols[rng.choice(L**2,r,replace=False)]+=1
        cols*=np.sign(w[i])
        for e,(_,_,a,site) in enumerate(edges):
            if a==i:
                j,k=[j for j in range(3) if j!=i];extra[e]=cols[site[j]*L+site[k]]
    nstar=n+extra
    assert np.max(abs(D@extra))<1e-9
    assert np.max(abs(nstar.reshape(-1,3).sum(0)-x.reshape(-1,3).sum(0)))<1e-8
    expected=np.tile(d/N,N)
    return nstar,extra-expected

def sample_rounding(L,scale,ntrials=500):
    vs,edges,D=graph(L);N=L**3;rng=np.random.default_rng(22)
    A=rng.normal(size=(3,L,L,L))*scale
    B=np.stack([np.roll(A[(i+2)%3],-1,axis=(i+1)%3)-A[(i+2)%3]-np.roll(A[(i+1)%3],-1,axis=(i+2)%3)+A[(i+1)%3] for i in range(3)])
    B=np.stack([np.roll(B[i],-1,axis=i) for i in range(3)])
    B=(B+np.pi)%(2*np.pi)-np.pi;bf=np.moveaxis(B,0,-1).ravel()
    s=np.moveaxis(np.sin(B),0,-1).ravel();d=(D@s).reshape((L,)*3)
    w=2*np.pi*np.fft.fftfreq(L);lam=sum(np.reshape(4*np.sin(w/2)**2,[L if i==j else 1 for i in range(3)]) for j in range(3))
    pot=np.fft.ifftn(np.divide(np.fft.fftn(d),lam,out=np.zeros_like(np.fft.fftn(d)),where=lam>0)).real
    proj=D.T@pot.ravel()+np.tile(s.reshape(-1,3).mean(0),N)
    x=-(proj+bf-s)/(2*np.pi);target=s-proj
    assert np.max(abs(D@x-np.rint(D@x)))<1e-10
    f=np.array([np.exp(2j*np.pi*site[0]/L)/np.sqrt(N) if a==1 else 0 for _,_,a,site in edges])
    cov=[];stars=[];base=[];pred=[];cycle=[]
    for _ in range(ntrials):
        n,stats=rounding(x,edges,D,rng,mode=f);ns,eta=restore(x,n,L,edges,D,rng)
        err=ns-x;assert np.max(abs(D@err))<1e-8
        cov.append([np.dot(err,err),abs(np.vdot(f,err))**2,np.dot(eta,eta)])
        stars.append(bf+2*np.pi*ns);base.append([np.dot(n-x,n-x),abs(np.vdot(f,n-x))**2])
        pred.append([stats['trace'],stats['mode']]);cycle.append([stats['cycle2'],stats['cycle4']])
    xx=np.asarray(stars)-target
    exact_frac=np.sum((x-np.floor(x))*(np.ceil(x)-x))
    assert np.mean(np.array(cov)[:,0])<=3*np.sum(abs(x))+1e-8
    return dict(L=L,scale=scale,trials=ntrials,x_l1=float(abs(x).sum()),x_fracvar=float(exact_frac),
        integer_noise_trace=float(np.mean(np.array(cov)[:,0])),trace_upper=float(3*abs(x).sum()),mean_B_error_rms=float(np.sqrt(np.mean(xx.mean(0)**2))),
        exact_base_martingale_trace=float(np.mean(np.array(pred)[:,0])),observed_base_trace=float(np.mean(np.array(base)[:,0])),
        base_mode_pred=float(np.mean(np.array(pred)[:,1])),base_mode_observed=float(np.mean(np.array(base)[:,1])),
        restored_mode_observed=float(np.mean(np.array(cov)[:,1])),restoration_trace=float(np.mean(np.array(cov)[:,2])),
        weighted_cycle_moments=np.mean(cycle,axis=0).tolist())

def tree_tests(L,seed):
    vs,edges,D=graph(L);N=L**3;index={x:i for i,x in enumerate(vs)};rng=np.random.default_rng(seed)
    # random spanning tree by Kruskal with shuffled edges.
    pp=list(range(N));sz=[1]*N
    def root(x):
        while pp[x]!=x:
            pp[x]=pp[pp[x]];x=pp[x]
        return x
    T=[[] for _ in vs];selected=set()
    for e in rng.permutation(len(edges)):
        a,b,i,site=edges[e];x,y=root(a),root(b)
        if x==y:continue
        if sz[x]<sz[y]:x,y=y,x
        pp[y]=x;sz[x]+=sz[y];T[a].append((b,e,1));T[b].append((a,e,-1));selected.add(e)
    assert len(selected)==N-1
    # tree path sums from origin; LCA by binary parent lift
    p=np.full(N,-1,dtype=int);dep=np.zeros(N,dtype=int);vsum=np.zeros((N,3),dtype=int)
    q=collections.deque([0]);p[0]=0
    while q:
        a=q.popleft()
        for b,e,sign in T[a]:
            if p[b]>=0:continue
            p[b]=a;dep[b]=dep[a]+1;vsum[b]=vsum[a];vsum[b,edges[e][2]]+=sign;q.append(b)
    anc=[p]
    for i in range(1,int(dep.max()).bit_length()+1):anc.append(anc[-1][anc[-1]])
    def lca(a,b):
        if dep[a]<dep[b]:a,b=b,a
        d=int(dep[a]-dep[b]);bit=0
        while d:
            if d&1:a=anc[bit][a]
            d>>=1;bit+=1
        if a!=b:
            for i in range(len(anc)-1,-1,-1):
                if anc[i][a]!=anc[i][b]:a,b=anc[i][a],anc[i][b]
            a=p[a]
        return int(a)
    stretches=[];norm=[]
    for e,(a,b,i,site) in enumerate(edges):
        dist=int(dep[a]+dep[b]-2*dep[lca(a,b)]);stretches.append(dist)
        if e not in selected:
            h=vsum[a]-vsum[b];h=h.copy();h[i]+=1
            val=dist+1-float(h@h)/N;norm.append(val)
            assert val>=.5*min(dist,L)-1e-9
    stretches=np.array(stretches).reshape(L,L,L,3)
    scales=[]
    r=8
    while r<=L//4:
        # every translated xy square has a witness edge of tree stretch >=r/4
        mx=np.zeros((L,)*3,dtype=int)
        for j in range(r):
            mx=np.maximum(mx,np.roll(stretches[:,:,:,0],-j,axis=0))
            mx=np.maximum(mx,np.roll(np.roll(stretches[:,:,:,0],-j,axis=0),-r,axis=1))
            mx=np.maximum(mx,np.roll(stretches[:,:,:,1],-j,axis=1))
            mx=np.maximum(mx,np.roll(np.roll(stretches[:,:,:,1],-j,axis=1),-r,axis=0))
        assert np.min(mx)>=r/4
        cnt=int(np.sum(stretches>=r/4));assert cnt>=N/(2*r)
        scales.append(dict(r=r,min_square_witness=int(mx.min()),tail_count=cnt,lower=N/(2*r)))
        r*=2
    return dict(L=L,seed=seed,mean_stretch=float(stretches.mean()),projected_chord_trace_per_vertex=float(sum(norm)/N),scales=scales)
if __name__=='__main__':
    print(json.dumps(dict(rounding=[sample_rounding(L,s,n) for L,s,n in [(3,.3,350),(3,1.0,350),(4,.6,200)]],
      trees=[tree_tests(L,31) for L in [4,8,16,32,64]]),indent=2))
