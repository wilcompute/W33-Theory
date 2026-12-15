"""TOE follow-up: five verifiable mathematical controls."""
import numpy as np
from scipy.linalg import eigvalsh, svdvals
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import eigsh, expm_multiply
from scipy.sparse.csgraph import shortest_path
from scipy.integrate import solve_ivp
from itertools import product, combinations
from collections import Counter
from pathlib import Path
import json, math
HERE=Path(__file__).parent
def channel():
    g=json.loads((HERE/'toe_20261214_schlafli_independent_results.json').read_text())['geometry']
    M=np.array([[int(i in s) for i in range(45)] for s in g['W33_to_GQ_spreads']])
    N=np.array([[int(i in s) for i in range(27)] for s in g['incidence_lines']])
    J=np.ones((45,45)); P0=J/45
    W=(M.T@M-72*P0)/12; C=(N@N.T-15*P0)/6
    A=N@N.T-3*np.eye(45)
    assert np.allclose(W@C,0) and np.allclose(W+C+P0,np.eye(45))
    # Rank-one diagonal controls and strong regularity.
    assert np.all(A.sum(1)==12) and np.array_equal(A@A,9*np.eye(45)+3*J)
    sigs=M.T
    assert len({tuple(r) for r in sigs})==45
    gaps={}
    for i,j in combinations(range(45),2):
        if A[i,j]:
            v=sigs[i]-sigs[j]; v*=int(v[np.flatnonzero(v)[0]])
            gaps[tuple(v)]=gaps.get(tuple(v),0)+1
    assert len(gaps)==270 and max(gaps.values())==1
    # Actual exact integer weights with unique squared gaps, one constructive example.
    rng=np.random.default_rng(20261215)
    for _ in range(100):
        w=rng.integers(1,10000000,40,dtype=np.int64)
        diag=w@M; e=[abs(int(diag[i]-diag[j])) for i,j in combinations(range(45),2) if A[i,j]]
        if min(e)>0 and len(set(e))==270:break
    else:raise AssertionError('no separating control')
    # SVD of one local projector and all 40 controls.
    T=[W@np.diag(m)@C for m in M]
    s=[svdvals(x) for x in T]
    frame=sum(x.T@x for x in T); reverse=sum(x@x.T for x in T)
    a=np.trace(frame)/20; b=np.trace(reverse)/24
    assert np.allclose(frame,a*C) and np.allclose(reverse,b*W)
    # Commutant under symplectic transvections, ordered pairs orbit.
    V=np.array(g['point_vectors']); assert V.shape==(40,4)
    J4=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
    ix={tuple(v):i for i,v in enumerate(V)}
    sig_index={tuple(r):i for i,r in enumerate(sigs)}
    perms=[]
    for v in V:
        G=(np.eye(4,dtype=int)+np.outer(v,J4@v))%3
        p=[]
        for x in V:
            y=G@x%3;y=y*int(y[np.flatnonzero(y)[0]])%3;p.append(ix[tuple(y)])
        pm=[]
        for col in sigs:
            z=np.zeros(40,int);z[p]=col;pm.append(sig_index[tuple(z)])
        perms.append(pm)
    unseen=set(product(range(45),repeat=2));orbits=[]
    while unseen:
        root=min(unseen);q=[root];seen={root}
        for i,j in q:
            for pm in perms:
                y=(pm[i],pm[j])
                if y not in seen:seen.add(y);q.append(y)
        unseen-=seen;orbits.append(len(seen))
    assert sorted(orbits)==[45,540,1440]
    return dict(orbit_sizes=sorted(orbits),commutant_dimension=len(orbits),edges=270,unique_edge_gaps=len(gaps),
        separating_weights=w.tolist(),single_control_rank=int(sum(s[0]>1e-9)),
        single_control_singular_values=np.round(s[0][s[0]>1e-9],12).tolist(),
        all_control_ranks=sorted(set(int(sum(x>1e-9)) for x in s)),
        C_to_W_frame_scalar=float(a),W_to_C_frame_scalar=float(b),lie_dimension=45**2)
def chirality():
    # T6 factorized flux search. u+v+w=0 and a positive Kähler inverse-area vector.
    vec=list(product(range(-2,3),repeat=3)); examples=[]
    for u,v in combinations(vec,2):
        w=tuple(-a-b for a,b in zip(u,v))
        if max(map(abs,w))>2 or not any(w):continue
        indices=[math.prod(x) for x in (u,v,w)]
        if sum(indices)!=3:continue
        t=np.cross(u,v)
        if np.all(t<0):t=-t
        if not np.all(t>0):continue
        t=t//math.gcd(*map(int,t));examples.append((u,v,w,t.tolist(),indices))
    assert examples
    u,v,w,t,indices=min(examples,key=lambda x:(sum(abs(a) for r in x[:3] for a in r),sum(x[3]),x[0],x[1]))
    F=np.array([u,v,w]);assert np.all(F.sum(0)==0) and np.all(F@t==0)
    # c2 coefficients for basis omega_i omega_j, c3 coefficient.
    c2=[-int(F[:,i]@F[:,j]) for i,j in combinations(range(3),2)]
    assert sum(indices)==3
    # Left handed Weyl SM family q=6Y; color cubic, color^2 U1, weak^2 U1, grav U1, U1^3.
    reps=[('Q',3,2,1,1),('uc',3,1,-4,-1),('dc',3,1,2,-1),('L',1,2,-3,0),('ec',1,1,6,0),('nc',1,1,0,0)]
    anomalies=[sum(dw*s for _,dc,dw,q,s in reps),sum(dw*q for _,dc,dw,q,s in reps if dc==3),
        sum(dc*q for _,dc,dw,q,s in reps if dw==2),sum(dc*dw*q for _,dc,dw,q,s in reps),
        sum(dc*dw*q**3 for _,dc,dw,q,s in reps)]
    assert anomalies==[0]*5
    # vectorlike 10 of SO10 is 5+5bar; add singlet.
    return dict(flux_rows=F.tolist(),inverse_areas=t,indices=indices,net_27_index=sum(indices),
        c2_coefficients=c2,c3=2*sum(indices),flux_solutions_in_box=len(examples),
        SM_anomaly_numerators=anomalies,weak_doublets=sum(dc for _,dc,dw,q,s in reps if dw==2))
def conformal():
    # g=-dt^2+a(t)^-2 dx^2; conformally coupled massive chi evolves in proper time
    # chi_dot=a p, p_dot=-(a k^2 + m^2/a) chi.
    rows=[]
    for delta in [0,.1,.25,.5]:
        for freq in [1,2]:
            def a(t):return 1.5+delta*np.cos(2*np.pi*freq*t)
            def mat(m,k):
                def ode(t,y):
                    x=a(t);return (np.array([[0,x],[-x*k*k-m*m/x,0]])@y.reshape(2,2)).ravel()
                return solve_ivp(ode,(0,1),np.eye(2).ravel(),rtol=2e-11,atol=2e-13).y[:,-1].reshape(2,2)
            target=1.5/np.sqrt(2.25-delta**2)
            T=mat(.002,0);estimate=2*(1-np.trace(T)/2)/.002**2
            assert abs(target-estimate)<3e-6
            # At finite k,m, frequency probes temporal order.
            F=mat(1.1,1.3)
            rows.append(dict(delta=delta,frequency=freq,small_mass_coefficient=float(target),
                observed=float(estimate),finite_mass_halftrace=float(np.trace(F)/2)))
    assert abs(rows[-1]['finite_mass_halftrace']-rows[-2]['finite_mass_halftrace'])>1e-4
    return rows
def scaling():
    # On odd chain m=2n+1, K_ij=(-1)^(j-i-1) for i<j; row sum zero.
    # Closed rank-two perturbation R=u wedge v, K+R nonsingular if K^-1 R nilpotent.
    results=[]
    for n in [2,3,4]:
        m=2*n+1;d=2*n
        K=np.zeros((m,m),int)
        for i,j in combinations(range(m),2):K[i,j]=(-1)**(j-i-1);K[j,i]=-K[i,j]
        assert np.all(K.sum(1)%3==0)
        # Choose u,w rows from K: isotropic pair because K_ij never zero, use sum of two rows to cancel.
        u=K[0]%3;v=(K[1]+K[2])%3
        R=(np.outer(u,v)-np.outer(v,u))%3
        ps=list(combinations(range(m),2))
        def key(A):return bytes(int(A[i,j]) for i,j in ps)
        def matrix(k):
            A=np.zeros((m,m),dtype=np.int8)
            for (i,j),x in zip(ps,k):A[i,j]=x;A[j,i]=(-x)%3
            return A
        def moves(A):
            for i in range(m-1):
                j=i+1
                for t in [1,2]:
                    B=A.copy();q=t*(A[:,i]+A[:,j]);B[:,i]=(A[:,i]+q)%3;B[:,j]=(A[:,j]-q)%3
                    q=t*(B[i]+B[j]);B[i]=(B[i]+q)%3;B[j]=(B[j]-q)%3
                    yield key(B)
        total=(3**d-1)*(3**(d-1)-3)//24
        containing=(3**(d-2)-1)//2
        inner=(3**(d-2)-1)*(3**(d-3)-3)//48
        zero_fraction=(containing+9*inner)/(total/2)
        bound=1/(2*n*(1-zero_fraction))
        row=dict(rank=n,states_formula=total,degree=4*n,endpoint_zero_fraction=zero_fraction,normalized_gap_upper_bound=bound)
        if n<=3:
            start=key(R);states=[start];idx={start:0};rr=[];cc=[]
            for i,k in enumerate(states):
                for z in moves(matrix(k)):
                    if z not in idx:idx[z]=len(states);states.append(z)
                    rr.append(i);cc.append(idx[z])
            assert len(states)==total,(len(states),total)
            A=coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(total,total)).tocsr()
            assert (A-A.T).nnz==0
            L=eye(total)-A/(4*n)
            ev=eigsh(L,k=4,which='SM',return_eigenvectors=False,tol=1e-8)
            gap=sorted(ev)[1];assert gap<=bound+1e-8
            # Finite-size heat spectral dimension: exact at rank2, stochastic trace at rank3.
            ts=[.3,1.,3.,10.,20.]
            if n==2:
                full=eigvalsh(L.toarray())
                heat=[dict(t=t,d_s=float(2*t*np.sum(full*np.exp(-t*full))/np.sum(np.exp(-t*full)))) for t in ts]
            else:
                rng=np.random.default_rng(12345)
                Z=rng.choice([-1.,1.],size=(total,24))
                Z-=Z.mean(axis=0)
                heat=[]
                for t in ts:
                    Y=expm_multiply(-t*L,Z)
                    den=1+np.sum(Z*Y,axis=0)
                    num=np.sum(Z*(L@Y),axis=0)
                    value=2*t*num.mean()/den.mean()
                    se=np.std(2*t*num-value*den,ddof=1)/np.sqrt(Z.shape[1])/den.mean()
                    heat.append(dict(t=t,d_s=float(value),sampling_se=float(se)))
            shell=Counter(map(int,shortest_path(A,directed=False,unweighted=True,indices=0)))
            row.update(measured_normalized_gap=float(gap),graph_enumerated=True,
                       heat_dimension=heat,root_distance_shells=dict(sorted(shell.items())))
        else:row['graph_enumerated']=False
        results.append(row)
    return results
def boundary():
    # Compensating charge c, gauge eigenvalue zeta^((q-c).g).
    # On invariant states c=q, boundary translation controlled by y contributes zeta^(c.y).
    V=list(product(range(3),repeat=2));survivors=0;checks=0
    for a,b in product(range(3),repeat=2):
        for x,c in product(V,repeat=2):
            q=tuple(a*b*z%3 for z in x)
            phases=Counter(sum((q[i]-c[i])*g[i] for i in range(2))%3 for g in V)
            amp=phases[0]-phases[1];assert phases[1]==phases[2] and amp==(9 if q==c else 0)
            if amp:
                survivors+=1
                for y,g in product(V,repeat=2):
                    # Translation T_-y acting on Fourier charge wave sum zeta^(c.r)|r>
                    for r in V:
                        left=(sum(q[i]*g[i]+c[i]*(r[i]+y[i]-g[i]) for i in range(2)))%3
                        right=(sum(c[i]*r[i]+q[i]*y[i] for i in range(2)))%3
                        assert left==right
                        checks+=1
    assert survivors==81
    return dict(bulk_charge_sectors=81,combined_gauge_invariant_sectors=survivors,
        exact_phase_checks=checks,resource_basis_states=729,
        physical_encoding='|a,b,x> |q=abx> |y>; gauge invariant charged rotor')
def main():
    out={}
    for k,f in [('channel',channel),('chirality',chirality),('conformal',conformal),('scaling',scaling),('boundary',boundary)]:
        out[k]=f(); print(k,json.dumps(out[k]),flush=True)
    (HERE/'toe_20261215_channel_flux_scaling_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__': main()
