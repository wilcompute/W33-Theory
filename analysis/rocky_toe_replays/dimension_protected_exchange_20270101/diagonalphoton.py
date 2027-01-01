"""Full hard-truncated spin-1 compact diagonal gauge spectrum on growing open 3D boxes.
Run with NumPy/SciPy; no matter, exact neutral Gauss space."""
import itertools as it
from collections import defaultdict
from pathlib import Path
import json
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,cg
from scipy.linalg import eigh

def basis(nx,ny,nz):
    # Layer transfer: horizontal flux pattern determines outgoing vertical
    # currents from incoming and exact onsite Gauss. Only final zero accepted.
    xy=list(it.product(range(nx),range(ny)));n=len(xy)
    ed=[(i,j) for i,j in it.combinations(range(n),2) if sum(abs(a-b) for a,b in zip(xy[i],xy[j]))==1]
    B=np.zeros((n,len(ed)),int)
    for k,(i,j) in enumerate(ed):B[i,k]=1;B[j,k]=-1
    arr=np.array(list(it.product(range(-1,2),repeat=len(ed))),dtype=np.int8);div=arr@B.T
    z=np.zeros(n,int)
    if nz==2:
        groups=defaultdict(list)
        for i,d in enumerate(div):
            if np.max(abs(d))<=1:groups[tuple(d)].append(i)
        rows=[]
        for d,g in groups.items():
            rev=groups[tuple(-np.array(d))]
            a=np.repeat(arr[g],len(rev),axis=0);b=np.tile(arr[rev],(len(g),1))
            rows.append(np.column_stack([a,b,np.tile(-np.array(d),(len(a),1))]))
        E=np.concatenate(rows,axis=0).astype(np.int8)
    else:
        cache={};rows=[]
        def rec(incoming,path,vs,j):
            key=tuple(incoming)
            if key not in cache:
                out=incoming[None]-div
                cache[key]=[(i,tuple(o)) for i,o in enumerate(out) if np.max(abs(o))<=1]
            for i,o in cache[key]:
                if j==nz-1:
                    if any(o):continue
                    rows.append(np.concatenate(path+[arr[i]]+vs))
                else:rec(np.array(o),path+[arr[i]],vs+[np.array(o)],j+1)
        rec(z,[],[],0);E=np.array(rows,np.int8)
    V=[(x,y,k) for k in range(nz) for x,y in xy]
    edges=[(k*n+i,k*n+j) for k in range(nz) for i,j in ed]+[(k*n+i,(k+1)*n+i) for k in range(nz-1) for i in range(n)]
    inc=np.zeros((len(V),len(edges)),int)
    for i,(a,b) in enumerate(edges):inc[a,i]=1;inc[b,i]=-1
    assert np.max(abs(E@inc.T))==0
    C=[]
    for u,P in enumerate(V):
        for a,b in it.combinations(range(3),2):
            if P[a]+1>=(nx,ny,nz)[a] or P[b]+1>=(nx,ny,nz)[b]:continue
            q=list(P);ring=[u]
            for j,step in [(a,1),(b,1),(a,-1),(b,-1)]:
                q[j]+=step;ring.append(V.index(tuple(q)))
            c=np.zeros(len(edges),int)
            for i,j in zip(ring[:-1],ring[1:]):
                k=edges.index(tuple(sorted((i,j))));c[k]=1 if i<j else -1
            C.append(c)
    C=np.array(C);assert np.max(abs(inc@C.T))==0
    return E,C,inc
def geometry_probe(C,shape):
    H=C.T@C
    val,vec=eigh(H)
    predicted=[]
    for j in it.product(*(range(n) for n in shape)):
        m=sum(q>0 for q in j)-1
        if m>0:predicted.extend([sum(2-2*np.cos(np.pi*q/n) for q,n in zip(j,shape))]*m)
    assert np.max(abs(val[val>1e-8]-np.array(sorted(predicted))))<1e-9
    lam=val[val>1e-8][0]
    V=vec[:,abs(val-lam)<1e-8];P=V@V.T
    # deterministic column of eigenspace projector, invariant under basis rotations
    j=np.where(np.diag(P)>1e-6)[0][0]
    f=P[:,j]/np.sqrt(P[j,j])
    assert np.linalg.norm(H@f-lam*f)<1e-10
    return lam,f,V.shape[1]
def build(nx,ny,nz):
    E,C,B=basis(nx,ny,nz);n,lenE=E.shape
    pow3=3**np.arange(lenE,dtype=np.int64);code=(E.astype(np.int64)+1)@pow3
    order=np.argsort(code);code=code[order];E=E[order]
    assert len(np.unique(code))==n
    rr=[];cc=[];pla=[]
    for c in C:
        loc=np.nonzero(c)[0]
        valid=np.where(np.all(abs(E[:,loc]+c[loc])<=1,axis=1))[0]
        target=code[valid]+int(c@pow3)
        i=np.searchsorted(code,target);assert np.array_equal(code[i],target)
        rr.append(i.astype(np.int32));cc.append(valid.astype(np.int32));pla.append((i,valid))
    rows=np.concatenate(rr);cols=np.concatenate(cc)
    P=coo_matrix((-np.ones(len(rows),dtype=np.float64)/2,(rows,cols)),shape=(n,n)).tocsr();P=P+P.T
    e=np.sum(E.astype(np.int16)**2,axis=1)/2
    diag=diags(e)
    return E,C,P,diag,pla
def run_box(nx,ny,nz,ks):
    E,C,P,D,pla=build(nx,ny,nz);dim=len(E)
    lam,f,deg=geometry_probe(C,(nx,ny,nz));kappa=np.sqrt(lam);xfield=E@f
    rows=[]
    for K in ks:
        H=D+K*P
        val,v=eigsh(H,k=1,which='SA',v0=np.linspace(1.,2.,dim),tol=1e-10)
        ev=val[0];psi=v[:,0]
        if psi.sum()<0:psi=-psi
        x=xfield*psi;x-=psi*(psi@x)
        A=H-diags(np.full(dim,ev))
        y=A@x
        m0=float(x@x);m1=float(x@y);m2=float(y@y);m3=float(y@(A@y))
        cps=[float(psi[i]@psi[j]) for i,j in pla] # expected -Hplaquette/K
        ward=.5*K*np.dot((C@f)**2,cps)
        assert abs(m1-ward)<1e-8
        nu=kappa
        # solve (A²+nu²)x = A b (positive definite), exact finite scaled response.
        from scipy.sparse.linalg import LinearOperator
        op=LinearOperator((dim,dim),matvec=lambda z:A@(A@z)+nu**2*z,dtype=np.float64)
        sol,info=cg(op,y,rtol=1e-10,atol=0,maxiter=2000)
        assert info==0
        chi=float(2*x@sol);lower=2*m1*m1/(m3+nu**2*m1)
        assert chi+1e-9>=lower
        # Gaussian predictions same supplied electric/magnetic microscopic scales.
        gm0=np.sqrt(K)*kappa/2;gmean=np.sqrt(K)*kappa;gchi=K/(K+1)
        rows.append(dict(K=K,ground=float(ev),flux_mean_cos=float(np.mean(cps)),m0=m0,m1=m1,ward_residual=float(abs(m1-ward)),mean_excitation=m1/m0,relative_energy_variance=m2*m0/m1**2-1,scaled_chi=chi,scaled_chi_lower=lower,gaussian_m0=gm0,gaussian_mean=gmean,gaussian_chi=gchi,var_over_gaussian=m0/gm0,mean_over_gaussian=(m1/m0)/gmean,chi_over_gaussian=chi/gchi))
        print((nx,ny,nz),'K',K,'dim',dim,'lambda',lam,'mean',m1/m0,'chi',chi,flush=True)
    return dict(shape=[nx,ny,nz],dimension=dim,links=E.shape[1],plaquettes=len(C),lowest_curl_eigenvalue=float(lam),degeneracy=deg,rows=rows)
def counts(nx,ny,Lmax):
    xy=list(it.product(range(nx),range(ny)));n=len(xy)
    ed=[(i,j) for i,j in it.combinations(range(n),2) if sum(abs(a-b) for a,b in zip(xy[i],xy[j]))==1]
    B=np.zeros((n,len(ed)),int)
    for k,(i,j) in enumerate(ed):B[i,k]=1;B[j,k]=-1
    a=np.array(list(it.product(range(-1,2),repeat=len(ed))),dtype=np.int8);div=a@B.T
    pw=9**np.arange(n,dtype=np.int64)
    D,c=np.unique(div@pw,return_counts=True)
    O,w=np.unique(div[np.max(abs(div),axis=1)<=1],return_counts=True,axis=0)
    u=O@pw
    if nx==ny==2:
        # exact 19-state transfer, minimal polynomial verified on rooted Krylov.
        T=np.zeros((len(u),len(u)),dtype=np.int64)
        for i,b in enumerate(u):
            x=b-u;js=np.searchsorted(D,x)
            ok=(js<len(D));ok[ok]&=(D[js[ok]]==x[ok])
            T[i,ok]=c[js[ok]]
        root=np.zeros(len(u),np.int64);root[np.where(u==0)[0][0]]=1
        z=[root]
        for i in range(Lmax):z.append(T@z[-1])
        assert np.array_equal(z[4],29*z[3]-63*z[2]-9*z[1]+12*z[0])
        return dict(dimensions=[int(root@v) for v in z],transfer_states=len(u),asymptotic_root=float(np.linalg.eigvalsh(T)[-1]))
    # exact 3-layer census from first and last boundary to middle-layer div
    total=0
    for i,b in enumerate(u):
        x=b-u;js=np.searchsorted(D,x)
        ok=(js<len(D));ok[ok]&=(D[js[ok]]==x[ok])
        total+=int(w[i])*(c[js[ok]]@w[ok])
    return int(total)
if __name__=='__main__':
    cases=[run_box(2,2,n,[.5,2.,8.]) for n in [2,3,4]]
    cases.append(run_box(3,3,2,[2.]))
    census=counts(2,2,8);cube=counts(3,3,3)
    assert census['dimensions'][2:5]==[69,1815,48273]
    assert cube==9431988127
    result=dict(status='PASS',cases=cases,layer_census=census,isotropic_3cube_dimension=cube)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
