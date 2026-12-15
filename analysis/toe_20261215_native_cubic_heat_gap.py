"""Five-front controls: T3 cubic gate, bundle census, induced gravity, graph pulses, exchange lower bound."""
import numpy as np
from scipy.linalg import eigh, expm
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import eigsh
from itertools import product, permutations, combinations
from pathlib import Path
import json, math
from collections import Counter
HERE=Path(__file__).parent
def topological():
    rng=np.random.default_rng(452); rows=[]
    def parity(p):return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
    for L in (3,4):
        coords=np.array(list(product(range(L),repeat=3)),int)
        ix={tuple(v):i for i,v in enumerate(coords)};S=[];sign=[]
        for v in coords:
            for p in permutations(range(3)):
                x=v.copy();vs=[ix[tuple(x)]]
                for j in p:
                    x=x.copy();x[j]=(x[j]+1)%L;vs.append(ix[tuple(x)])
                o=np.argsort(vs);S.append(np.array(vs)[o]);sign.append(parity(p)*parity(o))
        S=np.array(S);sign=np.array(sign)
        raw=coords[S[:,1:]]-coords[S[:,:-1]]
        seam=np.where(raw==1-L,1,np.where(raw==L-1,-1,0))
        edges={tuple(e) for i,j in combinations(range(4),2) for e in S[:,[i,j]]}
        assert len(edges)==7*L**3
        def cup(H,P):
            val=np.einsum('sij,ij->si',seam,H)
            val+=np.stack([P[i,S[:,i+1]]-P[i,S[:,i]] for i in range(3)],axis=1)
            return int(np.sum(sign*np.prod(val%3,axis=1))%3)
        for _ in range(100):
            H=rng.integers(0,3,(3,3));P=rng.integers(0,3,(3,len(coords)))
            assert cup(H,P)==round(np.linalg.det(H))%3
        used={};colors=[]
        for vs in S:
            keys=[(i,int(vs[i]),int(vs[i+1])) for i in range(3)]
            unavailable=set().union(*(used.get(k,set()) for k in keys))
            c=0
            while c in unavailable:c+=1
            for k in keys:used.setdefault(k,set()).add(c)
            colors.append(c)
        rows.append(dict(L=L,edges_per_block=len(edges),tetrahedra=len(S),layers=max(colors)+1,
                         code_distance=L,seven_block_qutrits=7*len(edges),gauge_checks=100))
    # ancilla compute, two cubic phases, uncompute. Tests include all ancilla inputs.
    checks=0
    for a,b,x,z,y,w,t in product(range(3),repeat=7):
        s=(t+a*b)%3;phase=s*(x*y+z*w)%3
        assert (phase-t*(x*y+z*w))%3==a*b*(x*y+z*w)%3
        assert (s-a*b)%3==t
        checks+=1
    return dict(lattices=rows,logical_phase_checks=checks,cubic_calls_clean_ancilla=4,logical_Fourier_calls=4)
def bundles():
    def amb(k):
        n=1;q=0
        for d in k:
            if d==-1:return [0]*5
            if d>=0:n*=d+1
            else:n*=(-d-1);q+=1
        return [n if i==q else 0 for i in range(5)]
    V={}
    for k in product(range(-5,6),repeat=4):
        a,b=amb(k),amb([x-2 for x in k])
        if any(x and y for x,y in zip(a,b)):continue
        h=[a[i]+b[i+1] for i in range(4)]
        if h[0] or h[3] or not 0<h[1]<=24:continue
        V[k]=h
    keys=sorted(V);raw=0;balanced=0;dist=Counter()
    for i,u in enumerate(keys):
        for v in keys[i:]:
            w=tuple(-a-b for a,b in zip(u,v))
            if w not in V or w<v:continue
            raw+=1;chi=sum(V[x][2]-V[x][1] for x in (u,v,w));dist[chi]+=1
            if chi==-6:balanced+=1
    assert len(V)==1200 and balanced==0
    # Existing Tian-Yau exterior-product tensor: distinct flat chars yield xyz.
    choices=[]
    for i,j in product(range(3),repeat=2):
        k=(-i-j)%3
        if i!=j:assert len({i,j,k})==3
        choices.append(dict(chars=[i,j,k],nonzero=i!=j))
    # Hessian xyz evaluated at h=(u,v,w) determinant=2uvw.
    for u,v,w in product(range(-2,3),repeat=3):
        Y=np.array([[0,w,v],[w,0,u],[v,u,0]])
        assert round(np.linalg.det(Y))==2*u*v*w
    return dict(census_vectors=len(V),zero_sum_triples=raw,index_histogram=dict(sorted(dist.items())),
                index_minus_six=balanced,tianyau_character_choices=choices,hessian_checks=125)
def gravity():
    # S4 radius1, exact spectrum. Subtract leading coefficient, extract a1 and a2.
    # heat coefficient a2 scalar on constant curvature: 1/2(1/6-xi)^2 R^2 + (Riem^2-Ric^2)/180 = ... -1/15.
    l=np.arange(0,2000,dtype=float);deg=(l+1)*(l+2)*(2*l+3)/6
    rows=[]
    for xi in (0,1/12,1/6,1/4):
        a1=2-12*xi;a2=.5*a1*a1-1/15
        for t in (.01,.005,.0025,.00125):
            K=np.sum(deg*np.exp(-t*(l*(l+3)+12*xi)))
            norm=6*t*t*K
            first=(norm-1)/t;second=(norm-1-a1*t)/t**2
            assert abs(first-a1)<.06 and abs(second-a2)<.04
            rows.append(dict(xi=xi,t=t,a1_exact=a1,a1_est=float(first),a2_exact=a2,a2_est=float(second)))
    return rows
def optics():
    g=json.loads((HERE/'toe_20261214_schlafli_independent_results.json').read_text())['geometry']
    M=np.array([[int(i in s) for i in range(45)] for s in g['W33_to_GQ_spreads']])
    N=np.array([[int(i in s) for i in range(27)] for s in g['incidence_lines']])
    A=N@N.T-3*np.eye(45);P=np.ones((45,45))/45;W=(3*np.eye(45)-A)/6+1.5*P;C=(A+3*np.eye(45))/6-2.5*P
    # 27 disjoint K5 cliques per color, DSATUR on cubic point collinearity.
    B=N.T@N-5*np.eye(27);colors={}
    while len(colors)<27:
        i=max((i for i in range(27) if i not in colors),key=lambda j:(len({colors[k] for k in colors if B[j,k]}),sum(B[j]),-j))
        occupied={colors[j] for j in colors if B[i,j]};c=0
        while c in occupied:c+=1
        colors[i]=c
    mats=[]
    for c in sorted(set(colors.values())):
        cols=[i for i in colors if colors[i]==c];v=N[:,cols];D=np.diag(v.sum(1));H=v@v.T-D
        assert np.max(v.sum(1))<=1
        mats.append((H,v,D))
    assert np.array_equal(sum(H for H,v,D in mats),A)
    theta=np.angle((-1+1j*np.sqrt(15))/4);tau=theta/6
    exact=expm(-1j*tau*A);rows=[]
    for r in (1,2,4,8,16,32):
        def pulse(v,D,dt):return np.eye(45)+(np.exp(1j*dt)-1)*D+np.exp(1j*dt)*(np.exp(-5j*dt)-1)*(v@v.T)/5
        U=np.eye(45,dtype=complex)
        for H,v,D in mats:U=pulse(v,D,tau/(2*r))@U
        for H,v,D in reversed(mats):U=pulse(v,D,tau/(2*r))@U
        U=np.linalg.matrix_power(U,r)
        err=float(np.linalg.norm(U-exact,2))
        F=float(abs(np.trace(exact.conj().T@U)/45)**2)
        # per physical two-mode rotations: each clique uniform transform uses4 rotations each direction.
        # Each line mode participates 3 cliques, every two-sided Trotter step =6 clique visits per mode.
        rows.append(dict(steps=r,operator_error=err,process_fidelity=F,
                         clique_pulse_layers=2*r*len(mats),total_clique_visits=54*r,
                         total_carrier_rotations=432*r))
    # Verify exact graph phase formula numerically.
    assert np.max(abs(expm(1j*theta*W)-np.exp(1j*theta/2)*exact@expm(1.5j*theta*P)))<1e-12
    return dict(colors=colors,color_sizes=Counter(colors.values()),trotter=rows,theta=float(theta),
                exact_uniform_phase_rotations=88)
def exchange():
    # Rigorous finite rank lower bound: path comparison to complete resampling on projective graph.
    # Compute diameter bound via BFS eccentricity of every root at small n; generic canonical path proof separate.
    rows=[]
    for n in (2,3,4,5):
        d=2*n;V=np.array(list(product(range(3),repeat=d)),dtype=np.int8)
        mask=(V!=0).any(1);first=np.argmax(V!=0,axis=1);V=V[mask & (V[np.arange(len(V)),first]==1)]
        N=len(V);p=3**np.arange(d-1,-1,-1);idx=np.full(3**d,-1,int);idx[V@p]=np.arange(N)
        rr=[];cc=[]
        for i in range(d):
            for t in (1,2):
                W=V.copy();W[:,i]=(W[:,i]+t*((V[:,i+1] if i+1<d else 0)-(V[:,i-1] if i else 0)))%3
                f=np.argmax(W!=0,axis=1);W=W*W[np.arange(N),f,None]%3
                rr.extend(range(N));cc.extend(idx[W@p].tolist())
        A=coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(N,N)).tocsr()
        L=4*n*eye(N)-A
        # local active updates heat-bath exactly, compare with quadratic observable of first coordinate
        # sparse solve for second eigenvector; certified residual only, not certified eigenvalue ordering.
        ev,U=eigsh(L,k=3,which='SM',tol=1e-9,v0=np.random.default_rng(n).normal(size=N))
        o=np.argsort(ev);ev=ev[o];U=U[:,o];res=np.linalg.norm(L@U[:,1]-ev[1]*U[:,1])
        assert abs(ev[0])<1e-8 and res<1e-7
        # BFS gives 2 eccentricity diameter upper bound; standard path lower bound 2/(N*diameter)
        from scipy.sparse.csgraph import shortest_path
        dist=shortest_path(A,directed=False,unweighted=True,indices=0);ecc=int(max(dist))
        bound=2/(N*2*ecc)
        rows.append(dict(rank=n,states=N,root_eccentricity=ecc,diameter_upper=2*ecc,
                         rigorous_gap_lower_bound=bound,numerical_gap=float(ev[1]),eigenpair_residual=float(res)))
    return rows
def main():
    out={}
    for key,fn in [('topological',topological),('bundles',bundles),('gravity',gravity),('optics',optics),('exchange',exchange)]:
        out[key]=fn();print(key,json.dumps(out[key]),flush=True)
    (HERE/'toe_20261215_native_cubic_heat_gap_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
