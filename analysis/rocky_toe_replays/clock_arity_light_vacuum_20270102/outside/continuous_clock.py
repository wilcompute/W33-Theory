"""Exact Fourier/renewal continuous autonomous qutrit QEC clock."""
import numpy as np,itertools as it,json,math
from pathlib import Path
Q=3
H=np.zeros((4,9),dtype=np.int64)
for i in range(3):H[i,3*i:3*i+3]=1
H[3]=np.tile([0,1,2],3)
x=np.kron([0,1,2],[0,1,2])
assert not np.any(H@H.T%3) and not np.any(H@x%3) and x@x%3==1
# X^a Z^b errors, syndrome H*a,H*b, logical x*a,x*b; syndrome measurement sign convention absorbed.
steps=[]
for i in range(9):
 for a,b in it.product(range(Q),repeat=2):
    if a or b:steps.append(np.r_[a*H[:,i],b*H[:,i],a*x[i],b*x[i]]%Q)
steps=np.asarray(steps);assert len(set(map(tuple,steps)))==72
def labels(k):return np.indices((3,)*k).reshape(k,-1).T.astype(np.int64)
def encode(V):return np.asarray(V)@(3**np.arange(np.asarray(V).shape[-1]-1,-1,-1))
def shifts(A,steps=steps):return sum((np.roll(A,tuple(v),axis=tuple(range(A.ndim))) for v in steps),np.zeros_like(A))
def build_counts():
 A=np.zeros((3,)*10,np.int64);A[(0,)*10]=1
 counts=[A.reshape(6561,9).copy()]
 for n in range(1,6):
    A=shifts(A)
    assert A.sum()==72**n
    counts.append(A.reshape(6561,9).copy())
 return counts
def decoder():
    # BFS on 6561 syndromes, deterministic first encountered min physical jump count.
    dist=np.full(6561,-1,dtype=int);ds=np.zeros((6561,2),int);ds[0]=0;dist[0]=0
    syn=labels(8);front=np.array([0],int);layer=0
    while len(front):
        T=encode((syn[front,None,:]+steps[None,:,:8])%3).reshape(-1)
        U=(ds[front,None,:]+steps[None,:,8:])%3;U=U.reshape(-1,2)
        new=T[dist[T]<0];uv=U[dist[T]<0]
        vals,first=np.unique(new,return_index=True)
        dist[vals]=layer+1;ds[vals]=uv[first]
        front=vals;layer+=1
    assert np.all(dist>=0) and np.count_nonzero(dist==1)==72
    return encode(ds),dist,ds
def modes():
    A=labels(10)
    # all shifts come in additive inverse pairs; count nonzero dot characters, eigen = -3/2 times fraction nonzero
    k=(A@steps.T%3!=0).sum(axis=1)
    assert k[0]==0 and np.count_nonzero(k==0)==1
    return (-1.5*k/72).reshape((3,)*10),k
def distribution(r,z,eig):
    # kappa=1, Laplace weight exp(-z T)
    F=1/(1+z-r*eig)
    return np.fft.ifftn(F).real.reshape(6561,9)
def decoder_dist(mu,d):
    # sum over each syndrome and all logical cosets after subtracting correction
    log=labels(2);out=np.zeros(9);dd=labels(2)[d]
    for l in range(9):
        idx=encode((log[l]+dd)%3);out[l]=mu[np.arange(6561),idx].sum()
    return out
def shannon(p):
    p=np.asarray(p);p=p[p>0];return float(-np.sum(p*np.log(p)))
def main():
    counts=build_counts();dec,dist,_=decoder();eig,k=modes()
    # exact fault count at each number of independent physical events, deterministic minimum-weight and per-order best
    hist=[]
    for n,A in enumerate(counts):
      den=72**n;bad=int(den-A[np.arange(6561),dec].sum())
      best=int(den-A.max(axis=1).sum())
      silent=int(A[0,1:].sum());zeros=int(A[0].sum())
      hist.append({"n":n,"histories":den,"min_weight_bad":bad,"per_order_best_bad":best,"silent_nonidentity":silent,"zero_syndrome":zeros})
    assert hist[1]["min_weight_bad"]==0 and hist[2]["silent_nonidentity"]==0 and hist[3]["silent_nonidentity"]==0 and hist[4]["silent_nonidentity"]>0
    # Leading-order MAP decoder respects shorter paths; ties at n=2 choose largest multiplicity.
    ordered=np.stack([A for A in counts],axis=0);maplow=np.zeros(6561,int)
    for s in range(6561):
        ids=list(range(9)); 
        for n in range(len(counts)):
            a=ordered[n,s,ids];best=a.max();ids=[i for i,v in zip(ids,a) if v==best]
            if len(ids)==1:break
        maplow[s]=ids[0]
    for n in (0,1,2):assert np.all(ordered[n,np.arange(6561),maplow].sum()>=ordered[n,np.arange(6561),dec].sum())
    lowbad=int(72**2-counts[2][np.arange(6561),maplow].sum())
    rows=[];worst=0
    # ratio r = total physical fault rate / correction rate; kappa=1
    for r in (0.0001,.001,.01,.03,.1,.3,1.,3.,10.,30.,100.):
        mu=distribution(r,0,eig);assert mu.min()>-1e-14 and abs(mu.sum()-1)<1e-13
        p=mu.sum(axis=1);p0=p[0];c=1-p0
        # forward reset resolvent equation using shifts directly (independent computational check)
        flat=mu.reshape((3,)*10);rhs=(1+r)*flat-r*shifts(flat)/72
        rhs[(0,)*10]-=1;res=float(np.max(abs(rhs)));worst=max(worst,res);assert res<1e-12
        # syndrome-only inverse Laplace zero-syndrome amplitude and T-weight
        eigs=eig[...,0,0]
        p0check=float(np.mean(1/(1-r*eigs)));assert abs(p0-p0check)<1e-13
        tzero=float(np.mean(1/(1-r*eigs)**2));tx=1-tzero
        fano=1-2*tx+2*c
        zmode=-r*eigs/(1-r*eigs)
        dispersion_excess=2*float(np.var(zmode))
        assert abs(fano-(c*c+(1-c)**2+dispersion_excess))<1e-13
        assert fano>=.5+.5/6561-1e-13
        # actual tick interarrival Laplace transform; finite differences check first derivative
        def LT(z):
            A0=float(np.mean(1/(1+z-r*eigs)));A1=1/(1+z)-A0
            return A1/(1-A0)
        h=min(1e-6,r*1e-4)
        est=(LT(-h)-LT(h))/(2*h)
        assert abs(est*c-1)<1e-6
        opt=mu.argmax(axis=1);opt[0]=0
        # first-order errors must be corrected by low-noise MAP.
        if r<=.1:assert np.all(opt[dist==1]==dec[dist==1])
        md=decoder_dist(mu,dec);od=decoder_dist(mu,opt)
        bad=float(md[1:].sum());badopt=float(od[1:].sum())
        silent=float(mu[0,1:].sum());assert badopt<=bad+1e-14 and bad>=silent-1e-14
        # entropy of actual *nonzero syndrome labels* (time flags ignored).
        Htick=shannon(p[1:]/c)
        # direct truncated geometric noise-history sum for r<=.03; compare to proven missing-tail bound.
        if r<=.03:
            a=r/(1+r);approx=sum((a**n/(1+r))*A/(72**n) for n,A in enumerate(counts))
            err=float(np.abs(mu-approx).sum());assert abs(err-a**len(counts))<1e-12
        else:err=None
        # joint early effect of two rounds: independent increments compose by logical convolution.
        O=od.reshape(3,3);conv=np.fft.ifftn(np.fft.fftn(O)**2).real
        assert abs(conv.sum()-1)<1e-13
        rows.append({"r":r,"tick_rate_per_kappa":c,"tick_rate_per_lambda":c/r,"tick_Fano_long_time":fano,"spectral_variance_excess":dispersion_excess,"mean_intertick_per_inverse_kappa":1/c,"tick_syndrome_entropy_nats":Htick,"record_entropy_rate_per_kappa":c*Htick,"record_entropy_rate_per_lambda":c*Htick/r,"min_weight_logical_increment_rate_per_kappa":bad,"MAP_logical_increment_rate_per_kappa":badopt,"MAP_logical_increment_rate_per_lambda":badopt/r,"MAP_failure_fraction_per_attempt":badopt,"MAP_active_failure_fraction_per_tick":(badopt-silent)/c,"silent_logical_increment_rate_per_kappa":silent,"logical_increment_distribution":od.tolist(),"logical_two_attempt_return_probability":float(conv[0,0]),"MAP_changed_decoder_syndromes":int(np.count_nonzero(opt!=dec)),"resolvent_residual":res,"geometric_tail_error":err})
    # Independent event-driven stochastic control: sample actual durations, noise counts and shifts.
    rng=np.random.default_rng(259);reps=180000;sim=[]
    for r in (.1,1.,3.):
        T=rng.exponential(size=reps);n=rng.poisson(r*T);v=np.zeros((reps,10),dtype=np.int16)
        for j in range(n.max()):
            ix=np.flatnonzero(n>j);v[ix]=(v[ix]+steps[rng.integers(72,size=len(ix))])%3
        s=encode(v[:,:8]);l=encode(v[:,8:])
        X=(s!=0).astype(float);rate=X.sum()/T.sum()
        fano=float(np.sum((X-rate*T)**2)/X.sum())
        mu=distribution(r,0,eig);opt=mu.argmax(axis=1);opt[0]=0
        bad=float(np.mean(l!=opt[s]));sim.append({"r":r,"reps":reps,"tick_rate":float(rate),"Fano":fano,"logical_rate_per_attempt":bad})
        row=next(a for a in rows if a["r"]==r)
        assert abs(rate-row["tick_rate_per_kappa"])<.006 and abs(fano-row["tick_Fano_long_time"])<.035 and abs(bad-row["MAP_failure_fraction_per_attempt"])<.005
    out={"stochastic_controls":sim,"stabilizer_rows":H.tolist(),"logical_pair":x.tolist(),"physical_steps":steps.tolist(),"syndrome_min_weight_distribution":{str(i):int((dist==i).sum()) for i in set(dist)},"independent_fault_census":hist,"low_order_MAP_two_fault_bad":lowbad,"low_order_MAP_two_fault_fraction":lowbad/72**2,"four_fault_silent_fraction":hist[4]["silent_nonidentity"]/72**4,"decoder":dec.tolist(),"noise_mode_nonzero_count_histogram":{str(i):int((k==i).sum()) for i in set(k)},"rows":rows,"worst_resolvent_residual":worst}
    Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+"\n")
    print(hist,"low MAP two bad",lowbad, "max res",worst)
    for row in rows:print(row["r"],row["tick_rate_per_lambda"],row["tick_Fano_long_time"],row["MAP_logical_increment_rate_per_lambda"],row["silent_logical_increment_rate_per_kappa"],row["tick_syndrome_entropy_nats"])
    print("PASS 59049 cosets, full Fourier and direct convolution, exact histories")
if __name__=="__main__":main()
