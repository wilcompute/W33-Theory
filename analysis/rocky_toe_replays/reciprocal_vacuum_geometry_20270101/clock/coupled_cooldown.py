"""Exact protected subsystem with a reciprocal cooldown-dependent loop exchange rate."""
import json,math
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh,expm_multiply

def words(n):
    if n<2:return list(range(n+1))
    return words(n-1)+[(1<<(n-1))|w for w in words(n-2)]
def cost(w,n):return sum(i+1 for i in range(n)if w>>i&1)
def cooldown(n,q):
    xs=sorted(words(n));idx={x:i for i,x in enumerate(xs)}
    rr=[];cc=[];vv=[]
    for j,x in enumerate(xs):
        for i in range(n):
            if i and x>>(i-1)&1 or i<n-1 and x>>(i+1)&1:continue
            z=q**(i+1);rr.extend([j,j]);cc.extend([j,idx[x^(1<<i)]])
            vv.extend([(1 if x>>i&1 else z)/(1+z),-math.sqrt(z)/(1+z)])
    H=sparse.csr_matrix((vv,(rr,cc)),shape=(len(xs),len(xs)))
    w=np.array([q**(cost(x,n)/2)for x in xs]);w/=np.linalg.norm(w)
    assert np.linalg.norm(H@w)<1e-11
    return xs,H,w
def loops(n,neg):
    K=1+3*n;H=np.zeros((K,K))
    for k in range(n):
        a=1+3*k
        for x,y,s in [(0,a,1),(a,a+1,1),(a+1,a+2,1),(a+2,0,-1 if k<neg else 1)]:
            H[x,x]+=1;H[y,y]+=1;H[x,y]-=s;H[y,x]-=s
    # Signed lift adjacency: even subspace untwisted and odd subspace twisted.
    if neg:
        L=np.zeros((2*K,2*K))
        for k in range(n):
            a=1+3*k
            for x,y,s in [(0,a,0),(a,a+1,0),(a+1,a+2,0),(a+2,0,1 if k<neg else 0)]:
                for z in [0,1]:
                    i=x+K*z;j=y+K*(z^s)
                    L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1
        # Exact null multiplicity from reachability.
        seen={0};todo=[0]
        while todo:
            i=todo.pop()
            for j in np.nonzero(L[i]<0)[0]:
                if j not in seen:seen.add(j);todo.append(j)
        assert len(seen)==2*K
        J=np.vstack([np.eye(K),-np.eye(K)])
        assert np.array_equal(L@J,J@H)
    return sparse.csr_matrix(H)
def exact_lower():
    data=[]
    for m in (5,6):
        for k in range(m+1):
            H=loops(m,k).toarray();v=np.linalg.eigvalsh(H)
            gap=v[0]if k else v[1]
            assert gap>2/(2*len(H)-1)**2
            data.append(dict(loops=m,negative_holonomies=k,gap=float(gap),elementary_bound=2/(2*len(H)-1)**2))
    return data
def coupled(n,q,m,beta):
    xs,H,w=cooldown(n,q);K=1+3*m
    # Local clock occupation controls gate-clock hopping rate.
    g=np.array([1+beta*(x>>(n-1)&1)for x in xs]);assert np.min(g)>=1.
    dat=[]
    for k in range(m+1):
        L=loops(m,k);HH=sparse.kron(H,sparse.eye(K),format='csr')+sparse.kron(sparse.diags(g),L,format='csr')
        v,vec=eigsh(HH,k=3,which='LM',sigma=-.001,tol=1e-11,v0=np.random.default_rng(123).normal(size=HH.shape[0]))
        ii=np.argsort(v);v=v[ii];vec=vec[:,ii]
        residual=max(np.linalg.norm(HH@vec[:,j]-v[j]*vec[:,j])for j in range(3))
        assert residual<1e-8
        if k==0:
            psi=np.kron(w,np.ones(K)/math.sqrt(K));assert np.linalg.norm(HH@psi)<1e-10 and abs(v[0])<1e-9
            et=np.zeros(len(xs));et[xs.index(0)]=et[xs.index(1<<(n-1))]=1/math.sqrt(2)
            b=np.zeros(K);b[0]=1;start=np.kron(et,b)
            ent=[]
            for t in (0.,.15,.5,1.):
                a=expm_multiply((-1j*t)*HH,start).reshape(len(xs),K)
                rho=a.conj().T@a;purity=float(np.trace(rho@rho).real)
                assert abs(np.linalg.norm(a)-1)<1e-10
                ent.append(dict(t=t,loop_clock_purity=purity))
            if beta>0:assert ent[2]['loop_clock_purity']<.999
        lower=min(1/12,2/(2*K-1)**2)
        gap=float(v[0] if k else v[1]);assert gap>=lower-1e-8
        dat.append(dict(negative_holonomies=k,gap=gap,residual=float(residual)))
    return dict(stages=n,legal_paths=len(xs),q=q,loops=m,coupling=beta,clock_dim=len(xs)*K,
                joint_gap=min(x['gap']for x in dat),proved_lower=lower,twisted_sectors=dat,
                entangling_clock_evolution=ent)
if __name__=='__main__':
    out=dict(loop_gaps=exact_lower(),joint=[coupled(n,q,m,1.)for n,q,m in [(3,1.,5),(5,.8,6),(8,1.,5),(10,.8,6),(10,1.,6)]])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
