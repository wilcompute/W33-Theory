"""Conditional histories with a 27-state E6 register."""
import numpy as np
from scipy.linalg import eigvalsh
from itertools import combinations,product
from patch_stress import lat
from incidence import pentagram,edges
from auto import moves

def labels():
    R=np.array(pentagram()['doubled_E7_roots'],dtype=np.int64)
    N=np.eye(8)-np.linalg.pinv(R)@R
    system=[]
    for i,j in combinations(range(8),2):
        u=np.eye(8,dtype=int)[i]-np.eye(8,dtype=int)[j]
        system.extend([2*u,-2*u])
    for S in combinations(range(8),4):
        system.append(np.array([1 if i in S else -1 for i in range(8)]))
    # Choose one orientation of the roots outside E6, then work in Dynkin pairings.
    v=next(u for u in system if np.linalg.norm(N@u)>1e-7)
    W=np.stack([u for u in system if np.linalg.norm(N@(u-v))<1e-7])
    assert len(W)==27 and not np.any((W@R.T)%4)
    assert len(set(map(tuple,W@R.T)))==27
    perms=[]
    for r in R:
        transformed=W-((W@r)//4)[:,None]*r
        perms.append([W.tolist().index(w.tolist()) for w in transformed])
    return np.array(perms),W@R.T//4

def branches():
    start=(4,1,2,3)
    options={}
    for i,F,t in moves(start):
        for j,B,u in moves(t):
            if i==0:e=(j,4)
            elif j==0:e=(0,i)
            else:
                assert j==i
                e=tuple(sorted({1,2,3}-{i}))
            assert e not in options
            options[e]=2+len(F)+len(B)
    assert set(options)==set(edges)
    return np.array([options[e] for e in edges])
def test():
    perm,charges=labels()
    cost=branches()
    prob=2.**(-cost/2)
    assert prob.sum()==1
    U=np.eye(27)[perm]
    for i,j in combinations(range(10),2):
        assert np.array_equal(perm[i,perm[j]],perm[j,perm[i]])==bool(set(edges[i])&set(edges[j]))
    # No clock parameter: resolved histories split at a renewal, reflect at its end.
    # Step phases are remaining exchange ticks, held in the clock.
    def step(state):
        new={}
        for (path,r),psi in state.items():
            if r==0:
                for a in range(10):
                    new[path+(a,),int(cost[a])-1]=psi*np.sqrt(prob[a])
            elif r==1:new[path,0]=U[path[-1]]@psi
            else:new[path,r-1]=psi
        return new
    source=np.eye(27)[:,0]
    state={((),0):source}
    records=[]
    residual=0
    for n in range(21):
        Q=np.stack(list(state.values()))
        rho=Q.T@Q
        assert abs(np.trace(rho)-1)<1e-11
        assert all(sum(cost[a] for a in path)-r==n for path,r in state)
        if n in [0,6,8,12,14,16,20]:
            records.append([n,len(state),float(np.trace(rho@rho)),float(rho[0,0])])
        if n==20:break
        nxt=step(state)
        # Recover the parent by the adjoint, including all ten amplitudes.
        for (path,r),psi in state.items():
            if r==0:
                got=sum(np.sqrt(prob[a])*nxt[path+(a,),int(cost[a])-1] for a in range(10))
            elif r==1:got=U[path[-1]].T@nxt[path,0]
            else:got=nxt[path,r-1]
            residual=max(residual,float(np.linalg.norm(got-psi)))
        state=nxt
    assert residual<1e-12
    channel=np.einsum('a,aij->ij',prob,U)
    eig=eigvalsh(channel)
    assert sum(abs(eig-1)<1e-10)==1
    return dict(charges=charges.tolist(),costs=cost.tolist(),spectrum=eig.round(10).tolist(),
                conditional=records,max_inverse_error=residual)
if __name__=='__main__':
    d=test();print(d['spectrum'],d['conditional'])
