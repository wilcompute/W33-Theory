import itertools as it, math,json
import numpy as np
from scipy.linalg import eigh
from scipy.special import logsumexp

def graph(shape):
    pts=list(it.product(*[range(x) for x in shape]));n=len(pts);ix={p:i for i,p in enumerate(pts)};edges=[];loops=[]
    for p in pts:
        for d in range(len(shape)):
            v=list(p);v[d]+=1
            if tuple(v) in ix:edges.append((ix[p],ix[tuple(v)]))
    for p in pts:
        for d,e in it.combinations(range(len(shape)),2):
            if p[d]+1>=shape[d] or p[e]+1>=shape[e]:continue
            a=list(p);a[d]+=1;b=list(a);b[e]+=1;c=list(p);c[e]+=1
            path=[ix[p],ix[tuple(a)],ix[tuple(b)],ix[tuple(c)],ix[p]]
            f=np.zeros(len(edges),int)
            for i,j in zip(path,path[1:]):
                if (i,j) in edges:f[edges.index((i,j))]=1
                else:f[edges.index((j,i))]=-1
            loops.append(f)
    B=np.zeros((n,len(edges)),int);adj=[[] for _ in pts]
    for j,(u,v) in enumerate(edges):B[u,j]=1;B[v,j]=-1;adj[u].append((v,j,-1));adj[v].append((u,j,1))
    pa={0:None};order=[0]
    for u in order:
        for v,j,s in adj[u]:
            if v not in pa:pa[v]=(u,j,s);order.append(v)
    def part(q):
        q=np.array(q,int);f=np.zeros(len(edges),int)
        for v in reversed(order[1:]):
            u,j,s=pa[v];f[j]=s*q[v];q[u]+=q[v]
        assert q[0]==0
        return f
    free=[j for j in range(len(edges)) if j not in {a[1] for a in pa.values() if a}]
    g=[]
    for j in free:
        f=part(-B[:,j]);f[j]=1;g.append(f)
    g=np.array(g,int).reshape(len(free),len(edges))
    assert not np.any(B@g.T)
    assert not np.any(B@np.array(loops).reshape(len(loops),len(edges)).T)
    return n,edges,B,loops,part,g

def onelink(M,b):
    x=math.exp(-b);p=np.array([x,1,x])/(1+2*x);v=p[0]+p[2];a=np.array([1.]);u=np.array([0.])
    for _ in range(M):u=np.convolve(u,p)+np.convolve(a,p*np.array([1,0,1]));a=np.convolve(a,p)
    assert abs(a.sum()-1)<1e-12 and abs(u.sum()-M*v)<1e-10
    return a,u/a,v

def fluxes(M,g,part,chunk=100000):
    base=2*M+1;r=len(g);tot=base**r;rad=base**np.arange(r,dtype=np.int64)
    for start in range(0,tot,chunk):
        ids=np.arange(start,min(start+chunk,tot),dtype=np.int64)
        coef=(ids[:,None]//rad)%base-M
        a=coef@g+part
        yield a[np.max(abs(a),axis=1)<=M]

def sector(M,g,part,p,u):
    z=nu=0.;count=0
    for es in fluxes(M,g,part):
        ii=es+M;w=np.prod(p[ii],axis=1);z+=sum(w);nu+=np.dot(w,u[ii].sum(1));count+=len(es)
    return z,nu/z,count

def clt(shape,Ms):
    n,edges,B,loops,part,g=graph(shape);L=B@B.T;Lp=np.linalg.pinv(L,hermitian=True);q=np.zeros(n,int);q[0]=1;q[-1]=-1;res=float(q@Lp@q)
    rows=[]
    for M in Ms:
        charge=round(math.sqrt(M));s=charge*q
        for b in [.3,1.,2.]:
            p,u,v=onelink(M,b);z0,u0,c0=sector(M,g,part(np.zeros(n,int)),p,u);zq,uq,cq=sector(M,g,part(s),p,u)
            F=-math.log(zq/z0);E=uq-u0;G=res*charge**2/(2*M*v);GE=(1-v)*G
            rows.append(dict(M=M,betaJ=b,charge=charge,flux_counts=[c0,cq],surprisal=F,energy_difference=E,gaussian_surprisal=G,gaussian_energy=GE,relative_surprisal_error=abs(F/G-1),relative_energy_error=abs(E/GE-1)))
    return dict(shape=shape,vertices=n,edges=len(edges),effective_resistance=res,rows=rows)

def finite_quantum(shape):
    n,edges,B,loops,part,g=graph(shape);fs=[];maps=[]
    for v in range(n):
        q=np.zeros(n,int);q[0]+=1;q[v]-=1;es=np.concatenate(list(fluxes(1,g,part(q))),axis=0);assert np.all(es@B.T==q)
        fs.append(es);maps.append({tuple(e):i for i,e in enumerate(es)})
    offsets=np.r_[0,np.cumsum([len(e) for e in fs])];N=int(offsets[-1]);E=np.concatenate([np.sum(e**2,axis=1) for e in fs]);C=np.zeros((N,N));T=C.copy()
    for v,es in enumerate(fs):
        for j,e in enumerate(es):
            for f in loops:
                ep=e+f;k=maps[v].get(tuple(ep))
                if k is not None:C[offsets[v]+j,offsets[v]+k]=C[offsets[v]+k,offsets[v]+j]=-1
    count=0
    for ell,(v,w) in enumerate(edges):
        for j,e in enumerate(fs[v]):
            ep=e.copy();ep[ell]+=1;k=maps[w].get(tuple(ep))
            if k is not None:
                assert np.all(B@(ep-e)==B[:,ell]);T[offsets[v]+j,offsets[w]+k]=T[offsets[w]+k,offsets[v]+j]=-1;count+=1
    info=dict(shape=shape,states=N,sector_dimensions=np.diff(offsets).tolist(),gauge_covariant_link_transitions=count,tests=[])
    for t in [0.,.35]:
        H=np.diag(E)+t*C;Hv=H+.3*T;Es=[eigh(H[offsets[v]:offsets[v+1],offsets[v]:offsets[v+1]],eigvals_only=True) for v in range(n)]
        lam,V=eigh(Hv)
        for b in [.2,1.,5.]:
            F=np.array([-logsumexp(-b*e)/b for e in Es]);F-=F[0];rho=(V*(np.exp(-b*(lam-lam[0]))/sum(np.exp(-b*(lam-lam[0])))))@V.T
            r=np.array([np.trace(rho[offsets[v]:offsets[v+1],offsets[v]:offsets[v+1]]) for v in range(n)])
            diagF=-np.log(r/r[0])/b
            # An undressed partial-trace off-diagonal requires identical flux configurations at unequal charge positions. Impossible by Gauss.
            assert all(not set(maps[v]).intersection(maps[w]) for v,w in it.combinations(range(n),2))
            info['tests'].append(dict(loop_t=t,betaJ=b,static_mean_force=F.tolist(),static_ground_shift=[float(e[0]-Es[0][0]) for e in Es],full_mobile_mean_force=diagF.tolist(),dressed_hopping_expectation=float(np.sum(rho*T.T)),undressed_matter_coherence=0.))
    # Reciprocal static Kubo susceptibility and retarded cross-response for a genuine
    # closed matter+flux Hamiltonian; perturb via an addressed charge or field observable.
    H=np.diag(E)+.35*C+.3*T; lam,V=eigh(H);b=1.;p=np.exp(-(lam-lam[0]));p/=sum(p)
    distance=np.array([sum(pt) for pt in it.product(*[range(x) for x in shape])])
    A=np.repeat(distance,np.diff(offsets));X=V.T@(A[:,None]*V);Y=V.T@(E[:,None]*V)
    delta=lam[None,:]-lam[:,None];pd=p[:,None]-p[None,:]
    near=abs(delta)<1e-9;W=np.divide(pd,delta,out=np.zeros_like(delta),where=~near);W[near]=np.broadcast_to(p[:,None],W.shape)[near]
    chi=float(np.sum(W*X*Y.T)-np.dot(p,X.diagonal())*np.dot(p,Y.diagonal()))
    def expect(shift,obs):
        e,v=eigh(H+np.diag(shift));prob=np.exp(-(e-e[0]));prob/=sum(prob);return float(np.dot(prob,np.sum(obs[:,None]*v*v,axis=0)))
    h=1e-4;fdAB=(expect(-h*E,A)-expect(h*E,A))/(2*h);fdBA=(expect(-h*A,E)-expect(h*A,E))/(2*h)
    assert max(abs(chi-fdAB),abs(chi-fdBA))<1e-7
    ts=[.2,.7,1.5];response=[]
    for t in ts:
        k=1j*np.sum(pd*X*Y.T*np.exp(-1j*delta*t));kr=1j*np.sum(pd*Y*X.T*np.exp(-1j*delta*t));assert abs(k-kr)<1e-10 and abs(k.imag)<1e-10;response.append(float(k.real))
    info['cross_response']=dict(static_chi=chi,fdAB=fdAB,fdBA=fdBA,times=ts,retarded=response)
    return info

def lattice():
    out=[]
    for L in [16,32,64,128]:
        k=4*np.sin(np.pi*np.arange(L)/L)**2;D=k[:,None,None]+k[None,:,None]+k[None,None,:];D[0,0,0]=np.inf
        G=np.fft.ifftn(1/D).real
        rr=[r for r in [1,2,4,8,16] if r+1<L//2]
        out.append(dict(L=L,force_ratios=[float(4*np.pi*r*(r+1)*(G[r,0,0]-G[r+1,0,0])) for r in rr],r=rr,origin_green=float(G[0,0,0])))
    return out
if __name__=='__main__':
    print(json.dumps(dict(replica_controls=[clt([2,2],[1,4,16,64,256]),clt([2,3],[1,4,16,64]),clt([2,2,2],[1,4,9])],coherent_controls=[finite_quantum([2,2]),finite_quantum([2,3]),finite_quantum([2,2,2])],periodic_green=lattice()),indent=2))
