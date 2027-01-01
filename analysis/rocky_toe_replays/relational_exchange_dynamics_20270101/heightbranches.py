"""Three-record minimal chirp selection, its CP order port, and symmetric E6 neutrino escape."""
import numpy as np,itertools as it,json
from pathlib import Path
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
w=np.exp(2j*np.pi/3);r=np.arange(3)
chirp=np.array([w**((p*r*r+k*r)%3)/np.sqrt(3) for p,k in it.product([1,2],range(3))])
fourier=np.array([w**(k*r)/np.sqrt(3) for k in range(3)])
allrays=np.vstack([chirp,np.eye(3)])

def triple_ops():
    words=list(it.product(range(3),repeat=3));ans=[]
    for rev in [False,True]:
        vec=np.zeros(27)
        for i in range(3):
            j=(i+(2 if rev else 1))%3
            for tup in set(it.permutations((i,i,j))):vec[words.index(tup)]=1/3
        assert abs(vec@vec-1)<1e-12
        ans.append(vec)
    return words,ans

def local_test():
    words,p=triple_ops();P=np.array(p)
    power=lambda x,n:np.array([np.prod(x[list(k)]) for k in it.product(range(3),repeat=n)])
    zeros=[]
    for n in [1,2,3]:
        G=np.array([power(x,n) for x in chirp])
        rank=np.linalg.matrix_rank(G,tol=1e-9)
        full=np.linalg.matrix_rank(np.vstack([G,[power(x,n) for x in fourier]]),tol=1e-9)
        zeros.append([n,rank,full]);assert (rank==full)==(n<=2)
    ec=[np.linalg.norm(P@power(x,3))**2 for x in chirp]
    ef=[np.linalg.norm(P@power(x,3))**2 for x in fourier]
    assert max(ec)<1e-12 and np.allclose(ef,2/3)
    # CP-odd two-copy order parameter: Im(c0*² c1 c2)
    cp=[float(np.imag(x[0].conjugate()**2*x[1]*x[2])) for x in chirp]
    assert np.allclose(cp,[-np.sqrt(3)/18]*3+[np.sqrt(3)/18]*3)
    return dict(power_ranks=zeros,chirp_penalty_max=max(ec),fourier_penalties=ef,cp=cp)

def chain(N):
    d=3;states=np.array(list(it.product(range(d),repeat=N)),dtype=np.int8)
    dim=len(states);pw=d**np.arange(N-1,-1,-1);idx=np.arange(dim);row=[];col=[];val=[]
    def add(a,b,v):row.append(np.asarray(a));col.append(np.asarray(b));val.append(np.broadcast_to(v,len(a)))
    for x in range(N-1):
        use=np.flatnonzero(states[:,x]!=states[:,x+1]);sw=use+(states[use,x+1].astype(int)-states[use,x].astype(int))*(pw[x]-pw[x+1]);add(use,use,.5);add(use,sw,-.5)
    words,ops=triple_ops();words=np.array(words)
    for x in range(N-2):
        same=np.flatnonzero((states[:,x]==states[:,x+1])&(states[:,x]==states[:,x+2]));old=states[same,x]
        add(same,same,1.)
        for a in range(3):
            dest=same+(a-old.astype(int))*sum(pw[x:x+3]);add(same,dest,-1/3)
        codes=states[:,x:x+3]@np.array([9,3,1]);mult=pw[x:x+3]
        for v in ops:
            for i in np.flatnonzero(v):
                use=np.flatnonzero(codes==i)
                for j in np.flatnonzero(v):
                    dest=use+(words[j]-words[i])@mult;add(use,dest,v[i]*v[j])
    H=coo_matrix((np.concatenate(val),(np.concatenate(row),np.concatenate(col))),shape=(dim,dim)).tocsr()
    assert np.max(abs((H-H.T).data),initial=0)<1e-10
    ground=np.array([np.prod(a[states],axis=1) for a in chirp]).T
    assert np.linalg.matrix_rank(ground)==6 and np.max(abs(H@ground))<1e-10
    # P and reversed P conserve (n1-n2) modulo3; each sector must have 2 zero modes.
    # P comps (2,1,0),(0,2,1),(1,0,2) are same n1-n2=1.
    sec=((states==1).sum(1)-(states==2).sum(1))%3;gaps=[]
    for k in range(3):
        use=np.flatnonzero(sec==k);M=H[use,:][:,use];assert np.linalg.matrix_rank(ground[use,:],tol=1e-9)==2
        vals=np.linalg.eigvalsh(M.toarray())[:3] if len(use)<160 else eigsh(M,k=3,which='SA',tol=1e-10,v0=np.cos(np.arange(len(use))+.123),return_eigenvectors=False)
        vals=np.sort(vals);assert max(abs(vals[:2]))<1e-7 and vals[2]>1e-8;gaps.append(float(vals[2]))
    # Central coordinate-polarized defect is not another zero-energy branch.
    if N>=5:
        v=np.prod(np.array([chirp[0] if x!=N//2 else np.eye(3)[0] for x in range(N)])[np.arange(N)[None,:],states],axis=1)
        defect=float(np.vdot(v,H@v).real)
    else:defect=None
    return dict(N=N,dimension=dim,ground_dimension=6,gap=min(gaps),residual=float(np.max(abs(H@ground))),coordinate_defect_energy=defect)

def eraser():
    # Uniform cat over three mutually orthogonal same-chirality k branches.
    # Basis measurement of all but one cell produces a unique coordinate ray.
    rows=[]
    for N in range(2,7):
        counts=np.zeros(3);maxerr=0
        for meas in it.product(range(3),repeat=N-1):
            z=np.sum([np.prod(h[list(meas)])*h for h in chirp[:3]],axis=0)/np.sqrt(3)
            target=(-sum(meas))%3;probs=abs(z)**2
            counts+=probs;maxerr=max(maxerr,float(np.sum(probs)-probs[target]))
            assert abs(probs[target]-3.**(1-N))<1e-12
        assert abs(counts.sum()-1)<1e-12 and np.max(abs(counts-1/3))<1e-12
        rows.append(dict(N=N,measurement_outcomes=3**(N-1),max_wrong_probability=maxerr,coordinate_probabilities=counts.tolist()))
    return rows

# actual previous E6 deterministic tensor/record comparator
D=np.diag([1/256,1/16,1]);rho=1/8
def Y(h):
    a,b,c=h
    return np.array([[9*a,c,b],[c,9*b,a],[b,a,9*c]])
def overlaps():
    V=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
    e=list(it.combinations(range(4),2));E=np.array([V[i]-V[j] for i,j in e]).T
    star=[e.index((0,i)) for i in (1,2,3)];opp=[next(j for j,f in enumerate(e) if not set(f)&set(e[i])) for i in star];U0=np.linalg.qr(E.T)[0]
    def step(k):
        z=np.ones(6);z[k]=2;B=E*np.sqrt(z)
        s,U=np.linalg.eigh(-B.T@B)
        return (U*np.exp(-1j*s*np.pi/32))@U.T
    A=[step(star[(j+1)%3])@step(star[j])@U0 for j in range(3)]
    B=[step(opp[(j+1)%3])@step(opp[j])@U0 for j in range(3)]
    gram=lambda x,y:np.array([[np.linalg.det(a.conj().T@b) for b in y] for a in x])
    return gram(A,A),gram(A,B)

def flavor():
    A,B=overlaps()
    XX=np.array([Y(h)*A for h in allrays]);WW=np.array([Y(h)*B for h in allrays])
    # same unsymmetrized down-heavy blocks, but up and Majorana are symmetric by requirement
    XXs=(XX+XX.transpose(0,2,1))/2
    up=[D@x@D for x in XXs];upS=[np.linalg.svd(m) for m in up]
    assert np.max(abs(np.array(up)-np.array(up).transpose(0,2,1)))<1e-13
    targets=np.array([7e-6,.0036,9.5e-4,.019,.013,.225,.041,.0037,3e-5])
    # determine all discrete quark-passing heights, no optimization
    passes=[];quark_cases=0;best=0
    for a,b in it.product(range(9),repeat=2):
        H=np.concatenate([XX[a]@D,rho*WW[b]@D],axis=1)
        Q=np.linalg.qr(H.conj().T,mode='complete')[0][:,3:]
        for k,l in it.product(range(9),repeat=2):
            down=D@np.concatenate([XX[k]@D,WW[l]@D],axis=1)@Q/np.sqrt(2)
            V,t,_=np.linalg.svd(down)
            if t[-1]<1e-10*t[0] or min(abs(np.diff(t))/t[0])<1e-9:continue
            for m,(U,s,_) in enumerate(upS):
                if s[-1]<1e-10*s[0] or min(abs(np.diff(s))/s[0])<1e-9:continue
                C=U[:,::-1].conj().T@V[:,::-1];J=abs(np.imag(C[0,0]*C[1,1]*C[0,1].conj()*C[1,0].conj()))
                v=np.array([s[2]/s[0],s[1]/s[0],t[2]/t[0],t[1]/t[0],t[0]/s[0],abs(C[0,1]),abs(C[1,2]),abs(C[0,2]),J])
                hits=int(((v>=targets/3)&(v<=3*targets)).sum());best=max(best,hits);quark_cases+=1
                if hits==9:passes.append(([a,b,k,l,m],v.tolist()))
    lep=[];pairs=list(it.product(range(9),repeat=2))
    targetl=np.array([2.8e-4,.0588,1.6,.307/.693,.561/.439,.022,.0296])
    # Test physical symmetric Majorana plus fixed coherent rank-one additions
    # selected from existing primitive tensor coefficients (0,1,9); no continuous fit.
    for ids,qvals in passes:
      a,b,k,l,m=ids;H=np.concatenate([XX[a]@D,rho*WW[b]@D],axis=1);Q=np.linalg.qr(H.conj().T,mode='complete')[0][:,3:]
      down=D@np.concatenate([XX[k]@D,WW[l]@D],axis=1)@Q/np.sqrt(2);db=np.linalg.svd(down,compute_uv=False)[0]
      tables=np.array([(D@np.concatenate([XX[i]@D,WW[j]@D],axis=1)@Q).T/np.sqrt(2) for i,j in pairs])
      U,s,_=np.linalg.svd(tables);vals=np.array([s[:,2]/s[:,0],s[:,1]/s[:,0],s[:,0]/db]).T
      for mode,lam in [("rank_one",0.),("rank_one",1.),("rank_one",9.),("paired",1.),("paired",9.)]:
        # Fixed rank-one coherent Majorana coupling with the same actual height.
        # h0 phase convention as given by vacuum ray; coefficient signs supplied.
        nvs=[];nspec=[];ind=[]
        for i,X in enumerate(XXs):
          h=allrays[i]
          # Pairing channel differs from diagonal h h^T: another dynamically
          # available chirp ray can pair off-diagonally with the selected h.
          # Overall scalar still restricted to primitive values 1 and 9.
          cross=[(None,np.outer(h,h))] if mode=='rank_one' else [(j,(np.outer(h,hp)+np.outer(hp,h))/np.sqrt(2)) for j,hp in enumerate(chirp)]
          for j,T in cross:
            Major=D@(X+lam*T)@D
            assert np.max(abs(Major-Major.T))<1e-12
            if np.linalg.cond(Major)>1e10:continue
            mat=tables@np.linalg.solve(Major,tables.swapaxes(1,2));assert np.max(abs(mat-mat.swapaxes(1,2)))<1e-7
            un,sn,_=np.linalg.svd(mat);nvs.extend(un);nspec.extend(sn);ind.extend([(i,j,p) for p in pairs])
        nvs=np.array(nvs);ss=np.array(nspec)**2
        P=abs(U[:,None,:,::-1].conj().swapaxes(-1,-2)@nvs[None,:,:,::-1])**2
        with np.errstate(divide='ignore',invalid='ignore'):
            obs=np.stack([P[:,:,0,1]/P[:,:,0,0],P[:,:,1,2]/P[:,:,2,2],P[:,:,0,2],np.broadcast_to((ss[:,1]-ss[:,2])/(ss[:,0]-ss[:,2]),P.shape[:2])],axis=-1)
        rv=np.concatenate([np.broadcast_to(vals[:,None,:],obs.shape[:2]+(3,)),obs],axis=2)
        valid=np.isfinite(rv).all(-1)
        valid&=(np.min(abs(np.diff(s,axis=1))/s[:,:1],axis=1)[:,None]>1e-9)&(np.min(abs(np.diff(ss,axis=1))/np.maximum(ss[:,:1],1e-300),axis=1)[None,:]>1e-9)
        match=((rv>=targetl/3)&(rv<=targetl*3)).sum(-1)
        gd=np.argwhere(valid&(match==7))
        score=np.linalg.norm(np.log(np.maximum(rv,1e-50)/targetl),axis=-1);score[~valid]=np.inf
        ti,ui=np.argwhere(score<=score.min()+1e-8)[0]
        missing=(~((rv>=targetl/3)&(rv<=targetl*3)))[valid&(match==6)]
        lep.append(dict(quark_ids=ids,channel=mode,lambda_coherent=lam,tested=int(valid.sum()),best=int(match[valid].max()),all7=len(gd),six_hit_missing_counts=missing.sum(0).tolist(),nearest=rv[ti,ui].tolist(),nearest_log_distance=float(score[ti,ui]),examples=[dict(lep_indices=pairs[t],neutrino_indices=ind[u],observables=rv[t,u].tolist()) for t,u in gd[:10]]))
    return dict(quark_trials=9**5,quark_valid=quark_cases,quark_best=best,quark_passes=passes,lepton=lep)
def main():
    out=dict(local=local_test(),chain=[chain(N) for N in range(3,9)],eraser=eraser(),flavor=flavor())
    print(out['local'],out['chain'],out['eraser'],out['flavor'],flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2,default=lambda x:x.item())+'\n')
if __name__=='__main__':main()
