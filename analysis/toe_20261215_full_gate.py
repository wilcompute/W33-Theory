"""Independent 80-mode evolution of the stored 480-angle target.
Each segment is constant. No truncation, adiabatic approximation or reset
is used during propagation. The design uses a rank-two resolvent inverse.
"""
from pathlib import Path
import json
import numpy as np
from toe_20261215_compile_roots import model,replay,graph_model,read
P=Path(__file__).parent

def amplitudes(mode,theta,g,T,steps,L,s,R,a,b):
    w=1-np.cos(2*np.pi*(np.arange(steps)+.5)/steps)
    if mode=='quartic':w=w*w
    z=w*(theta*steps/(T*np.sum(w)))
    assert max(abs(z))<s[27]
    c=L[a,:28]*R[b,:28]
    if mode=='schur':
        return z/(g-z*(c@(1/s[:28])))
    # det(I-h V^T(zI-H0)^(-1)V X)=0 with X the 2x2 swap.
    # Multiplying each diagonal resolvent by z removes its pole at 0.
    diff=z[:,None]**2-s[:28]**2
    C=(1/diff)@(c*s[:28])
    def diag(x):
        return x[28:]@x[28:]+z*z*((1/diff)@(x[:28]**2))
    a0=diag(L[a]);b0=diag(R[b])
    assert min(a0)>0 and min(b0)>0
    den=z*C+np.sqrt(a0*b0)
    assert min(den)>0
    return z/den

def pulse(H,a,b,amps,T,check=False):
    # Propagate the first half, then reverse with chiral conjugation.
    J=np.ones(80);J[40:]=-1
    V=np.eye(80);n=len(amps)//2;dt=T/len(amps)
    assert len(amps)==2*n and max(abs(amps-amps[::-1]))<1e-12
    for h in amps[:n]:
        D=H.copy();D[a,b]+=h
        u,z,vh=np.linalg.svd(D)
        c=np.cos(z*dt)[:,None];d=np.sin(z*dt)[:,None]
        L=u.T@V[:40];R=vh@V[40:]
        V[:40]=u@(c*L+d*R)
        V[40:]=vh.T@(-d*L+c*R)
    V=((J[:,None]*V.T)*J[None,:])@V
    if check:
        from scipy.linalg import expm
        U=np.eye(80)
        for h in amps:
            D=H.copy();D[a,b]+=h
            Z=np.zeros_like(D)
            U=expm(dt*np.block([[Z,D],[-D.T,Z]]))@U
        assert np.linalg.norm(U-V,2)<1e-10
    return V

def simulate(schedule,settings,model_data):
    W,target,l,r,g,ids,comp=model_data
    E,A,_,_=graph_model()
    H=A[:40,40:].astype(float)
    L,s,Rt=np.linalg.svd(H)
    assert s[27]>.32 and s[28]<1e-12
    order=[ids.index(i) for i in schedule['edge_ids']]
    angles=schedule['angles']
    assert len(order)==len(angles)==480
    assert np.linalg.norm(replay(order,angles,l,r)-target,2)<1e-8
    rows=[]
    for T,steps,mode in settings:
        Y=W.copy()
        peak=max_orth=split_error=worst_boundary=0.
        for j,(i,theta) in enumerate(zip(order,angles)):
            a,b=E[ids[i]];b-=40
            amps=amplitudes(mode,theta,g[i],T,steps,L,s,Rt.T,a,b)
            peak=max(peak,max(abs(amps)))
            if mode!='schur':
                D=H.copy();D[a,b]+=amps[steps//2]
                w=1-np.cos(2*np.pi*(np.arange(steps)+.5)/steps)
                if mode=='quartic':w=w*w
                freq=abs(theta)*w.max()/w.mean()/T
                split_error=max(split_error,abs(np.linalg.svd(D,compute_uv=False)[28]-freq))
            V=pulse(H,a,b,amps,T,check=(j==0))
            max_orth=max(max_orth,np.linalg.norm(V.T@V-np.eye(80),2))
            Y=V@Y
            worst_boundary=max(worst_boundary,np.linalg.norm(Y-W@(W.T@Y),2)**2)
        M=W.T@Y
        err=float(np.linalg.norm(Y-W@target,2))
        leak=float(np.linalg.norm(Y-W@M,2)**2)
        defect=float(np.linalg.norm(Y.T@Y-np.eye(24),2))
        assert max(max_orth,defect,split_error)<1e-8
        row=dict(mode=mode,duration_per_pulse=T,segments=steps,total_duration=T*len(order),
                 peak_abs_increment=float(peak),max_orthogonality_defect_one_pulse=float(max_orth),
                 max_peak_splitting_error=float(split_error) if mode!='schur' else None,
                 final_orthogonality_defect=defect,worst_final_leakage_probability=leak,
                 worst_pulse_boundary_leakage_probability=float(worst_boundary),
                 projected_operator_error=float(np.linalg.norm(M-target,2)),full_state_error=err)
        print(T,steps,mode,'err',err,'leak',leak,'peak',peak,flush=True)
        rows.append(row)
    return rows

if __name__=='__main__':
    settings=[(128,128,'schur'),(128,128,'resolvent'),(128,128,'quartic'),
              (256,256,'quartic'),(256,512,'quartic'),(512,512,'quartic')]
    result=dict(pulses=480,results=simulate(read('compile_roots'),settings,model()),
                assumptions='Coherent 80-mode drift, no reset or projection between pulses. Signed increments in units of base hopping. Norms maximize over the whole 24-dimensional initial zero band. Leakage at intermediate times within pulses is not bounded by the boundary statistic.')
    (P/'toe_20261215_full_gate_results.json').write_text(json.dumps(result,indent=2)+'\n')
