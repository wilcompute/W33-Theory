"""Fixed tree-collision attenuation challenge to Pass13176 E6 twisting.
Replay: python flavor.py (writes flavor.json adjacent). NumPy only.
"""
import numpy as np, json, pathlib
MEAS=dict(ut=7e-6,ct=.0036,db=9.5e-4,sb=.019,bt=.013,etau=2.8e-4,mutau=.0588,taub=1.6,us=.225,cb=.041,ub=.0037,t12=.307/.693,t23=.561/.439,s13=.022,gap=.0296)
KEY=list(MEAS); Y=np.log(list(MEAS.values()))
def cloud(n,q,s,T,seed,shared=False,mode="complex",twist=True):
    # Reproduces Pass13176_depth2 cloud for all default settings.
    r=np.random.default_rng(seed)
    def g(*dims):
        a=r.normal(size=(T,)+dims); b=r.normal(size=(T,)+dims)
        if mode=='real':return a
        z=(a+1j*b)/np.sqrt(2)
        if mode=='conjugate':return z.conj()
        return z
    D=q**np.add.outer(n,np.array(n,float))
    sym=lambda a:(a+a.transpose(0,2,1))/np.sqrt(2)
    up=sym(g(3,3))*D
    def light():
        R=q**np.array(n,float)[:,None]
        h=np.concatenate([g(3,3)*D/R,g(3,3)*D/R*q**s],2)
        if not twist:
            e=np.zeros((T,6,3));e[:,[0,1,2],[0,1,2]]=1;return e
        return np.linalg.qr(h.conj().transpose(0,2,1),"complete")[0][:,:,3:]
    six=lambda:np.concatenate([g(3,3)*D,g(3,3)*D],2)/np.sqrt(2)
    dtable=six(); L=light(); down=dtable@L
    N=light()
    if shared:N=L # same light subspace, independent Yukawa coefficients
    lep=(six()@N).transpose(0,2,1);di=(six()@N).transpose(0,2,1);M=sym(g(3,3))*D
    # Work directly on the mass matrix, rather than its squared Gram,
    # to avoid catastrophic cancellation in highly localized light masses.
    def w(m):
        U,s,_=np.linalg.svd(m,full_matrices=False)
        return s[:,::-1]**2,U[:,:,::-1]
    eu,Uu=w(up);ed,Ud=w(down);el,Ul=w(lep)
    eu,ed,el=(np.sqrt(np.maximum(e,1e-60)) for e in (eu,ed,el))
    V=Uu.conj().transpose(0,2,1)@Ud
    J=np.imag(V[:,0,0]*V[:,1,1]*V[:,0,1].conj()*V[:,1,0].conj())
    V=np.abs(V)
    en,Un=w(di@np.linalg.solve(M,di.transpose(0,2,1)))
    P=np.abs(Ul.conj().transpose(0,2,1)@Un)**2
    X=[eu[:,0]/eu[:,2],eu[:,1]/eu[:,2],ed[:,0]/ed[:,2],ed[:,1]/ed[:,2],ed[:,2]/eu[:,2],el[:,0]/el[:,2],el[:,1]/el[:,2],el[:,2]/ed[:,2],V[:,0,1],V[:,1,2],V[:,0,2],P[:,0,1]/P[:,0,0],P[:,1,2]/P[:,2,2],P[:,0,2],(en[:,1]-en[:,0])/(en[:,2]-en[:,0])]
    return np.log(np.array(X).T+1e-300),J
def stats(X,J):
    m=np.median(X,0);S=np.cov(X.T);d=Y-m
    per=np.exp(np.percentile(X,[5,50,95],axis=0)).T
    inside=(per[:,0]<=np.exp(Y))&(np.exp(Y)<=per[:,2])
    return dict(chi2=float(d@np.linalg.solve(S,d)),inside=int(inside.sum()),outside=[k for k,i in zip(KEY,inside) if not i],table=dict(zip(KEY,per.tolist())),
    median_abs_J=float(np.median(abs(J))),J90=np.percentile(abs(J),[5,95]).tolist(),mean_J=float(np.mean(J)),positive_J=float(np.mean(J>0)),CP_measured_in_90=bool(np.percentile(abs(J),5)<=3e-5<=np.percentile(abs(J),95)))
def time_orientation():
    from itertools import combinations
    vertices=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
    D=np.array([vertices[i]-vertices[j] for i,j in combinations(range(4),2)]).T
    U=np.linalg.qr(D.T)[0]
    # Quench edge 0 by a fixed factor two. Still local real edge Hamiltonian.
    B=D*np.sqrt([2,1,1,1,1,1]);h=-B.T@B
    e,V=np.linalg.eigh(h)
    W=V.T@U
    S=list(combinations(range(6),3)); probs=np.array([np.linalg.det(W[list(i)])**2 for i in S])
    E=np.array([sum(e[list(i)]) for i in S]); assert abs(probs.sum()-1)<1e-14
    mu=probs@E;k3=probs@((E-mu)**3)
    def A(t):
        return np.linalg.det(W.T@(np.exp(-1j*e*t)[:,None]*W))
    rows=[]
    for t in np.geomspace(.001,.2,14):
        phase=A(t)**2*A(-2*t);rev=A(-t)**2*A(2*t)
        assert abs(phase-rev.conj())<1e-13
        # determinant-compressed return equals many-body spectral return
        assert abs(A(t)-np.sum(probs*np.exp(-1j*E*t)))<1e-13
        rows.append([float(t),float(np.angle(phase)),float(np.angle(phase)/t**3)])
    assert abs(k3)>1e-4 and abs(rows[0][2]+k3)<.01*abs(k3)
    return dict(skew_energy=float(k3),cubic_coefficient=float(-k3),rows=rows,nonzero_probabilities=int(np.sum(probs>1e-10)))
def main():
    # All hypotheses fixed before evaluation; no selection of best or refit.
    cases=[]
    for n,q,s,shared,mode,twist in [
       ((2,1,0),1/16,s,False,"complex",True) for s in [0,.5,.75,1,2,4]
    ]+[
       ((2,1,0),q,0,False,"complex",True) for q in [1/3,1/9,1/27]
    ]+[
       (n,1/16,0,False,"complex",True) for n in [(1,0,0),(1,1,0),(3,1,0),(3,2,0),(0,0,0)]
    ]+[
        ((2,1,0),1/16,s,True,"complex",True) for s in [0,.75,1,4]
    ]+[
      ((2,1,0),1/16,0,False,"complex",False),
      ((2,1,0),1/16,.75,False,"real",True),
      ((2,1,0),.061,.75,False,"complex",True)
    ]:
        X,J=cloud(n,q,s,30000,9,shared,mode,twist)
        row=dict(n=n,q=q,s=s,ratio=q**s,shared=shared,mode=mode,twist=twist,**stats(X,J))
        cases.append(row);print({k:v for k,v in row.items() if k!='table'},flush=True)
    X,J=cloud((2,1,0),1/16,.75,4096,77)
    XC,JC=cloud((2,1,0),1/16,.75,4096,77,mode='conjugate')
    assert np.max(abs(X-XC))<1e-10
    assert np.max(abs(J+JC))<1e-12
    XR,JR=cloud((2,1,0),1/16,.75,4096,77,mode='real')
    assert np.max(abs(JR))==0
    # Real diagonal equality projectors cannot break conjugation.
    # Two-copy comparison: 16 labels, uniform amplitude, diagonal equality.
    # Simultaneous cyclic relabeling and arbitrary paired diagonal phases survive.
    p=np.ones(16)/16
    eq=np.eye(16,dtype=bool)
    C=np.sum((p[:,None]*p[None,:])[eq])
    assert C==1/16 and C*C==1/256
    # Oriented phases are invisible in collision; even phase-twisted copies
    # give same probabilities. Conjugate projected state is a partner.
    rng=np.random.default_rng(41)
    phases=rng.normal(size=(100,16)); a=np.exp(1j*phases)/4
    B=a[:,:,None]*a[:,None,:]; proj=B*eq
    norm=np.sum(abs(proj)**2,axis=(1,2))
    assert np.max(abs(norm-C))<1e-15
    out=dict(temporal_bargmann=time_orientation(),cases=cases,CP_pair_checks=4096,max_log_conjugation=float(np.max(abs(X-XC))),max_J_conjugation=float(np.max(abs(J+JC))),real_max_J=float(np.max(abs(JR))),collision=C,collision_phase_checks=100,max_collision_phase_residual=float(np.max(abs(norm-C))))
    pathlib.Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
