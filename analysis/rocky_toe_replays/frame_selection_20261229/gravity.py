import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import spsolve,eigsh
from itertools import combinations
from math import comb
import json

def pattern(n,k):
    return [tuple(int(i in ss) for i in range(n)) for ss in combinations(range(n),k)]

def exgraph(n,k):
    S=pattern(n,k);idx={s:i for i,s in enumerate(S)}
    # oriented exclusion flips (0,1)->(1,0) on neighboring i-1,i
    v=[];w=[];ii=[]
    for j,s in enumerate(S):
        for i in range(n):
            if s[i-1]!=0 or s[i]!=1:continue
            t=list(s);t[i-1],t[i]=1,0
            v.append(j);w.append(idx[tuple(t)]);ii.append(i)
    return S,np.array(v),np.array(w),np.array(ii)

def lap(D,v,w,r,p=None):
    p=np.zeros(len(v)) if p is None else p
    d=np.bincount(v,weights=r,minlength=D)+np.bincount(w,weights=r,minlength=D)
    m=sp.diags(d.astype(complex if np.any(p) else float))+sp.coo_matrix((-r*np.exp(1j*p) if np.any(p) else -r,(w,v)),shape=(D,D))+sp.coo_matrix((-r*np.exp(-1j*p) if np.any(p) else -r,(v,w)),shape=(D,D))
    return m.tocsr()

def centered_solve(L,b):
    assert abs(np.sum(b))<1e-7
    x=np.r_[0,spsolve(L[1:,1:].tocsc(),b[1:])]
    return x-x.mean()

def pairgraph(n):
    # Same adjacency as 2-particle occupancy process, with pair labels in increasing order.
    pairs=list(combinations(range(n),2));S,v,w,i=exgraph(n,2)
    perm=np.array([pairs.index(tuple(j for j,x in enumerate(s) if x)) for s in S])
    return pairs,perm[v],perm[w],i

def quartic(n,T,r,full=False):
    r=np.asarray(r);a=1/(T*r*np.sum(1/r));H=n/(2*(n-1)*T*T*np.sum(1/r));m=n//2
    P,v,w,i=pairgraph(n);D=len(P);idx={p:j for j,p in enumerate(P)}
    L=lap(D,v,w,r[i])
    b=np.zeros(D)
    for j in range(n): b[idx[tuple(sorted(((j-1)%n,j)))]]-=r[j]*a[j]**2/4
    b-=b.mean()
    x=centered_solve(L,b)
    # balanced sign variables sigma_i=2 eta_i-1, Gram depends on overlap 2,1,0.
    N=np.zeros((D,n))
    for j,p in enumerate(P):N[j,list(p)]=1
    O=N@N.T
    G=np.where(O==2,1.,np.where(O==1,-1/(n-1),3/((n-1)*(n-3))))
    cov=float(b@G@x)
    direct=-n/(2*(n-1))*np.sum(r*a**4)/24
    e4=float(direct-cov)
    assert cov>=-1e-14
    ans=dict(n=n,T=T,curvature=float(H),e4=e4,direct=float(direct),susceptibility=cov,dual_dimension=D,dual_residual=float(np.max(abs(L@x-b))))
    if full:
        S,vv,ww,ii=exgraph(n,m);D0=len(S);Z=2*np.array(S)-1
        B=np.stack([Z[:,j]*Z[:,k] for j,k in P],axis=1)
        z=B@b;y=B@x
        LL=lap(D0,vv,ww,r[ii]);res=np.max(abs(LL@y-z));cov2=np.mean(z*y)
        y-=y.mean();y2=centered_solve(LL,z)
        assert res<1e-10 and abs(cov-cov2)<1e-12 and np.max(abs(y-y2))<1e-9
        ans.update(full_dimension=D0,intertwine_residual=float(res),covariance_residual=float(abs(cov-cov2)),solution_residual=float(np.max(abs(y-y2))))
    return ans

def clockgraph(n,T):
    S,v0,w0,i0=exgraph(n,n//2);C=len(S)
    v=np.concatenate([v0+C*a for a in range(T)])
    w=np.concatenate([w0+C*((a+(i0==0))%T) for a in range(T)])
    ii=np.tile(i0,T);return C*T,v,w,ii

def low(L):
    if L.shape[0]<150:return float(np.linalg.eigvalsh(L.toarray())[0])
    return float(eigsh(L,k=1,sigma=-1.e-8,which='LM',v0=np.random.default_rng(9).normal(size=L.shape[0]),tol=1e-11,return_eigenvectors=False)[0])

def rotation(s):return min(tuple(s[(i+j)%len(s)] for j in range(len(s))) for i in range(len(s)))

def arrangements(n,k,weak,T=1):
    # One representative per spatial translation, all patterns considered.
    A=sorted(set(rotation(s) for s in pattern(n,k)));rows=[]
    for s in A:
        r=np.where(s,weak,1.);z=quartic(n,T,r,full=n<=8)
        z['pattern']=''.join(str(q) for q in s)
        z['adjacent_weak_pairs']=sum(s[i]*s[i-1] for i in range(n));rows.append(z)
    rows.sort(key=lambda r:r['e4'])
    e2=rows[0]['curvature']/2;assert max(abs(x['curvature']/2-e2) for x in rows)<1e-12
    # Actual spectral difference to predicted quartic for two most separated patterns.
    C,v,w,ii=clockgraph(n,T);tests=[]
    if n<=10:
        for z in [rows[0],rows[-1]]:
            r=np.where([int(x) for x in z['pattern']],weak,1.);a=1/(T*r*np.sum(1/r))
            for theta in [.12,.24,.48]:
                E=low(lap(C,v,w,r[ii],theta*a[ii]))
                ratio=(E-e2*theta**2)/(z['e4']*theta**4)
                tests.append(dict(pattern=z['pattern'],theta=theta,energy=E,quartic_ratio=float(ratio)))
            assert abs(tests[-3]['quartic_ratio']-1)<.025
    return dict(n=n,k=k,weak=weak,T=T,translation_orbits=len(A),rows=rows,tests=tests)

def joint(n,T,k,weak,g):
    C,v0,w0,i0=clockgraph(n,T);R,v1,w1,i1=exgraph(n,k);M=len(R);D=M*C
    # Every clock edge depends on current rate label, every rate move preserves clock and matter.
    v=np.r_[np.concatenate([v0+j*C for j in range(M)]), (v1[:,None]*C+np.arange(C)).ravel()]
    w=np.r_[np.concatenate([w0+j*C for j in range(M)]), (w1[:,None]*C+np.arange(C)).ravel()]
    r=np.r_[np.concatenate([np.where(s,weak,1.)[i0] for s in R]),np.full(len(v1)*C,g)]
    phase=np.r_[np.full(M*len(v0),1/(n*T)),np.zeros(len(v1)*C)]
    return C,R,D,v,w,r,phase

def mobile(n,T,k,weak):
    data=[];hm=n/(2*(n-1)*T*T*(k/weak+n-k));am=(k*weak+n-k)/n/(2*(n-1)*T*T)
    for g in [1e-5,1e-4,.001,.01,.1,1,10,100]:
        C,R,D,v,w,r,p=joint(n,T,k,weak,g);L=lap(D,v,w,r)
        # derivative source from phase orientation: signed divergence
        b=np.bincount(v,weights=r*p,minlength=D)-np.bincount(w,weights=r*p,minlength=D)
        x=centered_solve(L,b)
        # minimizer edge residual p - (x_v - x_w), Lx=div rp.
        actual=2*np.dot(r,(p-x[v]+x[w])**2)/D
        direct=2*np.dot(r,p*p)/D
        assert abs(actual-(direct-2*np.dot(b,x)/D))<1e-10
        assert hm-1e-10<=actual<=am+1e-10
        derivative=2*np.sum((x[v[p==0]]-x[w[p==0]])**2)/D
        E=low(lap(D,v,w,r,p*.1));ratio=2*E/.1**2/actual
        assert abs(ratio-1)<.006
        data.append(dict(g=g,curvature=float(actual),derivative=float(derivative),small_theta_energy=E,ratio=float(ratio),residual=float(np.max(abs(L@x-b)))))
    assert all(data[i+1]['curvature']>data[i]['curvature'] for i in range(len(data)-1))
    assert all(data[i+1]['derivative']<data[i]['derivative'] for i in range(len(data)-1))
    # Reciprocal geometry: full eigenstate, weak cluster adjacency probabilities and clock-rate entanglement.
    out=[]
    for g in [.0001,.001,.01,.1]:
        C,R,D,v,w,r,p=joint(n,T,k,weak,g)
        for theta in [0,.7,1.4,2.4]:
            L=lap(D,v,w,r,p*theta)
            if theta==0:
                u=np.ones(D)/np.sqrt(D);assert np.max(abs(L@u))<1e-12;E=np.array([0.]);U=u[:,None]
            elif D<150:
                E,U=np.linalg.eigh(L.toarray());E=E[:1];U=U[:,:1]
            else:E,U=eigsh(L,k=1,sigma=-1.e-8,which='LM',v0=np.random.default_rng(42).normal(size=D),return_eigenvectors=True,tol=1e-10)
            assert np.linalg.norm(L@U[:,0]-E[0]*U[:,0])<1e-8
            A=U[:,0].reshape(len(R),C);pr=(abs(A)**2).sum(1);rr=A@A.conj().T
            adjacency=np.array([sum(s[i]*s[i-1] for i in range(n)) for s in R])
            avg=float(pr@adjacency);base=k*(k-1)/(n-1)
            sv=np.linalg.svd(A,compute_uv=False)**2
            entropy=float(-sum(s*np.log2(s) for s in sv if s>1e-15))
            out.append(dict(g=g,theta=theta,energy=float(E[0]),adjacent_weak_pairs=avg,uniform_expected=base,rate_entropy_bits=entropy,rate_distribution_range=[float(pr.min()),float(pr.max())],purity=float(np.trace(rr@rr).real)))
    return dict(n=n,T=T,k=k,weak=weak,harmonic=float(hm),arithmetic=float(am),clock_geometry_dimension=D,curvature=data,full_mobile=out)

def mixed_inventory(n,T,inventory):
    from itertools import permutations
    C,v0,w0,i0=clockgraph(n,T);R=sorted(set(permutations(inventory)));ix={s:i for i,s in enumerate(R)};M=len(R);D=M*C
    v1=[];w1=[]
    for j,s in enumerate(R):
        for i in range(n):
            if s[i-1]>=s[i]:continue
            t=list(s);t[i-1],t[i]=t[i],t[i-1];v1.append(j);w1.append(ix[tuple(t)])
    v1=np.array(v1);w1=np.array(w1)
    v=np.r_[np.concatenate([v0+j*C for j in range(M)]),(v1[:,None]*C+np.arange(C)).ravel()]
    w=np.r_[np.concatenate([w0+j*C for j in range(M)]),(w1[:,None]*C+np.arange(C)).ravel()]
    p0=1/(n*T);phase=np.r_[np.full(M*len(v0),p0),np.zeros(len(v1)*C)]
    S=np.tile(np.array(pattern(n,n//2)),(T,1));ans=[]
    for g in [0.0001,.01,.1,1,10]:
        r=np.r_[np.concatenate([np.array(s)[i0] for s in R]),np.full(len(v1)*C,g)];L=lap(D,v,w,r)
        b=np.bincount(v,weights=r*phase,minlength=D)-np.bincount(w,weights=r*phase,minlength=D)
        analytic=[]
        for s in R:
            h=n/sum(1/(np.array(s)+g));f=p0*(1-h/(np.array(s)+g))
            z=np.cumsum(f);z-=z.mean();analytic.extend((S-.5)@z)
        x=np.array(analytic);x-=x.mean();res=np.max(abs(L@x-b));assert res<1e-10
        curvature=2*np.dot(r,(phase-x[v]+x[w])**2)/D
        formula=(n/sum(1/(np.array(inventory)+g))-g)/(2*(n-1)*T*T)
        assert abs(curvature-formula)<1e-12
        e=low(lap(D,v,w,r,phase*.1));ans.append(dict(g=g,formula=float(formula),curvature=float(curvature),source_residual=float(res),spectral_ratio=float(2*e/.01/formula)))
    return dict(n=n,T=T,inventory=inventory,rate_configurations=M,joint_dimension=D,checks=ans)

def main():
    arr=[arrangements(n,k,w,1) for n,k in [(6,2),(6,3),(8,3),(8,4),(10,3),(10,5),(12,6)] for w in [.2,.7]]
    large=[]
    for n in [20,40,64]:
        for typ,s in [('cluster',[1]*(n//2)+[0]*(n//2)),('alternating',[i%2 for i in range(n)])]:
            z=quartic(n,1,np.where(s,.2,1.));z['pattern']=typ;large.append(z)
    for z in arr:
        rows=z['rows'];z['max_dual_residual']=max(x['dual_residual'] for x in rows)
        z['max_full_intertwine_residual']=max(x.get('intertwine_residual',0) for x in rows)
        z['max_full_solution_residual']=max(x.get('solution_residual',0) for x in rows)
        z['max_full_covariance_residual']=max(x.get('covariance_residual',0) for x in rows)
        z['rows']=[dict(pattern=x['pattern'],e4=x['e4'],adjacent_weak_pairs=x['adjacent_weak_pairs']) for x in rows]
    return dict(arrangements=arr,large_dual=large,mixed_inventory=[mixed_inventory(4,2,[.05,.2,.7,1.]),mixed_inventory(6,1,[.1,.1,.4,.4,1.,1.]),mixed_inventory(6,2,[.1,.3,.3,.5,1.,1.])],mobile=[mobile(n,T,k,w) for n,T,k,w in [(4,2,2,.2),(6,1,2,.15),(6,2,3,.25)]])

if __name__=='__main__':print(json.dumps(main(),indent=2))