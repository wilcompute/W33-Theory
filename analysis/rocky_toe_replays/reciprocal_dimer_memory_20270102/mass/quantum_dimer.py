"""Finite compact Z3 two-site gauge repair of the dimer vacuum.
4 address orbitals (2 per physical site), 12 physical CAR orbitals, 1 Z3 link.
Gauss law fixes the oriented link flux relative to background 3 per site.
Local orbital excitations are neutral and preserve total particle number."""
from pathlib import Path
import itertools as it, json
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
HERE=Path(__file__).resolve().parent
# orbital order c0..c3,s0..s3,a0..a3; address 0,1 left; 2,3 right.
def left(i):return (i%4)<2
states=[sum(1<<i for i in S) for S in it.combinations(range(12),6)]
idx={s:i for i,s in enumerate(states)}
flux=np.array([(sum((s>>i)&1 for i in range(12)if left(i))-3)%3 for s in states],int)
electric=(flux!=0).astype(float)
counts=dict(directed_forward_terms=0,crossing_forward_terms=0,negative_CAR_terms=0)
v0=np.random.default_rng(793).normal(size=len(states))
def hop_matrix(i,j,u=1):
    # move j -> i. hop crossing left/right also changes oriented link label;
    # fixed physical Gauss basis carries that label uniquely (tree graph).
    r=[];c=[];v=[]
    for k,s in enumerate(states):
        if not(s>>j&1) or s>>i&1: continue
        x=s^(1<<j);y=x|(1<<i)
        sign=(-1)**(((s&((1<<j)-1)).bit_count()+(x&((1<<i)-1)).bit_count())%2)
        l=idx[y]; step=int(left(i))-int(left(j))
        assert (flux[l]-flux[k]-step)%3==0
        counts["directed_forward_terms"]+=1
        counts["crossing_forward_terms"]+=int(step!=0)
        counts["negative_CAR_terms"]+=int(sign<0)
        r.append(l);c.append(k);v.append(sign*u)
    M=coo_matrix((v,(r,c)),shape=(len(states),)*2).tocsr()
    return M+M.getH()
def build(t,e,N=np.ones(2)):
    # K=1; local and cross terms scale by the same given lapse on support.
    H0=diags(electric*e*sum(N)/2)
    local=[None,None]
    for i in range(4):
        side=i//2
        A=hop_matrix(i,4+i)*t+hop_matrix(4+i,8+i)
        local[side]=A if local[side] is None else local[side]+A
    # Internal a-layer links create local positive/negative mass eigenmodes
    local[0]+=t*hop_matrix(8,9)
    local[1]+=2*t*hop_matrix(10,11)
    # Actual gauge-coupled inter-site movement (two links share the sole electric link).
    cross=t*(hop_matrix(8,10)+hop_matrix(9,11))
    H=H0+N[0]*local[0]+N[1]*local[1]+sum(N)/2*cross
    S=[local[0]+(cross+diags(electric*e))/2,local[1]+(cross+diags(electric*e))/2]
    return H,S,cross
def run():
    tests=[]
    for e in [.2,.5,1.]:
        for t in [.15,.08,.04,.02]:
            N=np.array([.9,1.1])
            H,S,B=build(t,e,N)
            ev,V=eigsh(H,k=5,which='SA',tol=2e-12,v0=v0);ii=np.argsort(ev);ev=ev[ii];V=V[:,ii]
            gaps=ev[1:4]-ev[0]
            # at t=0 neutral sector has one low center per site: internal two-mode exchange yields
            # gaps 2*t^3*N_L and 4*t^3*N_R, third their sum.
            pred=np.array([2*N[0],4*N[1],2*N[0]+4*N[1]])
            scale=t**3/(1+t*t)
            source=np.array([[(np.vdot(V[:,j],s@V[:,j])-np.vdot(V[:,0],s@V[:,0])).real for s in S]for j in range(1,4)])
            residual=np.max(abs(source@N-gaps));assert residual<1e-10
            fd=[]; eps=1e-4
            for i in range(2):
                d=np.eye(2)[i]*eps
                ep=np.sort(eigsh(build(t,e,N+d)[0],k=4,which='SA',tol=2e-12,v0=v0,return_eigenvectors=False))
                em=np.sort(eigsh(build(t,e,N-d)[0],k=4,which='SA',tol=2e-12,v0=v0,return_eigenvectors=False))
                fd.append(((ep[1:]-ep[0])-(em[1:]-em[0]))/(2*eps))
            assert np.max(abs(source-np.array(fd).T))<1e-6
            obs=[float(np.dot(abs(V[:,j])**2,electric)) for j in range(4)]
            assert obs[0]>0 and abs(gaps[0]/scale-pred[0])<.5
            tests.append(dict(electric_penalty=e,t=t,lapse=N.tolist(),vacuum_energy=float(ev[0]),excitation_gaps=gaps.tolist(),
                              scaled_gaps=(gaps/scale).tolist(),predicted_neutral_gaps=pred.tolist(),
                              exact_energy_difference_source=source.tolist(),scaled_source=(source/scale).tolist(),
                              max_uniform_lapse_residual=float(residual),max_source_fd_residual=float(np.max(abs(source-np.array(fd).T))),
                              electric_excitation_probabilities=obs))
    return dict(physical_Gauss_sector_dimension=len(states),transition_checks=counts,cases=tests,scope="Fixed total neutral charge; physical compact link with positive electric cost and reciprocal CAR hopping. Neutral local orbital excitations, not propagating charged particles or photon. Absolute vacuum energy not canceled.")
if __name__=='__main__':
    d=run();(HERE/'quantum_dimer.json').write_text(json.dumps(d,indent=2)+'\n')
    for r in d['cases']:print(r['electric_penalty'],r['t'],r['scaled_gaps'],r['electric_excitation_probabilities'][0],r['max_source_fd_residual'])
