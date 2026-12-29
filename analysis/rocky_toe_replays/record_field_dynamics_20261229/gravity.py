import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.sparse.csgraph import connected_components
from collections import deque, Counter
from itertools import combinations
import json, math

def inv3(A):
    A=np.concatenate([A.copy()%3,np.eye(len(A),dtype=int)],axis=1)
    n=len(A)
    for i in range(n):
        j=next(j for j in range(i,n) if A[j,i])
        A[[i,j]]=A[[j,i]]; A[i]=A[i]*int(A[i,i])%3
        for j in range(n):
            if j!=i: A[j]=(A[j]-A[j,i]*A[i])%3
    return A[:,n:]

def graph(n,T):
    slopes=[]
    for ids in combinations(range(n),n//2):
        s=np.zeros(n,dtype=int); s[list(ids)]=1; slopes.append(tuple(s))
    states=[(a,s) for a in range(T) for s in slopes]
    index={s:i for i,s in enumerate(states)}; edges=[]
    for v,(a,s) in enumerate(states):
        for i in range(n):
            if s[(i-1)%n]!=0 or s[i]!=1:continue
            t=list(s); t[(i-1)%n],t[i]=1,0
            w=index[((a+(i==0))%T,tuple(t))]
            edges.append((v,w,i))
    forward=np.bincount([e[0] for e in edges],minlength=len(states))
    back=np.bincount([e[1] for e in edges],minlength=len(states))
    assert np.array_equal(forward,back)
    assert abs(float(np.mean(forward+back))-n*n/(2*(n-1)))<1e-13
    return states,index,edges,forward+back

def gates(n,kind='SUM'):
    A=[]
    for i in range(n):
        G=np.eye(n,dtype=int)
        if kind=='SUM':G[(i+1)%n,i]=1
        else:G[[i,(i+1)%n]]=G[[(i+1)%n,i]]
        A.append(G)
    F=np.eye(n,dtype=int)
    for i in list(range(0,n,2))+list(range(1,n,2)): F=A[i]@F%3
    return A,F

def holonomy(n,T):
    states,index,edges,deg=graph(n,T);A,F=gates(n)
    root=index[(0,tuple(1-i%2 for i in range(n)))]
    # base heights 0,1,0,1..., hence s_i=1,0,1,0...
    adj=[[] for _ in states]
    for v,w,i in edges:
        adj[v].append((w,i,1));adj[w].append((v,i,-1))
    Ai=[inv3(g) for g in A];Ft=np.linalg.matrix_power(F,T)%3
    W={root:np.eye(n,dtype=int)};a={root:0};todo=deque([root])
    while todo:
        v=todo.popleft()
        for w,i,d in adj[v]:
            if w in W:continue
            W[w]=(A[i] if d==1 else Ai[i])@W[v]%3
            a[w]=a[v]+d*(i==0);todo.append(w)
    assert len(W)==len(states)
    Wi={v:inv3(w) for v,w in W.items()}; hist=Counter()
    for v,w,i in edges:
        k=a[v]+(i==0)-a[w];assert k%T==0;k//=T
        P=np.eye(n,dtype=int)
        for _ in range(abs(k)):P=(Ft if k>=0 else inv3(Ft))@P%3
        assert np.array_equal(Wi[w]@A[i]@W[v]%3,P)
        hist[k]+=1
    # Long legal history: synchronized layer order is reachable for T rounds; base data transport grows.
    return dict(n=n,T=T,vertices=len(states),forward_edges=len(edges),winding_hist=dict(hist),
                synchronized_readout=2/math.comb(n,n//2),degree_mean=float(np.mean(deg)))

def lap(n,T,theta):
    states,index,edges,deg=graph(n,T);D=len(states);p=theta/(n*T)
    v=np.array([e[0] for e in edges]);w=np.array([e[1] for e in edges])
    L=sp.diags(deg.astype(complex))+sp.coo_matrix((np.full(len(v),-np.exp(1j*p)),(w,v)),shape=(D,D))+sp.coo_matrix((np.full(len(v),-np.exp(-1j*p)),(v,w)),shape=(D,D))
    return L.tocsr(),deg

def eiglow(L):
    if L.shape[0]<80:return np.linalg.eigvalsh(L.toarray())[:2]
    return np.sort(eigsh(L,k=2,which='SA',tol=2e-11,v0=np.random.default_rng(4).normal(size=L.shape[0]),return_eigenvectors=False))

def spec(n,T):
    L,d=lap(n,T,0.);g=float(eiglow(L)[1]);mean=float(np.mean(d));var=float(np.var(d));ks=[]
    for theta in [.02,.1,.3,.7,np.pi]:
        L,d=lap(n,T,theta);e=max(0.,float(eiglow(L)[0]));p=theta/(n*T);upper=mean*(1-np.cos(p))
        boundgap=g-np.max(d)*abs(1-np.exp(1j*p))-upper
        lower=max(0.,upper-var*(1-np.cos(p))**2/boundgap) if boundgap>0 else 0.
        predicted=theta**2/(4*(n-1)*T*T)
        assert lower-1e-8<=e<=upper+1e-8
        ks.append(dict(theta=theta,energy=e,quadratic=predicted,ratio=e/predicted,lower=float(lower),upper=float(upper),boundgap=float(boundgap)))
    assert abs(ks[0]['ratio']-1)<.001
    return dict(n=n,T=T,untwisted_gap=g,mean_degree=mean,degree_variance=var,theta=ks)

def full(n=4,T=1):
    states,index,edges,d=graph(n,T);A,F=gates(n);D=3**n
    x=np.indices((3,)*n).reshape(n,-1);w=3**np.arange(n-1,-1,-1)
    perm=[w@(g@x%3) for g in A]
    a=[];b=[]
    for v,u,i in edges:
        a.extend(v*D+np.arange(D)); b.extend(u*D+perm[i])
    mat=sp.coo_matrix((np.ones(2*len(a),dtype=float),(a+b,b+a)),shape=(len(states)*D,len(states)*D)).tocsr()
    L=sp.diags(np.repeat(d,D))-mat;null=connected_components(mat,directed=False,return_labels=False)
    p=w@(np.linalg.matrix_power(F,T)@x%3);seen=set();cycles=Counter()
    for j in range(D):
        if j in seen:continue
        k=j;l=0
        while k not in seen:seen.add(k);k=int(p[k]);l+=1
        cycles[l]+=1
    assert null==sum(cycles.values())
    actual=np.linalg.eigvalsh(L.toarray());pred=[]
    for l,m in cycles.items():
        for j in range(l):
            theta=2*np.pi*j/l; LI,_=lap(n,T,theta)
            pred.extend(list(np.linalg.eigvalsh(LI.toarray()))*m)
    error=float(np.max(np.abs(actual-np.sort(pred)))); assert error<1e-9
    return dict(n=n,T=T,full_dimension=L.shape[0],kernel_dimension=null,matter_dimension=D,cycles=dict(cycles),full_spectrum_residual=error)

def propagation(n=20):
    _,F=gates(n,'SWAP')
    r=[];P=np.eye(n,dtype=int)
    for tick in range(1,n//4+1):
        P=F@P%3;assert np.all(P.sum(0)==1) and np.all(P.sum(1)==1)
        dst=int(np.argmax(P[:,0]));d=min(dst,n-dst);assert d==2*tick
        r.append(dict(tick=tick,wire_destination=dst,graph_distance=d))
    return r

def weighted(n,T,theta,rates,gauge='harmonic'):
    states,index,edges,deg=graph(n,T);D=len(states)
    v=np.array([e[0] for e in edges]);w=np.array([e[1] for e in edges]);i=np.array([e[2] for e in edges])
    r=np.array(rates);q=r[i]
    a=1/(T*r*np.sum(1/r)) if gauge=='harmonic' else np.ones(n)/(n*T)
    p=theta*a[i];d=np.bincount(v,weights=q,minlength=D)+np.bincount(w,weights=q,minlength=D)
    L=sp.diags(d.astype(complex))+sp.coo_matrix((-q*np.exp(1j*p),(w,v)),shape=(D,D))+sp.coo_matrix((-q*np.exp(-1j*p),(v,w)),shape=(D,D))
    return L.tocsr(),a

def rate_cases():
    out=[]
    for n,T,rates in [(4,2,[1,.1,2,3]),(6,3,[1,2,3,.01,2,1]),(8,2,[.2,.5,1,.7,3,.1,2,.3])]:
        pred=n/(2*(n-1)*T*T*sum(1/r for r in rates))
        rows=[]
        for theta in [.01,.05,.2,1.,np.pi]:
            L,a=weighted(n,T,theta,rates);e=float(eiglow(L)[0]);Lu,_=weighted(n,T,theta,rates,'uniform');eu=float(eiglow(Lu)[0]); assert abs(e-eu)<1e-9
            rows.append(dict(theta=theta,energy=e,predicted=pred*theta**2/2,ratio=e/(pred*theta**2/2),gauge_energy_residual=abs(e-eu)))
        assert abs(rows[0]['ratio']-1)<.001
        out.append(dict(n=n,T=T,rates=rates,curvature=pred,harmonic_phases=a.tolist(),theta=rows))
    return out

def reciprocal_rate(n=6,T=2):
    # Equal bare rates except one optional weak link, coherently controlled by a two-level geometric register.
    strong=np.ones(n);weak=strong.copy();weak[0]=.05
    mix=.006;ans=[]
    for theta in [0,.4,1.0,2.,np.pi]:
        H0,_=weighted(n,T,theta,strong,'uniform');H1,_=weighted(n,T,theta,weak,'uniform');m=H0.shape[0];I=np.eye(m)
        E0,V0=np.linalg.eigh(H0.toarray());E1,V1=np.linalg.eigh(H1.toarray())
        coupling=-mix*np.vdot(V0[:,0],V1[:,0]);K=np.array([[E0[0],coupling],[coupling.conjugate(),E1[0]]]);vals,vecs=np.linalg.eigh(K)
        H=np.block([[H0.toarray(),-mix*I],[-mix*I,H1.toarray()]])
        E,V=np.linalg.eigh(H);p=float(np.sum(np.abs(V[m:,0])**2));pp=float(abs(vecs[1,0])**2)
        ans.append(dict(theta=theta,energy=float(E[0]),BO_energy=float(vals[0]),p_weak=p,BO_p_weak=pp,clock_overlap=float(abs(np.vdot(V0[:,0],V1[:,0]))),strong_energy=float(E0[0]),weak_energy=float(E1[0]),strong_gap=float(E0[1]-E0[0]),weak_gap=float(E1[1]-E1[0])))
    assert abs(ans[0]['p_weak']-.5)<1e-10 and ans[-1]['p_weak']>.6
    return dict(n=n,T=T,mixing=mix,rows=ans)

def main():
    H=[holonomy(n,T) for n in [4,6,8,10] for T in [1,2,4]]
    S=[spec(n,T) for n in [4,6,8] for T in [1,2,4]]
    return dict(holonomy=H,spectrum=S,full_spectral_checks=[full(4,1),full(4,2)],physical_swap_transport=propagation(),weighted_rate_curvature=rate_cases(),reciprocal_quantum_rates=reciprocal_rate())

if __name__=='__main__':print(json.dumps(main(),indent=2))