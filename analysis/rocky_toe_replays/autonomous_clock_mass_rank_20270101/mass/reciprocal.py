"""Reciprocal contact removes separate number conservation, and flux dynamics bounds."""
import numpy as np,itertools as it,math,json
from pathlib import Path
from scipy.optimize import minimize
from flux import matrix
from spin_lift import A,adj
HERE=Path(__file__).resolve().parent
def tree_gauge(B):
    ed=[tuple(map(int,e))for e in zip(*np.where(np.triu(adj,1)))];tree=[];phase={0:1+0j}
    while len(phase)<6:
        for i,j in ed:
            if (i in phase)==(j in phase):continue
            if j in phase:i,j=j,i
            phase[j]=phase[i]*B[i,j]
            tree.append(tuple(sorted((i,j))))
    g=np.array([phase[i]for i in range(6)])
    # gauge adjacency becomes g_i A_ij conjugate(g_j)
    H=g[:,None]*B*g.conj()[None,:]
    assert max(abs(H[i,j]-1)for i,j in tree)<1e-12
    return H,tree,[e for e in ed if e not in tree]
def onebody(f,theta,tree,free,t):
    D=np.eye(9)+3*np.sqrt(2)*matrix(f)
    H=np.zeros((24,24),complex)
    H[:9,9:18]=D;H[9:18,:9]=D.T
    for i,j in tree:H[18+i,18+j]=H[18+j,18+i]=-1
    for (i,j),x in zip(free,theta):
        H[18+i,18+j]=-np.exp(1j*x);H[18+j,18+i]=H[18+i,18+j].conjugate()
    H[4,18]=H[18,4]=-t # middle occupation on first flag
    return H
def solve(f,theta,tree,free,t):
    H=onebody(f,theta,tree,free,t)
    w,v=np.linalg.eigh(H);P=v[:,:8]@v[:,:8].conj().T
    val=float(w[:8].sum())
    grad=np.array([2*np.imag(P[18+j,18+i]*np.exp(1j*x))for (i,j),x in zip(free,theta)])
    return val,grad,P
def main():
    B,tree,free=tree_gauge(A)
    x=np.array([np.angle(B[i,j])for i,j in free])
    rng=np.random.default_rng(20270101)
    rows=[]
    for t in (1/81,.1,1.):
        scan=[]
        for f in it.product([1,-1],repeat=4):
            pref=solve(f,x,tree,free,t)[0]
            best=None
            for init in (x,-x,rng.uniform(-np.pi,np.pi,7),rng.uniform(-np.pi,np.pi,7)):
                obj=lambda q:solve(f,q,tree,free,t)[:2]
                result=minimize(obj,init,jac=True,method='BFGS',options={'gtol':1e-9,'maxiter':250})
                if best is None or result.fun<best.fun:best=result
            val,grad,P=solve(f,best.x,tree,free,t)
            assert np.max(abs(grad))<1e-5
            Q=P[:18,:18]
            # Exact Slater formula for occupancy variance with full CAR
            # antisymmetry; nonzero implies true count/edge entanglement.
            var=float(np.trace(Q-Q@Q).real)
            H=onebody(f,best.x,tree,free,t);edge=-H[18:,18:]
            w,U=np.linalg.eigh(edge);P2=U[:,-2:]@U[:,-2:].conj().T
            defect=4*np.sqrt(2)-w[-2:].sum()
            residual=np.linalg.norm(edge-np.sqrt(2)*(3*P2-np.eye(6)))**2
            assert abs(residual-6*np.sqrt(2)*defect)<1e-10
            scan.append(dict(signs=list(f),energy=val,starting_MUB_energy=pref,gradient=float(np.linalg.norm(grad)),
                             count_average=float(np.trace(Q).real),count_variance=var,edge_defect=float(defect),Gram_defect_squared=float(residual)))
        scan.sort(key=lambda r:r['energy'])
        assert scan[0]['signs'] in ([1,1,-1,1],[1,-1,1,1])
        assert scan[0]['count_variance']>0
        rows.append(dict(bridge=t,scan=scan))
    D=json.loads((HERE/'joint_vacuum.json').read_text())['equal_primitive_couplings']
    dZ=D['signed_flux_margin'];dA=min(r['strict_margin']for r in D['allocations'])
    # t is operator norm in any fixed-N CAR sector (one positive and one
    # negative mode), not N*t. Trial has zero contact expectation before
    # mixing. Positive flip kinetic pays 4 Gamma on localized sign state.
    C=7*math.pi/math.sqrt(3*math.sqrt(2))
    t=3**-6;Gamma=3**-12;kappa=3**-20
    eps=t+4*Gamma+C*math.sqrt(kappa)
    out=dict(static_phase_local_optimizations=rows,spanning_tree=tree,free_angles=free,
             rigorous_contact_interval=[0,dZ/2],exact_count_margin=dZ,allocation_margin=dA,
             dynamic_fixed_example=dict(bridge=t,Z2_flip=Gamma,angle_kinetic=kappa,excess=eps,
                bad_sign_probability_bound=min(1,eps/dZ),
                edge_defect_expectation_bound=eps*max(1,4*np.sqrt(2)/dA),
                Gram_defect_squared_expectation_bound=6*np.sqrt(2)*eps*max(1,4*np.sqrt(2)/dA)),
             scope='continuous optimizations numerical (not global); rigorous bounds via Ky Fan and joint matter-field variational principle, supplied compact cycle-angle kinetic')
    (HERE/'reciprocal.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS reciprocal CAR contact and spinor vacuum stability',[(r['bridge'],r['scan'][0])for r in rows])
if __name__=='__main__':main()
