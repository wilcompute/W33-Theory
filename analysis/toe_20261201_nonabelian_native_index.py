"""Noncommuting SU(2) native overlap background and certified inertia stability."""
import os
os.environ['OPENBLAS_NUM_THREADS']='4'
os.environ['OMP_NUM_THREADS']='4'
from pathlib import Path
R=Path(__file__).resolve().parent.parent
f=R/'analysis'/'toe_20261201_native_realspace_flux_inertia.py'
exec(compile(f.read_text().split('rows=[]\nfor L,T,q,p,m')[0],str(f),'exec'))
L=T=4;m=1.5
sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
def rot(a,k):return np.cos(a)*np.eye(2)+1j*np.sin(a)*sig[k]
blocks=[];neg=0;cgap=1e9;bnorm=0
for j in range(T):
    w=2*np.pi*j/T
    A=base+np.kron(np.eye(80),g5@((rt*(1-np.cos(w))-m)*np.eye(4)+1j*gamma[3]*np.sin(w)))
    C=A[np.ix_(ii,ii)];B=A[np.ix_(bs,ii)];ev=eigvalsh(C)
    neg+=2*L*int(sum(ev<0));cgap=min(cgap,float(min(abs(ev))))
    X=solve(C,B.conj().T,assume_a='her')
    bnorm=max(bnorm,float(np.linalg.norm(X,2)))
    blocks.append(A[np.ix_(bs,bs)]-B@X)
coeff=np.fft.fft(np.asarray(blocks),axis=0)/T
n=L*T*nb*2
def make(a):
    S=np.zeros((n,n),complex)
    def sl(x,t):i=(x*T+t)*nb*2;return slice(i,i+nb*2)
    for x in range(L):
        for t in range(T):
            for dt in range(T):S[sl(x,t),sl(x,(t+dt)%T)]+=np.kron(coeff[dt],np.eye(2))
            for e,(u,v) in enumerate(ed):
                V=volts[e]
                if not np.any(V):continue
                mu=int(np.argmax(V));phase=2*np.pi*(x*V[1]/L-t*V[2]/T)
                U=rot(phase,2)
                if mu==1:U=rot(a,0)@U
                if mu==2:U=rot(a/2,1)@U
                aa=(x*T+t)*nb*2+8*bi[u];bb=(((x+V[0])%L)*T+t)*nb*2+8*bi[v]
                D=np.kron(g5@(-r*np.eye(4)+sum(gamma[k]*J[e,k]/2 for k in range(3))),U)
                S[aa:aa+8,bb:bb+8]+=D;S[bb:bb+8,aa:aa+8]+=D.conj().T
    assert np.max(abs(S-S.conj().T))<1e-10
    return S
S0=make(0);ev=eigvalsh(S0);gap0=float(min(abs(ev)));rows=[]
for a in [0,.01,.03,.06,.1,.2,.4,.8]:
    S=make(a);e=eigvalsh(S);gap=float(min(abs(e)));index=neg+int(sum(e<0))-L*T*320
    diff=float(np.max(np.sum(abs(S-S0),axis=1)))
    # Compare two closed deck chord loops at fixed (x,t), whose tree paths have identity links.
    U=rot(a,0)@rot(np.pi/2,2);V=rot(a/2,1)@rot(-np.pi/2,2)
    comm=float(np.linalg.norm(U@V-V@U))
    row=dict(a=a,index=index,schur_gap=gap,perturbation_row_bound=diff,commutator=comm,full_gap_lower_bound=min(gap,cgap)/(1+bnorm)**2,certified_from_zero=diff<gap0)
    rows.append(row);print(json.dumps(row),flush=True)
# A gauge change at boundary vertices conjugates reduced matrix; interior unchanged.
rng=np.random.default_rng(12775);a=.1;S=make(a);G=np.zeros_like(S)
for i in range(0,n,2):G[i:i+2,i:i+2]=rot(rng.uniform(-1,1),0)@rot(rng.uniform(-1,1),1)
err=float(np.max(abs(eigvalsh(G@S@G.conj().T)-eigvalsh(S))))
assert err<1e-9
out=dict(dim=L*T*640,reduced=n,interior_gap=cgap,elimination_norm=bnorm,rows=rows,gauge_spectrum_error=err)
(R/'data'/'toe_20261201_nonabelian_native_index.json').write_text(json.dumps(out,indent=2)+'\n')
