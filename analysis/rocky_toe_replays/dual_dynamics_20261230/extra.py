#!/usr/bin/env python3
"""Entanglement-assisted occupied-arm witness: exact Pascal, loss, tail, and quantum replay."""
import argparse,itertools,json,math
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

def masks(n):
    return [tuple(i for i in range(n) if x>>i&1) for x in range(1<<n)]

def weight(dims,S):
    return math.prod(dims[j]**2-1 for j in S)

def B(dims,k,probs=None):
    n=len(dims); D2=math.prod(d*d for d in dims)
    return sum(F(weight(dims,S),D2)*(F(1) if probs is None else sum(p for A,p in probs.items() if set(S)<=set(A))) for S in masks(n) if len(S)<=k)

def teleport(d):
    phi=np.eye(d)/np.sqrt(d)
    state=np.einsum('ra,sb->rasb',phi,phi)
    z=np.exp(2j*np.pi/d); W=[]; err=0.; prob=0.
    for a,b in itertools.product(range(d),repeat=2):
        X=np.roll(np.eye(d),a,axis=0); Z=np.diag(z**(b*np.arange(d)))
        U=X@Z; beta=phi@U.T
        raw=np.einsum('as,rasb->rb',beta.conj(),state)
        p=np.linalg.norm(raw)**2
        correct=raw@U # inverse W* on B transposed to the right: (W^T)^T=W
        err=max(err,float(np.max(abs(correct-phi/d))))
        prob=max(prob,float(abs(p-1/d**2)))
        W.append(raw.reshape(-1)*d)
    orth=float(np.max(abs(np.array(W)@np.array(W).conj().T-np.eye(d*d))))
    assert max(err,prob,orth)<1e-12
    return dict(d=d,outcomes=d*d,corrected_vector_residual=err,uniform_probability_residual=prob,bell_orthogonality_residual=orth)

def exact_census(dims):
    n=len(dims); D2=math.prod(d*d for d in dims)
    counts=[0]*(n+1)
    for word in itertools.product(*(range(d*d) for d in dims)):
        counts[sum(x!=0 for x in word)]+=1
    assert sum(counts)==D2
    for k in range(n+1): assert F(sum(counts[:k+1]),D2)==B(dims,k)
    return dict(dimensions=dims,total_outcomes=D2,exact_support_counts=counts,bounds=[str(B(dims,k)) for k in range(n+1)])

def loss_test(dims,independent_survival,seed):
    n=len(dims); all_masks=masks(n); rng=np.random.default_rng(seed)
    ind={A:math.prod(independent_survival[j] if j in A else 1-independent_survival[j] for j in range(n)) for A in all_masks}
    val=rng.integers(1,40,size=len(all_masks)); total=int(val.sum())
    corr={A:F(int(v),total) for A,v in zip(all_masks,val)}
    D2=math.prod(d*d for d in dims); out=[]
    for nm,probs in [('independent',ind),('correlated',corr)]:
        counts={A:[0]*(n+1) for A in all_masks}
        # exact enumeration of generalized Bell correction supports and survival masks
        for word in itertools.product(*(range(d*d) for d in dims)):
            supp={i for i,x in enumerate(word) if x}
            for A in all_masks:
                if supp<=set(A): counts[A][len(supp)]+=1
        arr=[]
        for k in range(n+1):
            actual=sum(p*F(sum(counts[A][:k+1]),D2) for A,p in probs.items())
            expected=B(dims,k,probs)
            assert actual==expected
            if nm=='independent':
                assert expected==sum(F(weight(dims,S),D2)*math.prod(independent_survival[j] for j in S) for S in all_masks if len(S)<=k)
            arr.append(str(actual))
        out.append(dict(model=nm,success=arr,correction_mask_checks=D2*len(all_masks)))
    return dict(dimensions=dims,independent_survival=list(map(str,independent_survival)),rows=out)

def coupling(dims,counts):
    n=len(dims); D2=math.prod(d*d for d in dims)
    w=[B(dims,j)-(B(dims,j-1) if j else 0) for j in range(n+1)]
    p=[F(x,sum(counts)) for x in counts]
    cap=min(B(dims,j)+sum(p[j+1:]) for j in range(n+1))
    # greedy highest W first, find enough K >= W, fill remaining unsuccessfully.
    wleft=w.copy(); pleft=p.copy(); joint=[[F(0) for _ in p]for _ in w]
    for i in reversed(range(n+1)):
        for j in range(i,n+1):
            take=min(wleft[i],pleft[j]); joint[i][j]+=take
            wleft[i]-=take; pleft[j]-=take
    for i,j in itertools.product(range(n+1),repeat=2):
        take=min(wleft[i],pleft[j]);joint[i][j]+=take;wleft[i]-=take;pleft[j]-=take
    assert not any(wleft+pleft)
    greedy=sum(joint[i][j] for i in range(n+1)for j in range(i,n+1))
    assert greedy==cap
    # Independent linear programming replay.
    m=n+1; eq=np.zeros((2*m,m*m)); cost=np.zeros((m,m))
    for i in range(m): eq[i,i*m:(i+1)*m]=1; cost[i,i:]=-1
    for j in range(m): eq[m+j,j::m]=1
    result=linprog(cost.ravel(),A_eq=eq,b_eq=list(map(float,w+p)),bounds=(0,None),method='highs')
    assert result.success and abs(-result.fun-float(cap))<1e-9
    return dict(dimensions=dims,observed_occupied_histogram=list(map(str,p)),sharp_fidelity=str(cap),lp_residual=float(abs(-result.fun-float(cap))))

def random_isometry(rng,m,n):
    A=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
    return np.linalg.qr(A)[0]

def random_reservoir(n,d,trials,seed):
    D=d**n;s=d;c=d;e=math.ceil(D*s/(n*c))
    rng=np.random.default_rng(seed)
    max_nosig=max_upper=max_join=max_coh=max_f=0.
    for _ in range(trials):
        shared=rng.normal(size=(s,D))+1j*rng.normal(size=(s,D))
        shared/=np.linalg.norm(shared)
        V=random_isometry(rng,n*c*e,D*s).reshape(n,c,e,D,s)
        # R, all receiver ancillas B, occupied arm, mode, environment.
        state=np.einsum('rceia,ab->ibrce',V,shared)/np.sqrt(D)
        pre=state.reshape(D*D,-1)
        rho=pre@pre.conj().T
        sig=shared.T@shared.conj()
        max_nosig=max(max_nosig,float(np.max(abs(rho-np.kron(np.eye(D)/D,sig)))))
        branch_f=[]; armamp=[]; inactive_bounds=[]
        for r in range(n):
            branch=state[:,:,r,:,:].reshape((D,)+(d,)*n+(c,e))
            U=random_isometry(rng,d*c,d*c)
            moved=np.moveaxis(branch,(1+r,1+n),(0,1))
            new=(U@moved.reshape(d*c,-1)).reshape(moved.shape)
            new=np.moveaxis(new,(0,1),(1+r,1+n)).reshape(D,D,c,e)
            amp=np.einsum('iice->ce',new)/np.sqrt(D)
            armamp.append(amp)
            branch_f.append(float(np.sum(abs(amp)**2)))
            vac=branch.reshape((d,)*(2*n)+(c,e))
            labels=list(range(2*n))
            for j in reversed(range(n)):
                if j==r:continue
                a=labels.index(j);b=labels.index(n+j)
                vac=np.trace(vac,axis1=a,axis2=b)/np.sqrt(d)
                labels.remove(j);labels.remove(n+j)
            inactive_bounds.append(float(np.sum(abs(vac)**2)))
        f=sum(branch_f); upper=sum(inactive_bounds); cap=float(B([d]*n,1))
        max_upper=max(max_upper,f-upper);max_join=max(max_join,upper-cap)
        max_f=max(max_f,f)
        # full coherent physical protocol depends on how local decoder treats vacuum.
        # Only test its Cauchy algebra, not claim this branch sum is physically implementable.
        amp_cs=float(np.sum(abs(sum(armamp))**2))
        max_coh=max(max_coh,amp_cs-n*f)
        assert f<=upper+1e-10 and upper<=cap+1e-10
    assert max_nosig<1e-10 and max_coh<1e-10
    return dict(n=n,d=d,trials=trials,max_no_signaling_residual=max_nosig,max_joint_fidelity=max_f,cap=float(B([d]*n,1)),maximum_bound_violation=max_upper,maximum_join_violation=max_join,coherent_cauchy_violation=max_coh)

def memory_test():
    p=float(B([3,3],1)); alpha=2.87e-7
    def kl(x):
        return x*math.log(x/p)+(1-x)*math.log((1-x)/(1-p)) if x<1 else -math.log(p)
    return dict(two_qutrit_B1=p,one_sided_alpha=alpha,
        examples=[dict(observed_joint_pass_rate=x,bernoulli_KL=kl(x),minimum_trials=math.ceil(math.log(1/alpha)/kl(x))) for x in (.4,.5,.7,.9,1.)],
        min_state_dependent_multiarms_at_F_0p9=.9-p,min_independent_multiarms_at_F_0p9=(.9-p)/(1-p))
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out');args=parser.parse_args()
    rows=[exact_census(x) for x in [(2,2),(3,3),(3,3,3),(3,3,3,3),(2,3,4,2),(3,3,3,3,3,3)]]
    loss=[loss_test([3,3],[F(4,5),F(3,4)],77),loss_test([2,3,4,2],[F(1,2),F(4,5),F(9,10),F(1)],78)]
    rng=np.random.default_rng(771)
    histogram=[coupling(dims,list(map(int,rng.integers(0,31,size=len(dims)+1)))) for dims in ([3,3],[3,3,3],[2,3,4,2],[3]*6) for _ in range(8)]
    out=dict(teleportation=[teleport(d) for d in range(2,7)],census=rows,loss=loss,histogram=histogram,
        memory_robust_thresholds=memory_test(),entangled_reservoir_random=[random_reservoir(n,d,32,887+n+d) for n,d in [(2,2),(2,3),(3,2)]],
        scope="Sharp number-dephased occupied-arm witness with arbitrary initial entanglement independent of inputs, no other input-dependent communication. Loss independent of input unless histogram coupling modeled.")
    text=json.dumps(out,indent=2)
    if args.out:
        with open(args.out,'w')as f:f.write(text+'\n')
    print(text)
if __name__=='__main__':main()

