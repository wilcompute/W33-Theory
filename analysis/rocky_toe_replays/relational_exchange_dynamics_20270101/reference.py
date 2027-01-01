"""Dynamical gauge references, exact binary flux census and rotor photon obstruction."""
import itertools as it,json
import numpy as np
from pathlib import Path
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh
E=list(it.combinations(range(5),2));D=np.zeros((10,5),int)
for k,(i,j) in enumerate(E):D[k,i]=1;D[k,j]=-1
tri=list(it.combinations(range(5),3));C=np.zeros((10,10),int)
for k,(i,j,l) in enumerate(tri):
    for a,b,s in [(i,j,1),(j,l,1),(i,l,-1)]:C[k,E.index((a,b))]=s
assert np.all(C@D==0)
def conn(s):
    p=list(range(5))
    def r(i):
        while p[i]!=i:i=p[i]
        return i
    for e in s:
        i,j=E[e];a,b=r(i),r(j)
        if a==b:return False
        p[a]=b
    return True
trees=np.array([s for s in it.combinations(range(10),4) if conn(s)])
M=np.zeros((125,10),int);M[np.arange(125)[:,None],trees]=1
ind=np.arange(1024);bits=(ind[:,None]>>np.arange(10))&1
star=(abs(D).T@2**np.arange(10)).astype(int)
T=(1-2*((bits@M.T)%2)).sum(axis=1)
FL=(bits@C.T)%2;Nf=FL.sum(1)
lor=T==-27;flat=Nf==0;good=lor&flat
assert sum(lor)==50 and sum(flat)==16 and sum(good)==5
assert np.array_equal(np.sort(T[flat]),np.array([-27]*5+[1]*10+[125]))
for m in star:assert np.array_equal(FL,FL[ind^m])
# phases around real relative links: Hessian of signed tree + pair lock + magnetic energy
def hess(w,K,beta):
    sg=1-2*((bits[w]@M.T)%2);sflux=1-2*FL[w]
    return 2*K*np.eye(10)-M.T@np.diag(sg)@M/125+beta*C.T@np.diag(sflux)@C
def test():
    # magnetic energy penalty makes five minima genuinely flux-free
    census={str(int(n)):int(sum(lor&(Nf==n))) for n in sorted(set(Nf[lor]))}
    ds=[]
    for beta in [.001,.01,.1,1.,10.]:
        V=T/125+beta*Nf
        opt=np.flatnonzero(abs(V-V.min())<1e-10)
        assert np.array_equal(opt,np.flatnonzero(good))
        ds.append(dict(beta=beta,gap=float(np.min(V[~good])-V.min())))
    # exact physical binary reference star kinetics; reference shifts preserve flux, link shifts don't.
    r=np.tile(ind,15);q=np.concatenate([ind^(1<<a) for a in range(10)]+[ind^m for m in star])
    coeff=np.repeat(np.r_[np.ones(10)*-1,np.zeros(5)],1024)
    A=coo_matrix((coeff,(r,q)),shape=(1024,1024)).tocsr()
    S=coo_matrix((np.repeat(np.r_[np.zeros(10),np.ones(5)*-1],1024),(r,q)),shape=(1024,1024)).tocsr()
    dyn=[]
    for beta,je,jv in it.product([.1,1.],[0,.01,.1],[.01,.1,.5]):
        # link=0 has superselection flux blocks; compute full minimum by direct sparse anyway
        H=diags(T/125+beta*Nf)+je*A+jv*S
        ev,vec=eigsh(H,k=1,which='SA',v0=np.ones(1024)/32,tol=1e-10)
        p=abs(vec[:,0])**2
        dyn.append(dict(beta=beta,je=je,jv=jv,ground_score=float(ev[0]),lorentz_weight=float(p[lor].sum()),flat_weight=float(p[flat].sum()),joint_weight=float(p[good].sum())))
    # isolated flux-zero sector: exact second-order five-fold time-label mixing, common denominator
    v=T[flat]/125;ix=ind[flat];lm=v==v.min();P=np.flatnonzero(lm);Q=np.flatnonzero(~lm)
    S0=S[np.ix_(ix,ix)].toarray()
    assert np.max(abs(S0[np.ix_(P,P)]))==0
    H2=-(S0[np.ix_(P,Q)]/(v[Q]-v.min()))@S0[np.ix_(Q,P)]
    t=1/(152/125)+1/(28/125)
    assert np.max(abs((H2+t*np.ones((5,5))-np.diag(np.diag(H2+t*np.ones((5,5)))))))<1e-12
    scale=[]
    for jv in [.0001,.001,.003,.01,.03,.1]:
        ev,vec=np.linalg.eigh(np.diag(v)+jv*S0)
        ratio=(ev[1]-ev[0])/jv**2
        scale.append(dict(jv=jv,gap=float(ev[1]-ev[0]),scaled_gap=ratio,relative_error=float(abs(ratio-5*t)/(5*t))))
    # finite 4-angle strong lock microscopic reference kinetic expansion: each star shift changes four even angles
    # virtual two paths through +/-pi/2, offdiag -xi²/(8K), edges -eta²/(2K).
    med=[]
    # exact 4-angle active star: collective coordinate q, barrier 4K; no tree bias in this isolated diagnostic.
    for n in [1,4]:
        for K in [1.,10.,100.]:
            for x in [.02,.1,.5]:
                H=np.diag([0.,n*K,0.,n*K])
                for k in range(4):H[k,(k+1)%4]-=x/2;H[(k+1)%4,k]-=x/2
                ev=np.linalg.eigvalsh(H)
                gap=ev[1]-ev[0]; pred=x*x/(n*K) # two paths lead offdiag -x²/(2nK), splitting x²/(nK)
                med.append(dict(shift_weight=n,K=K,x=x,gap=gap,relative_error=abs(gap-pred)/pred))
    # Uniform Hessian lower bound ||M^T diag(s) M/125||<=8/5: each row weight 4, each column support 50.
    assert np.max((M.T@M).sum(1))==200
    hs=[]
    for K in [.81,1.61,3.]:
        for beta in [0,.1,1.]:
            for w in ind[good]:
                A0=hess(w,K,beta)
                lam=np.linalg.eigvalsh(A0)
                assert lam[0]>=2*K-1.6-1e-11
                # dynamical theta electric kinetic A_e I + A_v DD^T is positive and acts on all 10 relative phases
                for ae,av in [(.1,.0),(.1,.5),(1,1)]:
                    evec,ev=np.linalg.eigh(ae*np.eye(10)+av*D@D.T)
                    R=(ev*np.sqrt(evec))@ev.T
                    freq=np.sqrt(np.maximum(0,np.linalg.eigvalsh(R@A0@R)))
                    assert freq.min()**2>=ae*(2*K-1.6)-1e-10
                    hs.append(float(freq.min()))
    # Separate lattice harmonic check with transverse gauge field and lock curvature m²:
    # omega_T² = U(2K + beta lambda), lambda = 4 sum sin²(k_i/2) independent ref kinetic.
    # zero-momentum mass remains; rolling L -> infinity cannot close.
    ref=[]
    for L in [8,16,32,64,128]:
        lam=4*np.sin(np.pi/L)**2
        for K in [0,1.61]:
            ref.append(dict(L=L,K=K,omega=float(np.sqrt(.1*(2*K+lam)))))
    return dict(lorentz_flux_census=census,flat_ground_count=int(sum(good)),magnetic_contrasts=ds,dynamic_ground=dyn,
                time_label_gap_coefficient=5*t,time_label_replay=scale,virtual_reference_shift=med,
                harmonic_checks=len(hs),harmonic_min_omega=min(hs),photon_refinement=ref)
if __name__=='__main__':
    out=test();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
