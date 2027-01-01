"""Autonomous history parent, local singlet transfer, reciprocal matter-clock response."""
import json, math
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
I=np.eye(2,dtype=complex); X=np.array([[0,1],[1,0]],complex)
SIG=np.array([X,[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
D=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
sing=np.array([0,1,-1,0])/np.sqrt(2)
qs=np.outer(sing,sing)
def spinor(n):
    a=eigh((I+np.einsum('i,ijk->jk',n,SIG))/2)[1][:,-1]
    j=np.argmax(abs(a)); a*=np.conjugate(a[j])/abs(a[j])
    return np.column_stack([a,[-a[1].conjugate(),a[0].conjugate()]])
def pure_history(d):
    T=len(d); U=[spinor(n) for n in d]
    K=np.zeros((2*T,2*T),complex)
    for i in range(T-1):
        a=slice(2*i,2*i+2); b=slice(2*i+2,2*i+4)
        V=U[i+1]@U[i].conj().T
        K[a,a]+=I; K[b,b]+=I; K[b,a]-=V; K[a,b]-=V.conj().T
    for i in range(T):
        a=slice(2*i,2*i+2); K[a,a]+=np.outer(U[i][:,1],U[i][:,1].conj())
    v=np.concatenate([u[:,0] for u in U])/np.sqrt(T)
    e=eigh(K,eigvals_only=True)
    gap=min(1.,2-2*np.cos(np.pi/T)) if T>1 else 1.
    assert np.linalg.norm(K@v)<1e-12 and abs(e[1]-gap)<1e-11
    L=np.diag([1]+[2]*(T-2)+[1]) if T>1 else np.zeros((1,1))
    for i in range(T-1): L[i,i+1]=L[i+1,i]=-1
    target=np.kron(L,I)+np.kron(np.eye(T),np.diag([0.,1.]))
    W=np.zeros_like(K)
    for i,u in enumerate(U): W[2*i:2*i+2,2*i:2*i+2]=u
    assert np.max(abs(W.conj().T@K@W-target))<1e-12
    return K,v,gap
def model(d):
    T=len(d); K,v,gap=pure_history(d); n=len(v)
    K2=np.kron(K,np.eye(n))+np.kron(np.eye(n),K)
    psi=np.kron(v,v)
    inds=np.arange(n*n).reshape(T,2,T,2).transpose(0,2,1,3).ravel()
    Q=np.zeros_like(K2);Q[np.ix_(inds,inds)]=np.kron(np.eye(T*T),qs)
    p=float(np.vdot(psi,Q@psi).real); assert -1e-14<=p<=.25+1e-14; p=max(0.,min(.25,p))
    tau2=T*T-np.sum(np.sum(d,axis=0)**2)
    assert abs(4*T*T*p-tau2)<1e-11
    n2=len(psi); z=np.zeros_like(K2)
    H0=np.block([[K2,z],[z,np.eye(n2)-Q]])
    V=np.block([[z,Q],[Q,z]])
    a=np.r_[psi,np.zeros(n2)]
    b=np.r_[np.zeros(n2),(Q@psi)/np.sqrt(p)] if p>1e-15 else None
    if b is not None:
        k,U=eigh(K2); nz=k>1e-9; q=Q@psi/np.sqrt(p)
        second=-float(np.sum(abs(U[:,nz].conj().T@q)**2/k[nz]))/2
    else: second=0.
    return dict(H0=H0,V=V,a=a,b=b,p=p,gap=gap,Q=Q,second=second,T=T,tau2=tau2)
def bright(B,c,delta=1):
    H=delta*B['H0']+c*B['V']; e,U=eigh(H)
    gap=delta*B['gap']; p=B['p']; k=1+B['T']**2
    assert c*2<gap
    target=np.zeros(k); target[0]=-c*np.sqrt(p);target[-1]=-target[0]
    bound=c*c/(gap-2*c)
    assert np.max(e[:k]-target)<2e-12 and np.min(e[:k]-target)>-bound-2e-12
    minus,plus=e[0],e[k-1]; spl=plus-minus
    l1=1-abs(np.vdot((B['a']-B['b'])/np.sqrt(2),U[:,0]))**2 if B['b'] is not None else 0
    l2=1-abs(np.vdot((B['a']+B['b'])/np.sqrt(2),U[:,k-1]))**2 if B['b'] is not None else 0
    return dict(c=c,delta=delta,minus=float(minus),plus=float(plus),gap_measured=float(spl),gap_target=float(2*c*np.sqrt(p)),
                bound=float(bound),relative_error=float(abs(spl-2*c*np.sqrt(p))/(2*c*np.sqrt(p))) if p>1e-14 else None,branch_infidelity=float(max(l1,l2)),
                common_shift=float((plus+minus)/2),common_shift_second=float(c*c*B['second']/delta))
def evolution(B,c,t):
    e,U=eigh(B['H0']+c*B['V']); a=B['a'];u=U@(np.exp(-1j*t*e)*(U.conj().T@a))
    pb=float(np.sum(abs(u[len(u)//2:])**2));ideal=np.sin(c*np.sqrt(B['p'])*t)**2
    overlap=np.vdot(a,u)
    return pb, float(ideal), float(abs(overlap))
def main():
    # First reflected frame: (new ray) = sum of other 3 rays minus old ray,
    # global count 2 along that direction. All other rays retain count 1.
    reflected=(D[1]+D[2]+D[3]-D[0])/2
    assert abs(np.linalg.norm(reflected)-1)<1e-12
    histories=[D, D[[0,0,1,1]],D[[0,0,0,1]],D[[0,1]],D[[0,0,0,0]],np.vstack([reflected,reflected,D[1:]])]
    rows=[]
    for d in histories:
        B=model(d); out=[]
        for f in [0.005,0.01,0.02,0.04]:
            c=f*B['gap'];r=bright(B,c)
            if B['p']>1e-14:
                assert r['relative_error']<0.008
                r['shift_ratio']=r['common_shift']/r['common_shift_second']
            if B['p']<1e-14:
                r['null_prepared_state_residual']=float(np.linalg.norm((B['H0']+c*B['V'])@B['a']))
                assert r['null_prepared_state_residual']<1e-12
            out.append(r)
        rows.append(dict(T=B['T'],p=B['p'],tau2=float(B['tau2']),bare_gap=B['gap'],second=B['second'],sample=out))
    # Positive local matter-dimer exchange term J(I-X_m)⊗(I+g V) simultaneously
    # creates the bare matter energy and its autonomous singlet transfer.
    B=model(D);g=.01; J=.85; Hm=J*(I-X)
    H=np.kron(np.eye(2),B['H0'])+np.kron(Hm,np.eye(len(B['a']))+g*B['V'])
    eh=eigh(H,eigvals_only=True)
    assert eh[0]>-1e-10
    c=2*J*g; R=bright(B,c)
    exact_blocks=np.sort(np.r_[eigh(B['H0'],eigvals_only=True),eigh(B['H0']+c*B['V'],eigvals_only=True)+2*J])
    assert np.max(abs(eh-exact_blocks))<1e-10
    times=[0.,np.pi/(4*c*np.sqrt(B['p'])),np.pi/(2*c*np.sqrt(B['p']))]
    rr=[]
    for t in times:
        pb,ideal,coh=evolution(B,c,t)
        assert abs(pb-ideal)<.01
        rr.append(dict(t=float(t),clock_branch_B=pb,ideal=ideal,matter_coherence_magnitude_from_clock_overlap=coh))
    # Genuine geometry register, with its own coherent hopping. Ground branch
    # preference induced by the SAME positive matter exchange term.
    A=model(D); B=model(D[[0,0,1,1]])
    z=np.zeros_like(A['H0']);f=np.eye(len(A['a']))
    Vtot=np.block([[A['V'],z],[z,B['V']]])
    Hbase=np.block([[A['H0'],z],[z,B['H0']]])
    gt=0.0003; geo=np.block([[f,-f],[-f,f]])*gt
    georows=[]
    for E in [0.,.25,.5,1.,2.]:
        Hr=Hbase+geo+E*(np.eye(len(Hbase))+g*Vtot)
        e,U=eigh(Hr); unit=U[:,0];w=float(np.sum(abs(unit[:len(unit)//2])**2))
        if E==0:
            # no unique ground required; compare lowest energy of two geometry sectors separately
            pass
        else: assert w>0.5
        b0=bright(A,E*g) if E>0 else None
        b1=bright(B,E*g) if E>0 else None
        georows.append(dict(E=E,gap=float(e[1]-e[0]),geom_balanced_weight=w if E>0 else None,energy=float(e[0]),bare_detuning=(b1['minus']-b0['minus']) if E>0 else 0.))
    # Smooth change of a single direction, actual energy derivative and leading HF force
    theta=.9
    def geo_model(th):
        v=np.array([np.sin(th),0,np.cos(th)])
        return model(np.array([[0,0,1.],v]))
    force=[]
    for c in [.005,.01,.02]:
        eps=1e-4
        dE=(bright(geo_model(theta+eps),c)['minus']-bright(geo_model(theta-eps),c)['minus'])/(2*eps)
        theory=-c*np.cos(theta/2)/4
        assert abs(dE/theory-1)<.05
        force.append(dict(c=c,derivative=dE,leading_prediction=float(theory)))
    # Same count multiset and endpoint but inequivalent local chronological parent.
    ordering=[]
    for seq in [(0,0,1,1),(0,1,0,1),(0,1,1,0),(0,0,1,2),(0,1,0,2),(0,1,2,0)]:
        B=model(D[list(seq)]); r=bright(B,.02)
        ordering.append(dict(sequence=seq,p=B['p'],second=B['second'],gap=r['gap_measured']))
    assert abs(ordering[0]['p']-ordering[1]['p'])<1e-12 and abs(ordering[0]['second']-ordering[1]['second'])>.1
    gaprows=[]
    for T in [2,4,8,16,32,64,128]:
        gap=min(1.,2-2*np.cos(np.pi/T))
        # sufficient interaction from generic norm bound with tau=1
        # relative target error ≤ .01: c <= .01*gap*2 sqrt(p)/(1+.04 sqrt(p))
        sp=1/(2*T); c=.02*sp*gap/(1+.04*sp)
        gaprows.append(dict(T=T,history_gap=gap,sufficient_c=float(c),exposure=float(1/(2*c*sp))))
    return dict(histories=rows,positive_matter_dimer=dict(J=J,g=g,exact_block_residual=float(np.max(abs(eh-exact_blocks))),split=R,ramsey=rr),geometry_tunneling=georows,force=force,chronology=ordering,history_cost=gaprows)
if __name__=='__main__':print(json.dumps(main(),indent=2))
