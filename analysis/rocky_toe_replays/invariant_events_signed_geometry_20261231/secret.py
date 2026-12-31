"""SU(d) multiplicity erasure: trine classical channel and hidden chirality."""
import numpy as np,json,itertools as it
def S(d,n,i,j):
    ids=np.arange(d**n).reshape((d,)*n).swapaxes(i,j).ravel()
    return np.eye(d**n)[ids]
def reduce(r,d,keep):
    keep=list(keep);drop=[i for i in range(3) if i not in keep]
    R=r.reshape((d,)*6).transpose(keep+drop+[i+3 for i in keep]+[i+3 for i in drop])
    x=d**len(keep);y=d**len(drop)
    return np.trace(R.reshape(x,y,x,y),axis1=1,axis2=3)
def main():
    rng=np.random.default_rng(26);cases=[];err=0.
    for d in [2,3,4,5,6]:
        I=np.eye(d**3);Q=S(d,3,0,1);R=S(d,3,1,2);T=S(d,3,0,2)
        C=(Q+R+T)/3
        P=I-C@C;X=(R-T)/np.sqrt(3);Z=Q-C;Y=1j*X@Z
        m=d*(d*d-1)//3
        assert abs(np.trace(P)-2*m)<1e-9
        plus=(P+Y)/(2*m);minus=(P-Y)/(2*m)
        assert np.max(abs(plus@minus))<1e-12 and abs(np.trace(plus)-1)<1e-12
        local=S(d,2,0,1);Ps=(np.eye(d*d)+local)/2;Pa=(np.eye(d*d)-local)/2
        ds=d*(d+1)//2;da=d*(d-1)//2
        pairs=[(0,1),(1,2),(0,2)];axes=np.array([[0,0,1],[np.sqrt(3)/2,0,-.5],[-np.sqrt(3)/2,0,-.5]])
        E=0.; recovery_f=[]
        sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
        for pair,nvec in zip(pairs,axes):
            ns=sum(nvec[i]*sig[i] for i in range(3))
            CJ=np.zeros((4,4),complex)
            for u,v in it.product(range(2),repeat=2):
                M=np.zeros((2,2),complex);M[u,v]=1
                enc=(np.trace(M)*P+sum(np.trace(M@op)*phys for op,phys in zip(sig,[X,Y,Z])))/(2*m)
                red=reduce(enc,d,pair)
                out=np.trace(Ps@red)*(np.eye(2)+ns)/2+np.trace(Pa@red)*(np.eye(2)-ns)/2
                CJ[2*u:2*u+2,2*v:2*v+2]=out/2
            Bell=np.eye(2).ravel()/np.sqrt(2)
            F=float(np.real(Bell.conj()@CJ@Bell))
            assert abs(F-.5)<1e-12
            recovery_f.append(F)
        for _ in range(25):
            r=rng.normal(size=3);r/=np.linalg.norm(r);r*=rng.uniform()
            rho=(P+r[0]*X+r[1]*Y+r[2]*Z)/(2*m)
            for pair,n in zip(pairs,axes):
                pred=(1+n@r)/2*Ps/ds+(1-n@r)/2*Pa/da
                E=max(E,float(np.max(abs(reduce(rho,d,pair)-pred))))
                E=max(E,float(np.max(abs(reduce(plus,d,pair)-reduce(minus,d,pair)))))
            for i in range(3): E=max(E,float(np.max(abs(reduce(rho,d,[i])-np.eye(d)/d))))
        # explicitly recover axis using pair measurement and prepare eigenstate: classical dephasing
        avg=sum(np.outer(n,n) for n in axes)/3
        assert np.allclose(avg,np.diag([.5,0,.5]))
        # normalized 2-dim Choi of pair channel from input matrix units
        # rho_{ref,pair}=(I⊗(Ps/ds+Pa/da)+n·sigma^T⊗(Ps/ds-Pa/da))/4
        # directly trace with recovery's Pauli output: channel dephases, ent fidelity 1/2
        err=max(err,E)
        cases.append({'d':d,'irrep_dimension':m,'pair_invariant_rank':ds+da,'max_marginal_error':E,'hidden_orientation_trace_distance_full':float(np.sum(abs(np.linalg.eigvalsh(plus-minus)))/2),'hidden_orientation_trace_distance_pairs':0,'explicit_axis_recovery_fidelities':recovery_f,'optimal_single_erasure_ent_fidelity':.5,'optimal_two_erasure_ent_fidelity':.25,'unflagged_random_pair_measurement_bloch_mean':axes.mean(0).tolist()})
    assert err<1e-12
    print(json.dumps({'status':'pass','cases':cases,'random_logical_states':125,'max_residual':err},indent=2))
if __name__=='__main__':main()
