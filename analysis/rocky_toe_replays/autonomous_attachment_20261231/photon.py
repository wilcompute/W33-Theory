import numpy as np,itertools,json
from pathlib import Path
from scipy.linalg import eigvals,eigh

def decoder(q):
    synd=list(itertools.product(range(q),repeat=2));ix={s:i for i,s in enumerate(synd)}
    reps=[]
    for a,b in synd:
        r=min((np.array([(c)%q,(c+a)%q,(c+b)%q]) for c in range(q)),key=lambda z: (np.count_nonzero(z),sum(min(v,q-v) for v in z),tuple(z)))
        reps.append(r)
    fault=[]
    for s,r in enumerate(reps):
        for j in range(3):
            for a in (-1,1):
                t=r.copy();t[j]=(t[j]+a)%q
                ns=ix[((t[1]-t[0])%q,(t[2]-t[0])%q)]
                d=(t[0]-reps[ns][0])%q
                fault.append((s,ns,d))
    assert all(d==0 for s,ns,d in fault if s==0)
    counts=np.zeros(q)
    for s,ns,d in fault:
        if s!=0:continue
        for s2,ns2,d2 in fault:
            if s2==ns:counts[(d+d2)%q]+=.25
    return synd,fault,counts

def cycle(q,kappa,gamma,fault):
    # logical rotor number-Fourier characteristic exact under pure shift noise, no H
    A=np.zeros((q*q,q*q),complex)
    for s,ns,d in fault:
        A[ns,s]+=kappa/2*np.exp(2j*np.pi*d/q);A[s,s]-=kappa/2
    for s in range(1,q*q):A[0,s]+=gamma;A[s,s]-=gamma
    ev=eigvals(A);return ev[np.argmax(ev.real)]

def quantum(q,kappa,gamma,fault,e=1.,K=.8,N=4):
    z=(np.arange(q)+q//2)%q-q//2
    X=np.roll(np.eye(q),1,axis=0)
    H=np.diag(e*N*z*z/2)-K*(X+X.T)/2
    I=np.eye(q);D=q*q
    L=-1j*(np.kron(I,H)-np.kron(H.T,I))
    A=np.kron(np.eye(D),L)
    for s,ns,d in fault:
        U=np.linalg.matrix_power(X,d);C=np.kron(U.conj(),U)
        A[ns*D:(ns+1)*D,s*D:(s+1)*D]+=kappa/2*C
        A[s*D:(s+1)*D,s*D:(s+1)*D]-=kappa/2*np.eye(D)
    for s in range(1,D):
        A[:D,s*D:(s+1)*D]+=gamma*np.eye(D);A[s*D:(s+1)*D,s*D:(s+1)*D]-=gamma*np.eye(D)
    vals,V=eigh(H);j=1+np.argmax([abs(np.vdot(V[:,a],z*V[:,0]))**2 for a in range(1,q)]);gap=vals[j]-vals[0]
    op=np.outer(V[:,j],V[:,0]);op=op.reshape(-1,order='F')
    ideal=-1j*gap
    eig=eigvals(A);obs=min(eig,key=lambda x:abs(x-ideal))
    # unencoded neutral noise probability κ/2 for +/- logical shift
    E=.5*(np.kron(X,X)+np.kron(X.T,X.T))-np.eye(D)
    bare=min(eigvals(L+kappa*E),key=lambda x:abs(x-ideal))
    counts=decoder(q)[2]
    perturb=0j
    for d,c in enumerate(counts):
        U=np.linalg.matrix_power(X,d);C=np.kron(U.conj(),U)
        perturb+=c*np.vdot(op,(C-np.eye(D))@op)
    strength=abs(np.vdot(V[:,j],z*V[:,0]))**2
    assert strength>1e-10
    return dict(q=q,kappa=kappa,gamma=gamma,gap=float(gap),electric_weight=float(strength),encoded_width=float(-obs.real),encoded_frequency=float(-obs.imag),unencoded_width=float(-bare.real),pred_width=float(-perturb.real*kappa*kappa/gamma),scaled=float(-obs.real*gamma/(kappa*kappa)),pred_scaled=float(-perturb.real))
if __name__=='__main__':
    out=[]
    for q in (3,5,7):
        _,fault,counts=decoder(q)
        pred=sum(counts[d]*(1-np.cos(2*np.pi*d/q)) for d in range(q))
        rates=[]
        for gamma in (1.,4.,16.):
            for k in (.1,.03,.01,.003):
                v=cycle(q,k,gamma,fault);rates.append(dict(kappa=k,gamma=gamma,width=float(-v.real),scaled=float(-v.real*gamma/k**2),pred=float(pred)))
        assert abs(rates[-1]['scaled']-pred)<.03
        out.append(dict(q=q,pair_counts=counts.tolist(),rates=rates))
    q=3;_,fault,_=decoder(q)
    poles=[quantum(q,k,g,fault) for g in (1.,4.,16.) for k in (.1,.03,.01,.003)]
    assert abs(poles[-1]['scaled']-poles[-1]['pred_scaled'])<.03
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(characteristics=out,poles=poles),indent=2)+'\n')
    print('PASS',len(out),len(poles));print(out[0]['pair_counts']);print(poles[3]);print(poles[-1])
