"""Exact sparse incidence Rabi control and constructive transvection lower bound."""
import numpy as np
from scipy.linalg import expm
from itertools import product
from pathlib import Path
import json, math
HERE=Path(__file__).parent
def rabi():
    g=json.loads((HERE/'toe_20261214_schlafli_independent_results.json').read_text())['geometry']
    N=np.array([[int(i in s) for i in range(27)] for s in g['incidence_lines']],float)
    P=np.ones((45,45))/45;C=(N@N.T-15*P)/6;W=np.eye(45)-P-C
    u=np.ones(45)/np.sqrt(45);v=np.ones(27)/np.sqrt(27)
    J=np.column_stack([np.r_[u,np.zeros(27)],np.r_[np.zeros(45),v]])
    assert np.allclose(N@v,np.sqrt(15)*u) and np.allclose(N.T@u,np.sqrt(15)*v)
    rows=[]
    for theta in [.1,.7,np.arccos(-.25),np.pi,4.5,6.1]:
        q=theta/np.pi-1;D=np.sqrt(6)*q/np.sqrt(1-q*q);T=np.pi/np.sqrt(6+D*D)
        H=np.block([[D*np.eye(45),N],[N.T,-D*np.eye(27)]])
        U=expm(-1j*T*H)
        H0=np.array([[D,np.sqrt(15)],[np.sqrt(15),-D]])
        # Reverse uniform two-mode evolution only, then set carrier uniform phase to e^-iDT.
        R=np.diag([np.exp(-1j*D*T),1])@expm(1j*T*H0)
        V=(np.eye(72)+J@(R-np.eye(2))@J.T)@U
        target=np.exp(-1j*D*T)*(np.eye(45)+(np.exp(1j*theta)-1)*C)
        err=np.max(abs(V[:45,:45]-target));leak=np.linalg.norm(V[45:,:45],2)
        assert err<1e-11 and leak<1e-11
        rows.append(dict(theta=float(theta),detuning=float(D),duration=float(T),max_error=float(err),leakage=float(leak)))
    # Component-level loss on two-port uniform-mode preparation/unpreparation.
    theta=np.arccos(-.25);q=theta/np.pi-1;D=np.sqrt(6)*q/np.sqrt(1-q*q);T=np.pi/np.sqrt(6+D*D)
    H=np.block([[D*np.eye(45),N],[N.T,-D*np.eye(27)]])
    H0=np.array([[D,np.sqrt(15)],[np.sqrt(15),-D]])
    R=np.diag([np.exp(-1j*D*T),1])@expm(1j*T*H0)
    target=np.exp(-1j*D*T)*(np.eye(45)+(np.exp(1j*theta)-1)*C)
    gates=[]
    for offset,n in [(0,45),(45,27)]:
        x=np.ones(n)/np.sqrt(n)
        for i in range(n-1,0,-1):
            t=np.arctan2(x[i],x[i-1]);cs,sn=np.cos(t),np.sin(t)
            x[[i-1,i]]=np.array([[cs,sn],[-sn,cs]])@x[[i-1,i]]
            gates.append((offset+i-1,offset+i,t))
        assert np.max(abs(x-np.eye(n)[0]))<1e-12
    noise=[]
    for loss,gamma in [(0,0),(.001,.002),(.005,.01),(.01,.02)]:
        V=expm(-1j*T*H-T*np.diag([gamma/2]*45+[gamma]*27))[:,:45]
        def rot(V,i,j,t):
            cs,sn=np.cos(t),np.sin(t)
            V[[i,j]]=np.sqrt(1-loss)*np.array([[cs,sn],[-sn,cs]])@V[[i,j]]
        for i,j,t in gates:rot(V,i,j,t)
        V[[0,45]]=np.sqrt(1-loss)*R@V[[0,45]]
        for i,j,t in reversed(gates):rot(V,i,j,-t)
        carrier=V[:45];G=carrier.conj().T@carrier
        surv=np.trace(G).real/45;leak=np.linalg.norm(V[45:])**2/45
        fid=abs(np.trace(target.conj().T@carrier)/45)**2/surv
        noise.append(dict(component_intensity_loss=loss,carrier_attenuation_rate=gamma,
                          mean_carrier_survival=float(surv),minimum_carrier_survival=float(np.linalg.eigvalsh(G)[0]),
                          auxiliary_leakage=float(leak),conditional_process_fidelity=float(fid)))
    assert abs(noise[0]['conditional_process_fidelity']-1)<1e-12
    return dict(modes=72,incidence_couplings=int(N.sum()),uniform_correction_givens=2*(44+26),tests=rows,component_loss=noise)
def lower():
    # All even d, at least one coordinate enabled; sweep to all nonzero then eliminate.
    def path(s):
        s=list(s);d=len(s);count=0
        def neigh(i):return ((s[i+1] if i+1<d else 0)-(s[i-1] if i else 0))%3
        def setv(i,v):
            nonlocal count
            if s[i]==v:return
            assert neigh(i)
            t=(v-s[i])*neigh(i)%3
            assert t in (1,2);s[i]=(s[i]+t*neigh(i))%3;count+=1
        j=next(i for i in range(d) if neigh(i))
        for i in range(j,0,-1):
            target=next(v for v in range(3) if v!=(s[i-2] if i>=2 else 0))
            setv(i,target);assert neigh(i-1)
        for i in range(d):
            assert neigh(i)
            target=next(v for v in [1,2] if v!=(s[i+2] if i+2<d else 0))
            setv(i,target)
        for i in range(d-1,0,-1):setv(i,0)
        assert s[0] and not any(s[1:]) and count<=3*d-2
        return count
    rows=[]
    for n in [2,3,4,5,6]:
        d=2*n
        if n<=5:
            m=max(path(v) for v in product(range(3),repeat=d) if any(v));count=3**d-1
        else:
            rng=np.random.default_rng(45);m=max(path(v) for v in rng.integers(0,3,(10000,d)) if any(v));count=10000
        full_gap=2*(3**(2*n-1)-3**(n-1))/(3**(2*n)-1)
        K=6*d-3
        rows.append(dict(n=n,checked=count,max_word=m,word_bound=3*d-2,all_direction_gap=full_gap,
                         rigorous_unnormalized_lower_bound=full_gap/K**2))
    return rows
out={'rabi':rabi(),'exchange_lower':lower()}
print(json.dumps(out),flush=True)
(HERE/'toe_20261215_incidence_rabi_lower_results.json').write_text(json.dumps(out,indent=2)+'\n')
