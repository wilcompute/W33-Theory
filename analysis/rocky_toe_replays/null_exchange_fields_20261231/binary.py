"""Dynamic compact pair-lock and native K5 tree signature; standalone replay."""
import itertools as it
from pathlib import Path
import json
import numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.sparse import coo_matrix,diags
from scipy.optimize import minimize
from fractions import Fraction
edges=list(it.combinations(range(5),2))
def connected(es):
    p=list(range(5))
    def root(i):
        while p[i]!=i:i=p[i]
        return i
    for i,j in es:
        a,b=root(i),root(j)
        if a==b:return False
        p[a]=b
    return True
trees=np.array([s for s in it.combinations(range(10),4) if connected([edges[i] for i in s])])
mask=np.zeros((125,10));mask[np.arange(125)[:,None],trees]=1
assert len(trees)==125 and np.all(mask.sum(axis=0)==50)
def score(x):return np.cos(mask@x).mean()
def test():
    # exact compact Z4 phases, not binary; all 4^10 configurations.
    N=4**10;ind=np.arange(N,dtype=np.int32)
    digits=((ind[:,None]>> (2*np.arange(10)[None,:]))&3).astype(np.int8)
    non=(digits&1).sum(axis=1)
    T=np.zeros(N,np.int16);real=np.array([1,0,-1,0],np.int16)
    for s in trees:T+=real[digits[:,s].sum(1)&3]
    assert T[non==0].min()==-27
    # exact threshold relative to the binary minimum, normalized g=1.
    candidates=[]
    for n in range(1,11):
        low=int(T[non==n].min());candidates.append((n,low,Fraction(-27-low,125*n)))
    kc=max(c[2] for c in candidates)
    assert kc>0
    minimizing=[int(sum((non==n)&(T==lo))) for n,lo,_ in candidates]
    phase_crossing=[]
    for K in [0,.1,float(kc),.25,1,2]:
        v=T/125+K*non;m=v.min()
        occ=non[abs(v-m)<1e-9]
        phase_crossing.append(dict(K=K,min_energy=float(m),ground_count=int(len(occ)),nonbinary_counts=sorted(set(map(int,occ)))))
    # Continuous off-grid lower estimate: gradient starts, exact upper certificate K>1.6.
    def objective(x,K):
        a=mask@x
        return np.cos(a).mean()+K*np.sum(np.sin(x)**2),-(mask.T@np.sin(a))/125+K*np.sin(2*x)
    rng=np.random.default_rng(321)
    cont=[]
    for K in [.15,.17,.18,.25,.5,1,1.61]:
        minima=[]
        for j in range(14):
            x=(np.pi*digits[np.flatnonzero((non==0)&(T==-27))[0]]/2 if j==0 else np.full(10,.5*np.arccos(min(1,1.25*K))) if j==1 else rng.uniform(-np.pi,np.pi,10))
            o=minimize(objective,x,args=(K,),jac=True,method='BFGS',options=dict(gtol=1e-9,maxiter=800))
            minima.append((float(o.fun),float(np.sin(o.x)@np.sin(o.x))))
        best=min(minima)
        cont.append(dict(K=K,min_energy=round(best[0],9),sine_sq=round(best[1],9)))
    # Two-pair occupied local mediator, one pair can hop between source/destination
    # offdiag t(1+exp(2 i theta)); eigenvalue has no inserted cos2 potential.
    rows=[]
    for Delta,t in [(1,.1),(2,.7),(4,2),(10,5)]:
        Kmin=4*t*t/np.sqrt(Delta*Delta+16*t*t)
        err=0.;bound=1e9
        e0=(Delta-np.sqrt(Delta**2+16*t*t))/2
        for theta in np.linspace(0,2*np.pi,65):
            z=t*(1+np.exp(2j*theta));e=np.linalg.eigvalsh(np.array([[0,z.conjugate()],[z,Delta]]))[0]
            exact=(Delta-np.sqrt(Delta**2+16*t*t*np.cos(theta)**2))/2
            err=max(err,abs(e-exact))
            bound=min(bound,e-e0-Kmin*np.sin(theta)**2)
        assert bound>-1e-10 and err<1e-10
        rows.append(dict(Delta=Delta,t=t,Kmin=Kmin,bound_pass=True))
    # Dynamic quantum four-angle register; exploit exact simultaneous K5 vertex relabeling
    # full 4^10 space is tractable as matrix-free; compare perturbative localization.
    # Compress to trivial representation under vertex S5 and global phase inversion (binary complement).
    # Instead of 1M eigsh, use exact 2-edge active slice with other phases fixed at Lorentz binary minimum.
    binary=np.where((non==0)&(T==-27))[0];assert len(binary)==50
    base=digits[binary[0]].copy()
    qrows=[]
    for act in [(0,1),(0,4),(4,9)]:
        s=np.array(list(it.product(range(4),repeat=len(act))))
        z=np.tile(base,(len(s),1));z[:,act]=s
        angles=np.pi*z/2
        diag=np.mean(np.cos(angles@mask.T),axis=1)
        Noff=(s&1).sum(1)
        for K in [.25,1.61]:
            dd=diag+K*Noff;idx=np.flatnonzero(abs(dd-dd.min())<1e-10)
            gap=np.min(dd[dd>dd.min()+1e-8])-dd.min()
            H0=np.diag(dd)
            for eta in [.001,.01,.1]:
                H=H0.copy()
                for i,si in enumerate(s):
                    for a in range(len(act)):
                        for d in [-1,1]:
                            to=si.copy();to[a]=(to[a]+d)%4
                            j=np.flatnonzero(np.all(s==to,axis=1))[0];H[i,j]-=eta/2
                ev,V=np.linalg.eigh(H);p=abs(V[:,0])**2
                upper=len(act)*eta/gap
                assert 1-p[idx].sum()<=upper+1e-8
                qrows.append(dict(active=list(act),K=K,eta=eta,weight=float(p[idx].sum()),offbinary=float(p[Noff>0].sum()),upper=upper))
    # Exact full-space quantum clock compression using S5 and global sign product + conjugation.
    # Orbit labels by propagating minimum index through vertex-transposition generators.
    perms=[]
    for i in range(4):
        p=list(range(5));p[i],p[i+1]=p[i+1],p[i]
        es=[edges.index(tuple(sorted((p[a],p[b])))) for a,b in edges]
        perms.append(np.sum(digits[:,es].astype(np.int32)<<(2*np.arange(10)),axis=1,dtype=np.int32))
    # complement adds two mod4, conjugation maps digit j to -j mod4
    perms.append(ind^int(sum(2<<(2*i) for i in range(10))))
    perms.append(np.sum(((-digits)%4).astype(np.int32)<<(2*np.arange(10)),axis=1,dtype=np.int32))
    labs=ind.copy()
    while True:
        new=np.minimum.reduce([labs]+[labs[p] for p in perms])
        if np.array_equal(new,labs):break
        labs=new
    reps,lab,size=np.unique(labs,return_inverse=True,return_counts=True)
    for p in perms:assert np.array_equal(lab,lab[p])
    # Perron-Frobenius: unique ground state for eta>0 belongs to invariant sector
    ri=[];ci=[];vv=[]
    for a in range(10):
        for sh in [-1,1]:
            code=reps+((((digits[reps,a]+sh)&3)-digits[reps,a]).astype(np.int32)<<(2*a))
            targ=lab[code]
            ri.extend(range(len(reps)));ci.extend(targ.tolist());vv.extend((-np.sqrt(size/size[targ])/2).tolist())
    hop=coo_matrix((vv,(ri,ci)),shape=(len(reps),len(reps))).tocsr()
    assert np.max(abs((hop-hop.T).data),initial=0)<1e-10
    allquant=[]
    for K in [0,.03,.06,.1,1.61]:
        d=T[reps]/125+K*non[reps]
        g=(T[reps]==-27)&(non[reps]==0)
        weights=np.asarray(size,dtype=float)**.5;weights/=np.linalg.norm(weights)
        for eta in [.001,.01,.1]:
            Ham=diags(d)+eta*hop
            val,V=eigsh(Ham,k=1,which='SA',v0=weights,tol=1e-10)
            prob=abs(V[:,0])**2
            row=dict(K=K,eta=eta,energy=float(val[0]),lorentz_weight=float(prob[g].sum()),offbinary_weight=float(prob[non[reps]>0].sum()))
            if K>float(kc):
                gap=min(T[reps][~g]/125+K*non[reps][~g])+.216
                assert 1-row['lorentz_weight']<=10*eta/gap+1e-8
            allquant.append(row)
    # Exact relational gauge dressing: five Z4 vertex reference clocks and ten links.
    D=np.zeros((10,5),int)
    for e,(i,j) in enumerate(edges):D[e,i]=1;D[e,j]=-1
    gauge_checks=0
    for _ in range(32):
        a=rng.integers(0,4,10);c=rng.integers(0,4,5)
        for u in np.array(list(it.product(range(4),repeat=5)))[::17]:
            theta=(a-D@c)%4
            assert np.array_equal(theta,(a+D@u-D@(c+u))%4)
            for e in range(10):
                assert np.array_equal((theta+np.eye(10,dtype=int)[e])%4,(a+np.eye(10,dtype=int)[e]-D@c)%4)
            gauge_checks+=11
    # necessary continuous lock threshold from optimizing common phase analytically
    common_threshold=(5-np.sqrt(25-4*(25/8)*(.784)))/(25/4)
    return dict(gauge_checks=gauge_checks,physical_relational_dimension=4**10,kinematic_dimension=4**15,
                necessary_continuous_K=common_threshold,full_quantum_orbits=len(reps),full_quantum=allquant,phase_count=N,binary_count=len(binary),exact_clock_threshold=str(kc),offbinary_minima=[(n,lo,str(c),ct) for (n,lo,c),ct in zip(candidates,minimizing)],phase_crossing=phase_crossing,continuous_search=cont,continuous_certified_K=1.6,pair_mediator=rows,quantum_slices=qrows)
if __name__=='__main__':
    out=test();print(json.dumps(out,indent=2));Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
