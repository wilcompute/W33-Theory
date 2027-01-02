"""Test Pass 13205's physical hierarchy along its q path with full joint ruler.
We use the upstream generator M unchanged; no down-sector or field health
conclusions inferred from this limited degree-two test.
"""
from full_balance import *
import upstream_size as Z
FIX=[(0,1,0,3,0),(0,2,0,0,2),(1,0,1,0,2),(0,0,0,0,4),(0,0,0,3,1),(0,0,1,1,2),(0,1,0,0,3)]
def member(seed,p,q):
    r=np.random.default_rng(seed);w=np.array([1,1/p,q,1,1,q,1]);F=dict(zip(FIX,w*r.normal(size=7)))
    s=Z.M(F,r)
    R={}
    for c in (1,2):
        G=[("c",2,s.ga)];ix=s.sp(G,c)
        R[str(c)]=dict(mons=[m for _,m in ix],R=s.rel(G,c,ix,[(j,s.db[j],s.sb[j])for j in range(7)],{j:[("c",s.f[j])]for j in range(7)}))
    return s,dict(A=R)
def main():
    rows=[]
    for seed in (300,301,302):
      for p in (1,30):
        for q in (1,10,100,10000,1000000):
            model,s=member(seed,p,q)
            t=model.F;Q=sympoly(t,4,True);C=np.array([sympoly(P,3,False)for P in model.p])
            Q/=np.linalg.norm(Q)
            g,res,hess,decr,it=opt(Q,C);K=g.conj().T@g
            old=up(s,t,np.eye(6));new=up(s,t,g)
            # A rank-two quotient and a controlled upper/lower metric spectrum.
            assert new[2]<1e-9
            r=dict(seed=seed,p=p,q=q,charm_flat=float(old[1]),charm_full=float(new[1]),up_full=float(new[2]),q_times_charm_full=float(q*new[1]),minimum_full_Hessian=hess,metric_condition=float(np.linalg.cond(K)),gradient_norm=res)
            rows.append(r)
        # Test if the projective limit F/q, using the large-q cubic plane,
        # retains a finite strictly convex joint norm (not exact flat family).
        model,s=member(seed,p,1e6);T={m:v/(1e6)for m,v in model.F.items()if m[3]>0};Q=sympoly(T,4,True);C=np.array([sympoly(P,3,False)for P in model.p])
        g0,res,hess,decr,it=opt(*move(Q,C,g));g=g0@g
        rows[-1]['dominant_tensor_control']=dict(minimum_full_Hessian=hess,metric_condition=float(np.linalg.cond(g.conj().T@g)),gradient_norm=res)
    print(json.dumps(dict(rows=rows,scope='Actual upstream 13205 q path; full joint normalization of apolar form and cubic plane only; not CY/HYM or colored partner proof.'),indent=2))
if __name__=='__main__':main()
