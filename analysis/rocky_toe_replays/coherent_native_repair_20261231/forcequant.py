import numpy as np, itertools as it, json, math
from scipy.linalg import eigh

def make(n,edges):
    B=np.zeros((n,len(edges)),np.int16); adj=[[] for _ in range(n)]
    for j,(u,v) in enumerate(edges): B[u,j]=1;B[v,j]=-1;adj[u].append((v,j,-1));adj[v].append((u,j,1))
    parent={0:None};order=[0]
    for u in order:
        for v,j,s in adj[u]:
            if v not in parent:parent[v]=(u,j,s);order.append(v)
    def particular(q):
        q=np.array(q,dtype=int);f=np.zeros(len(edges),int)
        for v in reversed(order[1:]):u,j,s=parent[v];f[j]=s*q[v]%3;q[u]+=q[v]
        assert q[0]%3==0
        return f
    gens=[];free=[j for j in range(len(edges)) if j not in {p[1] for p in parent.values() if p}]
    for j in free:
        f=particular(-B[:,j]);f[j]=1;gens.append(f)
    g=np.array(gens,dtype=int).reshape(len(gens),len(edges));ker=np.array(list(it.product(range(3),repeat=len(gens))),dtype=int).reshape(3**len(gens),len(gens))@g%3
    fs=[]
    for v in range(n):
        q=np.zeros(n,int);q[0]+=1;q[v]-=1;f=(particular(q)+ker)%3;assert np.all(f@B.T%3==q%3);fs.append(f)
    return B,fs,g,free

def grid(rows,cols):
    n=rows*cols; edges=[]
    for r in range(rows):
        for c in range(cols):
            u=r*cols+c
            if c+1<cols:edges.append((u,u+1))
            if r+1<rows:edges.append((u,u+cols))
    loops=[]
    for r in range(rows-1):
        for c in range(cols-1):
            u=r*cols+c; path=[u,u+1,u+cols+1,u+cols,u]; f=np.zeros(len(edges),int)
            for a,b in zip(path,path[1:]):
                if (a,b) in edges:f[edges.index((a,b))]=1
                else:f[edges.index((b,a))]=-1
            loops.append(f)
    return n,edges,np.array(loops).reshape(len(loops),len(edges))

def controls(rows,cols,x):
    n,edges,loops=grid(rows,cols);B,fs,g,free=make(n,edges);M=len(fs[0]);N=n*M;w=np.count_nonzero(fs,axis=2); weights=x**w;Z=weights.sum(1);u=np.sqrt(weights/Z[:,None]);G=np.zeros((N,n)); R=np.zeros((N,N)); L=np.zeros((N,N)); T=np.zeros((N,N));maps=[{tuple(f):k for k,f in enumerate(ff)} for ff in fs]
    def add(A,i,j,a,b):
        A[i,i]+=a;A[j,j]+=b;A[i,j]-=math.sqrt(a*b);A[j,i]-=math.sqrt(a*b)
    for v in range(n):
        G[v*M:(v+1)*M,v]=u[v]
        for f in loops:
            assert not np.any(B@f)
            for k,e in enumerate(fs[v]):
                kp=maps[v][tuple((e+f)%3)];a=min(1.,weights[v,kp]/weights[v,k]);b=min(1.,weights[v,k]/weights[v,kp]);add(L,v*M+k,v*M+kp,a,b)
    for link,(v,vp) in enumerate(edges):
        for k,e in enumerate(fs[v]):
            ep=e.copy();ep[link]=(ep[link]+1)%3;kp=maps[vp][tuple(ep)];a=min(1.,weights[vp,kp]/weights[v,k]);b=min(1.,weights[v,k]/weights[vp,kp]);add(R,v*M+k,vp*M+kp,a,b);T[v*M+k,vp*M+kp]=-1;T[vp*M+kp,v*M+k]=-1
    proj=G.T@R@G;hop=G.T@T@G;gibbs=np.sqrt(Z/Z.sum()); psi=G@gibbs
    assert np.linalg.norm(L@G)<1e-12 and np.linalg.norm(R@psi)<1e-12
    assert np.linalg.norm(proj@gibbs)<1e-12 and np.allclose(hop.diagonal(),0)
    for v,vp in edges:
        C=-proj[v,vp]*math.sqrt(Z[v]*Z[vp]);assert C>0
    cur=0 if M==1 else min(eigh(L[v*M:(v+1)*M,v*M:(v+1)*M],eigvals_only=True)[1] for v in range(n)); assert M==1 or cur>1e-10
    # compare actual eigenvalues against projected RK, and electric perturbation response
    out={"grid":[rows,cols],"x":x,"states":N,"loops":len(loops),"fixed_sector_ground_gap":cur,"max_zero_parent_residual":float(np.max(abs(L@G))),"mobile_exact_ground_residual":float(np.linalg.norm((L+R)@psi)),"free_energy":(-np.log(Z/Z[0])).tolist(),"ground_charge_prob":(abs(psi.reshape(n,M))**2).sum(1).tolist(),"bare_projected_hopping":hop.tolist(),"rk_projected_diagonal":proj.diagonal().tolist(),"mean_weight_difference":((u*u*w).sum(1)-(u*u*w).sum(1)[0]).tolist()}
    y=eigh(proj,eigvals_only=True);out['projected_spectrum']=y.tolist();
    for D in [10.,100.] if N<100 else [100.]:
        ys=eigh(D*L+R,eigvals_only=True,subset_by_index=(0,n-1));out['low_spectral_error_D'+str(int(D))]=float(np.max(abs(y-ys)))
        if M>1 and D*cur>2*np.linalg.norm(proj,2):
            # Exact spectrum projection variational bound, conservative using max graph degree of transition rates
            vnorm=np.linalg.norm(R,np.inf);den=D*cur-2*vnorm
            if den>0:out['feshbach_bound_D'+str(int(D))]=float(vnorm*vnorm/den);assert np.max(abs(y-ys))<=vnorm*vnorm/den+1e-9
    # Static perturbation beta integration derivative check -- independently finite differences on partition sums.
    t=1e-5;V=lambda xx:-np.log((xx**w).sum(1)/(xx**w).sum(1)[0]);diff=(V(x*math.exp(-t))-V(x*math.exp(t)))/(2*t);assert np.max(abs(diff-np.array(out['mean_weight_difference'])))<1e-8
    if N<100:
        eps=1e-4
        E=[eigh(L[v*M:(v+1)*M,v*M:(v+1)*M]+eps*np.diag(w[v]),eigvals_only=True,subset_by_index=(0,0))[0] for v in range(n)]
        m=(np.array(E)-E[0])/eps;out['electric_response_residual']=float(np.max(abs(m-out['mean_weight_difference'])))
    # Coherent probability reciprocity is exact for these real symmetric generators.
    lam,V=eigh(proj); t=.7;U=(V*np.exp(-1j*t*lam))@V.T;pr=abs(U)**2
    out['coherent_probability_reciprocity_residual']=float(np.max(abs(pr-pr.T)))
    if rows==1:
        js=np.arange(1,n);analytic=np.r_[0,1+x-2*math.sqrt(x)*np.cos(js*math.pi/n)]
        assert np.allclose(y,analytic)
        out['analytic_path_spectrum_residual']=float(np.max(abs(y-analytic)))
        out['classical_forward_reverse_ratio']=x
    return out

def native(x):
    n=14;edges=[(p,7+l) for l in range(7) for p in [(l+j)%7 for j in [0,1,3]]];B,fs,g,free=make(n,edges);M=len(fs[0])
    W=x**np.count_nonzero(fs,axis=2);Z=W.sum(1);C=np.zeros((n,n));A=C.copy()
    for j,(v,vp) in enumerate(edges):
        # One-link shift sends free-coordinate tuple to a different tuple.
        ee=fs[v].copy();ee[:,j]=(ee[:,j]+1)%3
        key=np.array(ee[:,free]@3**np.arange(len(free)-1,-1,-1),int)
        assert np.array_equal(ee,fs[vp][key])
        a=W[v];b=W[vp,key]
        C[v,vp]=C[vp,v]=np.minimum(a,b).sum();A[v,vp]=A[vp,v]=np.sqrt(a*b).sum()/math.sqrt(Z[v]*Z[vp])
    H=-C/np.sqrt(Z[:,None]*Z[None,:]); H+=np.diag(C.sum(1)/Z)
    v=np.sqrt(Z/Z.sum());assert np.linalg.norm(H@v)<1e-12
    lam,V=eigh(H);U=(V*np.exp(-1j*.7*lam))@V.T
    return dict(x=x,states=n*M,source_sectors=n,gauss_link_checks=len(edges)*M,free_energy=(-np.log(Z/Z[0])).tolist(),mobile_ground_prob=(v*v).tolist(),projected_spectrum=lam.tolist(),min_bare_hopping=float(np.min(A[A>0])),max_bare_hopping=float(A.max()),projected_rk_ground_residual=float(np.linalg.norm(H@v)),coherent_reciprocity_residual=float(np.max(abs(abs(U)**2-abs(U.T)**2))))

if __name__=='__main__':
    cases=[controls(r,c,x) for r,c in [(1,5),(2,3),(3,3)] for x in [.1,.4,.8]]
    print(json.dumps(dict(grid_controls=cases,native_controls=[native(x) for x in [.1,.4,.8]]),indent=2))
