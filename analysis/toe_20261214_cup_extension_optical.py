"""Extended cup-product code, extension groups, metric QFI, optical mesh and exchange-gap controls."""
import numpy as np
from itertools import product, permutations, combinations
from pathlib import Path
from collections import Counter
import json, math
from scipy.linalg import eigh
from scipy.integrate import quad
HERE=Path(__file__).parent
def cup():
    rng=np.random.default_rng(20261214); rows=[]
    def parity(p):return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
    for L in (3,4):
        coords=np.array(list(product(range(L),repeat=4)),int)
        ix={tuple(v):i for i,v in enumerate(coords)}
        simplices=[]; signs=[]
        for v in coords:
            for p in permutations(range(4)):
                x=v.copy(); vs=[ix[tuple(x)]]
                for j in p:
                    x=x.copy();x[j]=(x[j]+1)%L;vs.append(ix[tuple(x)])
                order=np.argsort(vs);simplices.append(np.array(vs)[order]);signs.append(parity(p)*parity(order))
        S=np.array(simplices);signs=np.array(signs)
        # Global vertex order for Alexander-Whitney product.
        raw=coords[S[:,1:]]-coords[S[:,:-1]]
        step=np.where(raw>L//2,raw-L,np.where(raw<-(L//2),raw+L,raw))
        seam=(step-raw)//L
        # all triangulation edges and triangle flatness on representatives.
        edges={tuple(e) for i,j in combinations(range(5),2) for e in S[:,[i,j]]}
        assert len(edges)==15*L**4
        # Check oriented fundamental cycle boundary cancels exactly.
        boundary=Counter()
        for j in range(5):
            for simplex,sgn in zip(np.delete(S,j,axis=1),signs):
                boundary[tuple(simplex)]+=int(sgn)*(-1)**j
        assert not any(boundary.values())
        def evalcup(H,P):
            val=np.einsum('sij,ij->si',seam,H)
            val+=np.stack([P[i,S[:,i+1]]-P[i,S[:,i]] for i in range(4)],axis=1)
            return int(np.sum(signs*np.prod(val%3,axis=1))%3)
        trials=0
        for _ in range(100):
            H=rng.integers(0,3,(4,4));P=rng.integers(0,3,(4,len(coords)))
            det=round(np.linalg.det(H))%3
            assert evalcup(H,P)==det and evalcup(H,np.zeros_like(P))==det, (L,H.tolist(),det,evalcup(H,P),evalcup(H,np.zeros_like(P)))
            trials+=1
        P=rng.integers(0,3,(4,len(coords)))
        for a,b,x1,x2,y1,y2 in product(range(3),repeat=6):
            H=np.array([[a,0,0,0],[0,b,0,0],[0,0,x1,x2],[0,0,-y2,y1]])
            assert evalcup(H,P)==a*b*(x1*y1+x2*y2)%3
        rows.append(dict(L=L,vertices=len(coords),edges_per_block=len(edges),simplices=len(S),
                         logical_qutrits_per_block=4,logical_basis_checks=729,random_gauge_checks=trials))
    return rows
def extensions():
    F=np.array([[-1,0,0,2],[0,-1,2,-1],[1,1,-2,-1]])
    def amb(k):
        a=[1]
        for d in k:
            b=[int(d+1),0] if d>=0 else [0,int(-d-1)] if d<=-2 else [0,0]
            a=np.convolve(a,b).tolist()
        return a
    out=[]
    for i,j in product(range(3),repeat=2):
        if i==j:continue
        k=F[i]-F[j];a=amb(k);b=amb(k-2)
        assert all(not(x and y) for x,y in zip(a,b))
        h=[int(a[q]+b[q+1]) for q in range(4)]
        assert all(x%2==0 for x in h)
        out.append(dict(source=j+1,target=i+1,degree=k.tolist(),upstairs=h,downstairs=[x//2 for x in h]))
    t=np.array([10,40,40,41])
    s=np.array([sum(t[i]*t[j] for i,j in combinations(range(4),2) if a not in (i,j)) for a in range(4)])
    slopes=F@s
    assert slopes[0]<0 and slopes[0]+slopes[2]<0 and slopes[1]>0
    assert next(x for x in out if x['source']==2 and x['target']==1)['downstairs']==[0]*4
    return dict(ext=out,nearby_Kahler_numerators=t.tolist(),slope_numerators=slopes.tolist(),
                extension_chain=[2,3,1],iterated_extension_lift_dimension=9,
                chiral_cohomology_preserved=[0,0,3,0])
def qfi():
    # For real scalar field, per volume integral k^4 |fhat(2k)|^2/(30*pi^2)
    # Gaussian time profile f=exp(-t^2/(2T^2)), h tensor Frobenius norm1.
    rows=[]
    for T in (.25,.5,1,2,4):
        integral=quad(lambda k:k**4*2*np.pi*T*T*np.exp(-4*T*T*k*k),0,np.inf,epsabs=1e-11)[0]/(30*np.pi**2)
        analytic=1/(1280*np.sqrt(np.pi)*T**3)
        assert abs(integral-analytic)<1e-10
        # Einstein quadratic temporal term scales as int f'^2, no normalization G.
        eh=np.sqrt(np.pi)/(2*T)
        rows.append(dict(T=T,QFI_per_volume=float(integral),two_derivative_norm=float(eh),ratio=float(integral/eh)))
    # Gaussian time derivative fourth power: QFI = 1/(960 pi) int f''^2.
    return rows
def optical():
    g=json.loads((HERE/'toe_20261214_schlafli_independent_results.json').read_text())['geometry']
    M=np.array([[int(i in s) for i in range(45)] for s in g['W33_to_GQ_spreads']])
    N=np.array([[int(i in s) for i in range(27)] for s in g['incidence_lines']])
    P0=np.ones((45,45))/45;W=(M.T@M-72*P0)/12;C=(N@N.T-15*P0)/6
    # Select common basis of W,C,P0 by diagonalization of W+2C.
    lam,Q=eigh(W+2*C);w=lam>.5;w &= lam<1.5;c=lam>1.5
    def compile_real(Q):
        R=Q.copy();gates=[]
        for j in range(len(Q)):
            for i in range(len(Q)-1,j,-1):
                a,b=R[i-1,j],R[i,j]
                if abs(b)<1e-13:continue
                theta=np.arctan2(b,a);cs=np.cos(theta);sn=np.sin(theta)
                R[[i-1,i]]=np.array([[cs,sn],[-sn,cs]])@R[[i-1,i]]
                gates.append((i-1,i,float(theta)))
        diag=np.sign(np.diag(R));assert np.max(abs(R-np.diag(diag)))<1e-10
        return gates,diag
    gates,diag=compile_real(Q)
    # Reconstruct Q from its row elimination sequence (physical Givens).
    def mesh(gates,diag,noise,rng):
        R=np.diag(diag)
        for i,j,t in reversed(gates):
            t+=rng.normal(0,noise);cs=np.cos(t);sn=np.sin(t)
            R[[i,j]]=np.array([[cs,-sn],[sn,cs]])@R[[i,j]]
        return R
    rng=np.random.default_rng(188);assert np.max(abs(mesh(gates,diag,0,rng)-Q))<1e-10
    # Uniform control vector can be prepared by 39 two-mode rotations, exact explicit orthogonal completion.
    s=np.ones(40)/np.sqrt(40);G=np.eye(40);ctrl=[]
    for i in range(39,0,-1):
        v=G@s;t=np.arctan2(v[i],v[i-1]);cs,sn=np.cos(t),np.sin(t)
        G[[i-1,i]]=np.array([[cs,sn],[-sn,cs]])@G[[i-1,i]];ctrl.append((i-1,i,float(t)))
    assert np.max(abs(G@s-np.eye(40)[0]))<1e-12
    V=Q[:,c];ini=np.broadcast_to(V[None,:,:]/np.sqrt(40),(40,45,20)).copy()
    z=(-1+1j*np.sqrt(15))/4;sign=1-2*M
    target=np.einsum('ij,pjk->pik',W,sign[:,:,None]*ini)/np.sqrt(.4)
    # Reconstructed calibrated mesh error, plus phase errors, mode-independent stage loss.
    def sim(sigma,loss):
        U=mesh(gates,diag,sigma,rng); WP=U[:,w]@U[:,w].T;CP=U[:,c]@U[:,c].T
        def A(x):return x*sign[:,:,None]*np.exp(1j*rng.normal(0,sigma,(40,45,1)))*np.sqrt(1-loss)
        def T(x):return (x+(z*np.exp(1j*rng.normal(0,sigma))-1)*np.einsum('ij,pjk->pik',WP,x))*np.sqrt(1-loss)
        def S(x):return (x+(z*np.exp(1j*rng.normal(0,sigma))-1)*(CP@x.mean(0))[None,:,:])*np.sqrt(1-loss)
        out=A(S(A(T(A(ini)))))
        out=out.reshape(-1,20);tar=target.reshape(-1,20)
        # normalized process fidelity against desired isometry, conditional on uniform survival.
        surv=float(np.trace(out.conj().T@out).real/20)
        fidelity=abs(np.trace(tar.conj().T@out)/20)**2/surv
        return [surv,float(fidelity)]
    ideal=sim(0,0);assert abs(ideal[1]-1)<1e-12
    rows=[]
    for sigma in (.001,.005,.01,.02):
        arr=np.array([sim(sigma,.01) for _ in range(12)])
        rows.append(dict(sigma=sigma,survival=float(arr[:,0].mean()),conditional_process_fidelity_mean=float(arr[:,1].mean()),
                         conditional_process_fidelity_min=float(arr[:,1].min())))
    return dict(carrier_givens=len(gates),control_givens=len(ctrl),joint_modes=1800,ideal=ideal,
                phase_mask_modes=360,noise=rows,carrier_mesh=gates,carrier_diagonal=diag.tolist(),control_mesh=ctrl)
def gap():
    # Variational compression to first nonzero cumulative coordinate j.
    # stationary mass proportional to 3^(d-j); move left rate2, move right averaged2/3.
    rows=[]
    for n in (2,3,4,5,8,16,32,64):
        d=2*n;L=np.diag([2/3]+[8/3]*(d-2)+[2.])
        for j in range(d-1):L[j,j+1]=L[j+1,j]=-np.sqrt(4/3)
        ev=np.linalg.eigvalsh(L)
        exact=8/3-4/np.sqrt(3)*np.cos(np.pi/d)
        assert abs(ev[0])<1e-12 and abs(ev[1]-exact)<1e-12
        rows.append(dict(rank=n,unnormalized_upper_bound=float(exact),normalized_upper_bound=float(exact/(4*n))))
    # verify exact transition counts by enumeration projective normalization not needed.
    checks=[]
    for d in (4,6,8):
        count=np.zeros((d,d),int)
        for v in product(range(3),repeat=d):
            if not any(v):continue
            j=next(i for i,x in enumerate(v) if x)
            for i in range(d):
                a=v[i-1] if i else 0;b=v[i+1] if i<d-1 else 0
                for t in (1,2):
                    w=list(v);w[i]=(w[i]+t*(b-a))%3
                    k=next(i for i,x in enumerate(w) if x);count[j,k]+=1
        for j in range(d):
            size=2*3**(d-j-1)
            if j:assert count[j,j-1]==2*size
            if j<d-1:assert count[j,j+1]*3==2*size
        checks.append(dict(d=d,transition_counts=count.tolist()))
    return dict(bounds=rows,exact_small_rank_counts=checks,limiting_unnormalized_upper_bound=float(8/3-4/np.sqrt(3)))
def main():
    out={}
    for k,f in [('cup',cup),('extensions',extensions),('qfi',qfi),('optical',optical),('gap',gap)]:
        out[k]=f();print(k,json.dumps(out[k] if k!='optical' else {a:b for a,b in out[k].items() if 'mesh' not in a and a!='carrier_diagonal'}),flush=True)
    (HERE/'toe_20261214_cup_extension_optical_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
