import numpy as np, scipy.linalg as la, scipy.optimize as opt, scipy.integrate as ode, scipy.special as ss, itertools as it, json, pathlib
P=pathlib.Path(__file__).parent
rng=np.random.default_rng(1741)
def graph(n):
    e=np.array(list(it.combinations(range(n),2))); D=np.zeros((n,len(e)))
    D[e[:,0],np.arange(len(e))]=1;D[e[:,1],np.arange(len(e))]=-1
    return e,D
def factory(V,kind):
    n=len(V);e,D=graph(n);V=V-V.mean(0);dif=D.T@V;d2=np.sum(dif*dif,axis=1)
    w=(np.abs(d2-d2.max())<1e-10).astype(float);W=w.sum()
    assert np.linalg.matrix_rank((D*w)@D.T)==n-1
    B=D@(w[:,None]*dif)
    Q=la.helmert(n).T;A=Q.T@D;b=Q.T@B
    L=(A*w)@A.T;v=Q@np.linalg.solve(L,b)
    F=float(np.sum(B*v)); dual=float(np.sum(B*V)**2/(W*d2.max()))
    # Linear map from edge weight variations to source demand fixed by dual V.
    stress=np.array([(D[:,j,None]*dif[j]).ravel() for j in range(len(e))]).T[:,w>0]
    rank=np.linalg.matrix_rank(stress,tol=1e-10)
    assert abs(F-dual)<1e-8 and np.max(np.abs(V-v))<1e-10
    # all-pair optimization from uniform conductance, never supplies the expected support
    def obj(c):
        M=(A*c)@A.T
        try:
            c0=la.cho_factor(M);v=la.cho_solve(c0,b)
            return float(np.sum(v*b)), -np.sum((A.T@v)**2,axis=1)
        except la.LinAlgError:return 1e100,np.zeros(len(c))
    c0=np.ones(len(e))*W/len(e)
    res=opt.minimize(obj,c0,jac=True,method='SLSQP',bounds=[(0,W)]*len(e),constraints={'type':'eq','fun':lambda c:c.sum()-W,'jac':lambda c:np.ones(len(c))},options={'ftol':1e-11,'maxiter':1000})
    cc=res.x;val,grad=obj(cc);gap=(val-F)/max(1,F)
    assert abs(gap)<5e-7,(kind,n,res.message,gap)
    if rank==W:assert np.max(np.abs(cc-w))<1e-3,(kind,n,rank,np.max(np.abs(cc-w)))
    return {'kind':kind,'vertices':n,'source_rank':int(np.linalg.matrix_rank(B,tol=1e-9)),'conductance_budget':int(W),'active_edges':int(W),'diameter_squared':float(d2.max()),'primal_cost':F,'certified_dual_cost':dual,'dual_residual':abs(F-dual),'fixed_voltage_stress_rank':int(rank),'unique_optimal_weights_certificate':bool(rank==W),'diameter_graph_degree_range':[int(np.min(np.abs(D)@w)),int(np.max(np.abs(D)@w))],'optimization_status':str(res.message),'optimization_iterations':int(res.nit),'numerical_optimal_cost':float(val),'optimization_relative_gap':float(gap),'numerical_weights_off_diameter':float(cc[w==0].sum()),'weight_max_discrepancy':float(np.max(np.abs(cc-w)))}
def wheels(m):
    R=1/(2*np.cos(np.pi/(2*m)));t=2*np.pi*np.arange(m)/m
    return np.vstack([np.array([R*np.cos(t),R*np.sin(t),0*t]).T,[0,0,np.sqrt(1-R*R)]])
def ring(m):
    t=2*np.pi*np.arange(m)/m;R=1/(2*np.cos(np.pi/(2*m)))
    return np.array([R*np.cos(t),R*np.sin(t)]).T
def lenz(m,n):
    a=np.linspace(-.6,.6,m);b=np.linspace(-.6,.6,n)
    return np.vstack([np.array([np.cos(a),np.sin(a),0*a,0*a]).T,np.array([0*b,0*b,np.cos(b),np.sin(b)]).T])/np.sqrt(2)
def quantum(n,r):
    # each spectrum sums to n-1 and has mean 1; r=b/a.
    m=n-1
    def f(x):return 1/x+r*np.sqrt(x)
    def dist(x):return (m-1)*f(x)+f(m-(m-1)*x)
    # dense grid across entire 1-high branch plus local optimizations near minima
    g=np.unique(np.r_[np.geomspace(1e-7,.999999,1800),np.linspace(.001,1,2000)])
    vals=dist(g);cand=[(dist(1),1.)]
    for j in range(1,len(g)-1):
        if vals[j]<=vals[j-1] and vals[j]<=vals[j+1]:
            rr=opt.minimize_scalar(dist,bounds=(g[j-1],g[j+1]),method='bounded',options={'xatol':1e-15})
            cand.append((rr.fun,rr.x))
    F,alpha=min(cand); beta=m-(m-1)*alpha
    u=np.zeros(n);u[:2]=[1/np.sqrt(2),-1/np.sqrt(2)]
    L=alpha*(np.eye(n)-np.ones((n,n))/n)+(beta-alpha)*np.outer(u,u)
    eig=np.linalg.eigvalsh(L)[1:]
    assert np.min(-L[np.triu_indices(n,1)])>=0 and abs(sum(f(eig))-F)<1e-9*max(F,1)
    # randomized full independent positive spectra / optimization as control
    best=1e100
    for k in range(5):
        x=rng.lognormal(0,2,m);x*=m/x.sum()
        res=opt.minimize(lambda x:sum(f(x)),x,jac=lambda x:-1/x**2+r/(2*np.sqrt(x)),method='SLSQP',
            bounds=[(1e-9,m)]*m,constraints={'type':'eq','fun':lambda x:x.sum()-m,'jac':lambda x:np.ones(m)},options={'maxiter':250,'ftol':1e-10})
        if res.success:best=min(best,res.fun)
    assert best>=F-1e-7,(n,r,best,F)
    return {'n':n,'b_over_a':r,'alpha':float(alpha),'beta':float(beta),'optimal_energy':float(F),'uniform_energy':float(dist(1)),'representative_min_pair_conductance':float(np.min(-L[np.triu_indices(n,1)])),'random_spectral_optimizer_best':float(best),'candidate_minima':len(cand)}
def threshold(n):
    m=n-1
    def ratio(a):
        b=m-(m-1)*a
        return 2*(1/a+(m-1)/b)/(1/(1+np.sqrt(a))**2+(m-1)/(1+np.sqrt(b))**2)
    rr=opt.minimize_scalar(ratio,bounds=(1e-8,1),method='bounded',options={'xatol':1e-14})
    a=rr.x;b=m-(m-1)*a;r=rr.fun
    assert 2<r<8 and a<1
    return {'n':n,'threshold':float(r),'alpha_at_coexistence':float(a),'beta_at_coexistence':float(b),'uniform_local_stability_limit':8}
def compare_regular():
    # Use 6-neighbor torus and random 6-regular graph from sample simple pairings.
    out=[]
    for n in [4,5,6,8]:
        N=n**3;coords=np.indices((n,n,n)).reshape(3,-1).T
        kval=2*np.pi*coords/n
        eig=6-2*np.cos(kval).sum(1);eig=eig[eig>1e-9]
        base=float(np.sum(1/eig)/N)
        # A graph built as union of 3 disjoint Hamiltonian cycles is simple 6-regular.
        C=None
        for sample in range(100):
            edges=set()
            for k in range(3):
                found=False
                for t in range(1000):
                    r=rng.permutation(N); ee={tuple(sorted((r[i],r[(i+1)%N]))) for i in range(N)}
                    if not edges&ee: edges|=ee;found=True;break
                if not found:break
            if len(edges)==3*N:C=edges;break
        if C is None:continue
        L=6*np.eye(N)
        for i,j in C:L[i,j]=L[j,i]=-1
        e=np.linalg.eigvalsh(L)[1:];rand=float(np.sum(1/e)/N)
        out.append({'n_side':n,'N':N,'torus_current_per_site':base,'nonlocal_regular_current_per_site':rand,'torus_gap':float(eig.min()),'nonlocal_regular_gap':float(e.min()),'torus_current_excess_ratio':float(base/rand),'same_edge_budget':3*N})
    return out
def dynamic(V,kind):
    n=len(V);e,D=graph(n);Q=la.helmert(n).T;A=Q.T@D
    dif=D.T@V;d2=np.sum(dif*dif,axis=1);w=(abs(d2-d2.max())<1e-10).astype(float);W=w.sum()
    b=A@(w[:,None]*dif)
    def data(y):
        c=W*ss.softmax(y)
        v=np.linalg.solve((A*c)@A.T,b)
        score=np.sum((A.T@v)**2,axis=1);F=np.sum(b*v)
        return c,score,F
    def flow(t,y):
        c,s,F=data(y);return s-np.dot(c,s)/W
    times=[0,1,2,5,10,20,50,100]
    sol=ode.solve_ivp(flow,(0,100),np.zeros(len(e)),t_eval=times,rtol=1e-9,atol=1e-10,max_step=.2)
    out=[]
    for t,y in zip(sol.t,sol.y.T):
        c,s,F=data(y);out.append({'time':float(t),'energy':float(F),'off_diameter_conductance':float(c[w==0].sum()),'budget_residual':float(abs(c.sum()-W)),'energy_dissipation':float(np.dot(c,(s-np.dot(c,s)/W)**2))})
    assert sol.success and max(np.diff([z['energy'] for z in out]))<1e-9 and out[-1]['off_diameter_conductance']<out[0]['off_diameter_conductance']*.01
    return {'kind':kind,'samples':out,'active_weight_error':float(np.max(abs(data(sol.y[:,-1])[0]-w)))}
def main():
    results=[factory(wheels(m),'rank3_odd_wheel') for m in [3,5,7,9,11]]
    results += [factory(ring(m),'rank2_odd_polygon') for m in [5,7,9]]
    results += [factory(lenz(m,n),'rank4_two_orthogonal_short_arcs') for m,n in [(3,3),(3,5),(4,4),(6,6)]]
    q=[quantum(n,r) for n in [5,9,17] for r in [.1,1,4,8,12,20,50,100]]
    c=compare_regular()
    out={'voltage_diameter_certificates':results,'vacuum_plus_current_spectral_cases':q,'six_regular_equal_budget_controls':c,'vacuum_first_order_thresholds':[threshold(n) for n in [4,5,9,17,33,65,129,257,1025,4097,65537]],'dynamic_conductance_flow':[dynamic(wheels(5),'rank3_wheel_6'),dynamic(wheels(9),'rank3_wheel_10'),dynamic(ring(7),'rank2_polygon_7'),dynamic(lenz(3,3),'rank4_two_arcs_6')]}
    (P/'gravity.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',len(results),len(q),len(c))
if __name__=='__main__':main()
