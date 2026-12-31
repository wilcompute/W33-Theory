"""Optimal color-preserving vacuum-ancilla partial SWAP and postselection trap."""
import numpy as np,json,itertools as it
from scipy.linalg import block_diag
def swap(d):
    return np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
def opt(t):
    c=np.sqrt(1-t);s=np.sqrt(t);C=c+s
    amp=C-np.sqrt(max(0,C*C-1));p=amp*amp
    x=np.sqrt(amp*c); y=np.exp(1j*np.pi/4)*np.sqrt(amp*s)
    A=np.array([[x,y],[y,x]],complex)
    U,D,Vh=np.linalg.svd(A)
    r=D[1];B=np.array([[1,0,0],[0,r,np.sqrt(max(0,1-r*r))],[0,-np.sqrt(max(0,1-r*r)),r]],complex)
    W=block_diag(U,1)@B@block_diag(Vh,1)
    return p,A,W
def kraus(A,d):
    return A[0,0]*A[1,1]*np.eye(d*d)+A[0,1]*A[1,0]*swap(d)
def fock(W,d):
    X=np.kron(W,np.eye(d));n=3*d
    rows=list(it.combinations_with_replacement(range(n),2));K=np.zeros((d*d,d*d),complex);full=np.zeros((len(rows),d*d),complex)
    for i,j in it.product(range(d),repeat=2):
        a=i;b=d+j
        for row,(r,s) in enumerate(rows):
            full[row,i*d+j]=(X[r,a]*X[s,b]+X[s,a]*X[r,b])/np.sqrt(1+(r==s))
        for r,s in it.product(range(d),repeat=2): K[r*d+s,i*d+j]=full[rows.index((r,d+s)),i*d+j]
    return K,full
def main():
    cases=[];err=0.;rng=np.random.default_rng(67);n=0
    for d in [2,3,4,5]:
        S=swap(d);I=np.eye(d*d)
        for t in [.05,.2,.5,.75,.95]:
            p,A,W=opt(t);c=np.sqrt(1-t);s=np.sqrt(t);K,F=fock(W,d)
            E=max(np.max(abs(W.conj().T@W-np.eye(3))),np.max(abs(W[:2,:2]-A)),np.max(abs(F.conj().T@F-I)),np.max(abs(K-np.sqrt(p)*(c*I+1j*s*S))),np.max(abs(K.conj().T@K-p*I)))
            err=max(err,float(E))
            # exact two-pass cascade with only final coincidence (separate vacuum loss modes)
            C=kraus(A@A,d);goal=K@K
            assert np.max(abs(C-goal-2j*p*c*s*(I+S)))<1e-12
            ev=np.linalg.eigvalsh(C.conj().T@C)
            assert np.allclose([ev[0],ev[-1]],[p*p,p*p*(1+32*t*(1-t))])
            cases.append({'d':d,'t':t,'success':p,'one_pass_residual':float(E),'two_pass_min_success':float(ev[0]),'two_pass_max_success':float(ev[-1]),'two_pass_symmetry_bias':float(ev[-1]/ev[0])})
            # for fixed target ratio any modulus imbalance can only increase norm
            amp=np.sqrt(p)
            for _ in range(100):
                a,b=rng.uniform(-2,2,2)
                B=np.array([[np.sqrt(amp*c)*np.exp(a),np.sqrt(amp*s)*np.exp(b+1j*np.pi/4)],[np.sqrt(amp*s)*np.exp(-b+1j*np.pi/4),np.sqrt(amp*c)*np.exp(-a)]])
                assert np.linalg.norm(B,2)>=1-1e-12;n+=1
    assert err<1e-12
    print(json.dumps({'status':'pass','controls':cases,'imbalance_trials':n,'max_residual':err},indent=2))
if __name__=='__main__':main()
