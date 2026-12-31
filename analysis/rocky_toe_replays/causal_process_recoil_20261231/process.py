"""Choi temporal versus spatial control. Exact symplectic census; marginal tests."""
import itertools as it,json,numpy as np
def swap(d):
    return np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
def red(J,d,which):
    T=J.reshape(d,d,d,d)
    return np.trace(T,axis1=which,axis2=which+2)
def randU(d,rng):
    A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    Q,R=np.linalg.qr(A); return Q@np.diag(np.diag(R)/abs(np.diag(R)))
def main():
    # Pauli vectors (x_A,z_A,x_B,z_B); A=input, B=output.
    V=np.array(list(it.product(range(3),repeat=4)),dtype=int)
    S=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
    total=tp=bi=sw=0
    for a in V[1:]:
        for b in V[(V@S.T@a)%3==1]: # a^T S b=1
            orth=V[((V@S.T@a)%3==0)&((V@S.T@b)%3==0)]
            for c in orth[np.any(orth,axis=1)]:
                for d in orth[(orth@S.T@c)%3==1]:
                    M=np.stack((a,b,c,d),axis=1)
                    assert np.array_equal((M.T@S@M)%3,S%3)
                    total+=1
                    local=not np.any(M[:2,2:]) and not np.any(M[2:,:2])
                    exchange=not np.any(M[:2,:2]) and not np.any(M[2:,2:])
                    tp+=local;sw+=exchange;bi+=local or exchange
    assert (total,tp,bi,sw)==(51840,576,1152,576)
    rng=np.random.default_rng(92)
    maxerr=0.;checks=0
    for d in [2,3,4,5,7]:
        I=np.eye(d);P=swap(d); reset=np.zeros((d,d));reset[0,0]=1
        J=np.kron(I/d,reset)
        for t in [.01,.2,.5,.75,1.]:
            U=np.sqrt(1-t)*np.eye(d*d)+1j*np.sqrt(t)*P
            E=red(U@J@U.conj().T,d,1)
            maxerr=max(maxerr,float(np.max(abs(E-((1-t)*I/d+t*reset)))))
            # any input marginal deviations imply input-dependent total trace
            checks+=1
        for _ in range(20):
            W=randU(d,rng);v=W.T.ravel()/np.sqrt(d);K=np.outer(v,v.conj())
            A,B=randU(d,rng),randU(d,rng);U=np.kron(A,B)
            maxerr=max(maxerr,float(np.max(abs(red(U@K@U.conj().T,d,1)-I/d))))
            checks+=1
    d=3;X=np.roll(np.eye(d),1,axis=0);u=X.T.ravel()/np.sqrt(d)
    t=.75;U=np.sqrt(1-t)*np.eye(9)+1j*np.sqrt(t)*swap(d)
    z=U@u;K=np.outer(z,z.conj())
    vals=np.linalg.eigvalsh(red(K,d,1))
    assert np.allclose(vals,[1/12,1/3,7/12])
    # best postselected interpretation of this one transformed Choi map; common scalar λ <= 1/(d*λmax)
    scale=1/(d*max(vals)); success=[float(d*x*scale) for x in vals]
    assert np.allclose(success,[1/7,4/7,1])
    assert maxerr<1e-12
    print(json.dumps({'status':'pass','symplectic_actions':total,'all_channel_preserving':tp,'bistochastic_preserving':bi,'orientation_reversal_actions':sw,'projective_clifford_all_channel_preserving':81*tp,'projective_clifford_total':81*total,'marginal_checks':checks,'max_residual':maxerr,'order_three_shift_choi_input_spectrum':vals.tolist(),'postselected_max_scale':scale,'extreme_success_probabilities':success},indent=2))
if __name__=='__main__':main()
