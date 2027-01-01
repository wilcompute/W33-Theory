"""Compact spin1 transfer variational upper and exact cube-cluster lower.
NumPy/SciPy. No untruncated or continuum assumptions."""
import itertools as it
import json
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

def lattice(shape):
    V=list(it.product(*(range(n) for n in shape)));E=[(a,b) for a,b in it.combinations(range(len(V)),2) if sum(abs(x-y) for x,y in zip(V[a],V[b]))==1]
    B=np.zeros((len(V),len(E)),int)
    for i,(a,b) in enumerate(E):B[a,i]=1;B[b,i]=-1
    C=[]
    for u,p in enumerate(V):
        for a,b in it.combinations(range(len(shape)),2):
            if p[a]+1>=shape[a] or p[b]+1>=shape[b]:continue
            q=list(p);ring=[u]
            for j,s in [(a,1),(b,1),(a,-1),(b,-1)]:
                q[j]+=s;ring.append(V.index(tuple(q)))
            c=np.zeros(len(E),int)
            for x,y in zip(ring[:-1],ring[1:]):
                c[E.index(tuple(sorted((x,y))))]=1 if x<y else -1
            C.append(c)
    return V,E,B,np.array(C)
def lower(K=2):
    # All 531441 cube link states, not neutral-restricted: rigorous local lower
    # for H_cube=1/8 sum E² -K/4 sum shifts; global cube sum equals full H.
    V,E,B,C=lattice((2,2,2))
    n=3**len(E);pow3=3**np.arange(len(E),dtype=np.int64)
    ids=np.arange(n,dtype=np.int64);a=((ids[:,None]//pow3)%3-1).astype(np.int8)
    diag=np.sum(a.astype(np.int16)**2,axis=1).astype(np.int64)
    # scale local H by 8; shift weights -2K
    rr=[];cc=[]
    for c in C:
        idx=np.where(np.all(abs(a+c)<=1,axis=1))[0];rr.append(idx+int(c@pow3));cc.append(idx)
    rows=np.concatenate(rr);cols=np.concatenate(cc)
    T=coo_matrix((np.full(len(rows),int(2*K),np.int64),(rows,cols)),shape=(n,n)).tocsr();T=T+T.T
    div=a@B.T;pw=9**np.arange(len(V),dtype=np.int64)
    _,group=np.unique(div@pw,return_inverse=True);ng=group.max()+1
    # Integer rescaled nonnegative power iterations, normalized independently
    # by conserved divergence sector. Any positive vector certifies exact CW.
    v=np.ones(n,dtype=np.int64)*10**7
    shift=13;mx=np.zeros(ng,np.int64)
    results=[]
    for step in range(121):
        Hv=diag*v-T@v
        rmin=float(np.min(Hv/v))
        # rational floor; independent exact verification of every inequality
        cert=int(np.floor(rmin*10**6))
        assert np.all(Hv*10**6>=cert*v)
        if step in (0,10,40,80,120):results.append([step,cert/(8e6)])
        if step==120:break
        out=shift*v-Hv
        mx.fill(0);np.maximum.at(mx,group,out)
        assert np.max(out)<10**10
        v=np.maximum(1,out*10**7//mx[group])
    # A simple normalized lowest eigenvector in the full unrestricted cluster
    # provides an independent approximate check, not needed for lower proof.
    from scipy.sparse import diags
    H=diags(diag.astype(float)/8)-T.astype(float)/8
    ev=eigsh(H,k=1,which='SA',v0=np.ones(n),tol=1e-9,return_eigenvectors=False)[0]
    assert results[-1][1]<=ev+1e-9
    return dict(cube_dimension=n,divergence_sectors=int(ng),iterations=results,certified_per_site_lower=results[-1][1],numerical_cluster_min=float(ev))
def layer(nx,ny,rs,lengths):
    V,edges,B,C=lattice((nx,ny));m=len(edges);n=len(V)
    a=np.array(list(it.product(range(-1,2),repeat=m)),dtype=np.int8)
    div=a@B.T;norm=np.sum(a.astype(np.int16)**2,axis=1)
    pw=9**np.arange(n,dtype=np.int64)
    D,di=np.unique(div@pw,return_inverse=True)
    # all neutral incoming boundary vectors reachable; include 0
    F=np.unique(div[np.max(abs(div),axis=1)<=1],axis=0);u=F@pw;fn=np.sum(F**2,axis=1)
    assert len(F)==sum(sum(q)==0 for q in it.product((-1,0,1),repeat=n))
    # Differences in [-2,2]; encoding base9 injective on divergence domain [-4,4].
    ids=np.empty((len(F),len(F)),np.int32)
    for i,x in enumerate(u):
        diff=x-u;k=np.searchsorted(D,diff)
        ok=k<len(D);ok[ok]&=(D[k[ok]]==diff[ok]);ids[i]=np.where(ok,k,len(D))
    root=np.zeros(len(F));root[np.where(u==0)[0][0]]=1
    def make(values,outer):
        h=np.bincount(di,weights=values,minlength=len(D)+1)
        z=h[ids];z*=outer
        return z
    rows=[]
    for r in rs:
        weights=r**norm;normal=r**(fn/2)
        outer=normal[:,None]*normal[None,:]
        T=make(weights,outer)
        assert np.max(abs(T-T.T))<1e-12
        # Dominant symmetric transfer; normalized by Perron root for stable contraction.
        val,vec=eigsh(T,k=1,which='LA',v0=np.ones(len(F)),tol=1e-11)
        l=float(val[0]);q=vec[:,0]
        if q.sum()<0:q=-q
        T/=l
        # Finite boundary vectors T^j e0, infinite limit q
        vecs=[root]
        for j in range(max(lengths)):vecs.append(T@vecs[-1])
        den={L:float(root@vecs[L]) for L in lengths}
        def single(M):
            return [sum(float(vecs[k]@M@vecs[L-k-1]) for k in range(L))/den[L] for L in lengths]+[float(q@M@q)]
        # Total squared electric current (horizontal + outgoing/incoming halves).
        TE=make(weights*norm,outer)/l+T*(fn[:,None]+fn[None,:])/2
        electric=np.array(single(TE))/2
        Hsum=np.zeros(len(a))
        for c in C:
            valid=np.all(abs(a+c)<=1,axis=1)
            Hsum[valid]+=r**((a[valid]@c)+np.sum(c*c)/2)
        TH=make(weights*Hsum,outer)/l
        horiz=np.array(single(TH))
        vert=np.zeros(len(lengths)+1)
        for e,(i,j) in enumerate(edges):
            pos=a[:,e]<1
            wplus=np.where(pos,weights*r**(a[:,e]+.5),0.)
            Tplus=make(wplus,outer)/l
            # Plaquette goes along +e on lower layer, -e upper;
            # outgoing vertical decreases at i, increases at j.
            vf=np.where((F[:,i]>-1)&(F[:,j]<1),r**(-F[:,i]+F[:,j]+1),0.)
            # Tminus = Tplus^T by simultaneous sign reversal, but check once.
            if e==0:
                Tminus=make(np.where(a[:,e]>-1,weights*r**(-a[:,e]+.5),0.),outer)/l
                # F(-d) sign reversal equals F_plus(d), hence transpose.
                assert np.max(abs(Tminus-Tplus.T))<1e-12
            vv=[Tplus.T@v for v in vecs]
            for k,L in enumerate(lengths):
                vert[k]+=sum(float((vv[j]*vf)@vv[L-j-2]) for j in range(L-1))/den[L]
            v=Tplus.T@q;vert[-1]+=float((v*vf)@v)
        P=len(C);E2=m
        values=[]
        for i,L in enumerate(lengths+[None]):
            N=n if L is None else n*L
            values.append(dict(length=L,energy_per_site=float((electric[i]-2*(horiz[i]+vert[i]))/N),electric_per_site=float(electric[i]/N),horizontal_plaquette=float(horiz[i]/(P if L is None else P*L)),vertical_plaquette=float(vert[i]/(E2 if L is None else E2*(L-1))),normalization_log_per_layer=float(np.log(l)+(0 if L is None else np.log(den[L])/L))))
        # Transfer correlation range for this fixed-width ansatz, not quantum gap.
        vv=np.linalg.eigvalsh(T) if len(F)<100 else eigsh(T,k=3,which='LM',v0=np.linspace(1,2,len(F)),tol=1e-9,return_eigenvectors=False)
        sub=float(sorted(abs(vv))[-2]);xi=float(-1/np.log(sub))
        spec={}
        if abs(r-.6)<1e-12:
            L=2
            VV,EE,BB,CC=lattice((L,nx,ny))
            # restore in-plane first then vertical ordering used by prior finite solver
            target=[(k*n+i,k*n+j) for k in range(L) for i,j in edges]+[(k*n+i,(k+1)*n+i) for k in range(L-1) for i in range(n)]
            CC=CC[:,[EE.index(e) for e in target]]
            evals,evec=np.linalg.eigh(CC.T@CC)
            lam=evals[evals>1e-8][0];cols=evec[:,abs(evals-lam)<1e-8]
            proj=cols@cols.T;j=np.where(np.diag(proj)>1e-6)[0][0];f=proj[:,j]/np.sqrt(proj[j,j])
            d0=root.copy();d1=np.zeros_like(root);d2=np.zeros_like(root)
            for k in range(L):
                h=a@f[k*m:(k+1)*m]
                v=F@f[L*m+k*n:L*m+(k+1)*n] if k<L-1 else np.zeros(len(F))
                M1=make(weights*h,outer)/l
                M2=make(weights*h*h,outer)/l+2*M1*v[None,:]+T*v[None,:]**2
                M1+=T*v[None,:]
                d0,d1,d2=d0@T,d1@T+d0@M1,d2@T+2*d1@M1+d0@M2
            m0=(d2@root)/(d0@root)-((d1@root)/(d0@root))**2
            spec=dict(curl_lambda=float(lam),variance=float(m0),gaussian_variance=float(np.sqrt(2*lam)/2),variance_over_gaussian=float(m0/(np.sqrt(2*lam)/2)))
        rows.append(dict(rho=r,perron_root=l,subleading_transfer_ratio=sub,transfer_correlation_length=xi,variational_electric_probe=spec,values=values))
        print(nx,ny,r,values[-1]['energy_per_site'],sub,flush=True)
    return dict(shape=[nx,ny],boundary_states=len(F),layers=lengths,rows=rows)
def brute_control(r,expected,expected_probe):
    # independent complete 2x2x2 flux wavefunction
    V,E,B,C=lattice((2,2,2))
    a=np.array(list(it.product(range(-1,2),repeat=len(E))),dtype=np.int8)
    a=a[np.all(a@B.T==0,axis=1)];w=r**(np.sum(a*a,axis=1)/2);w/=np.linalg.norm(w)
    ix={tuple(e):i for i,e in enumerate(a)}
    energy=float(np.sum(np.sum(a*a,axis=1)*w*w)/2)
    for c in C:
        for i,e in enumerate(a):
            j=ix.get(tuple(e+c))
            if j is not None:energy-=2*w[i]*w[j]
    assert abs(energy/8-expected)<1e-11
    if expected_probe:
        lam,vec=np.linalg.eigh(C.T@C);l=lam[lam>1e-8][0];m=vec[:,abs(lam-l)<1e-8]
        P=m@m.T;j=np.where(np.diag(P)>1e-6)[0][0];f=P[:,j]/np.sqrt(P[j,j])
        assert abs((w*w)@((a@f)**2)-expected_probe['variance'])<1e-12
    return float(energy/8)
if __name__=='__main__':
    low=lower()
    small=layer(2,2,[.2,.4,.6,.8,1.],[2,4,8,16])
    wide=layer(3,3,[.2,.4,.6,.8,1.],[2,4,8,16])
    brute=[brute_control(r['rho'],r['values'][0]['energy_per_site'],r['variational_electric_probe']) for r in small['rows']]
    result=dict(status='PASS',lower=low,small=small,wide=wide,brute_control=brute)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
