"""Reciprocal fields discriminate stroboscopic Klein charts; causal lift obstruction."""
import json
from collections import Counter, deque
from itertools import combinations,product,permutations
from fractions import Fraction
import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh

def chart():
    # Same 4x4 split affine chart as the previous 35 Klein parent charts.
    coords=list(product(range(4),repeat=2))
    A=np.array([[int(a!=c and b!=d)for c,d in coords]for a,b in coords])
    d=np.array([1 if a<2 else -1 for a,b in coords]);D=np.diag(d)
    S=np.ones((16,16),int)-np.eye(16,dtype=int)-2*A
    E=(np.ones((16,16),int)-np.eye(16,dtype=int)-D@S@D)//2
    assert np.all(np.diag(E)==0) and set(np.unique(E))=={0,1}
    Ap=D@E@D;O=np.ones((16,16),int)
    assert np.array_equal(2*(Ap-A),np.outer(d,d)-O)
    assert np.array_equal(A@Ap,Ap@A)
    assert np.array_equal(A@d,-3*d) and np.array_equal(Ap@d,5*d)
    assert np.array_equal(A@np.ones(16),9*np.ones(16)) and np.array_equal(Ap@np.ones(16),np.ones(16))
    tau=np.pi/4
    assert np.max(abs(expm(-1j*tau*A)-D@expm(-1j*tau*E)@D))<1e-13
    # Full 32D geometry qubit and matter, transport D.
    X=np.array([[0,1],[1,0]])
    rows=[]
    u=np.ones(16)/4;v=d/4;x=np.eye(16)[0]
    w=x-u*(u@x)-v*(v@x);w/=np.linalg.norm(w)
    for g in [.1,.3,1,2]:
        H=np.block([[A,g*D],[g*D,E]])
        U=expm(-1j*tau*H)
        hidden=g*g/(16+g*g)*np.sin(tau*np.sqrt(16+g*g))**2
        regular=np.sin(tau*g)**2
        ps=[]
        for m,p in [(u,hidden),(v,hidden),(w,regular),(x,hidden/8+7*regular/8)]:
            psi=U@np.r_[m,np.zeros(16)]
            pactual=np.vdot(psi[16:],psi[16:]).real
            assert abs(pactual-p)<2e-13
            ps.append(float(pactual))
        init=np.r_[(u+w)/np.sqrt(2),np.zeros(16)]
        psi=U@init
        # same phase reference before tracing out: transformed chart branch
        psi=np.r_[psi[:16],D@psi[16:]].reshape(2,16)
        rho=psi@psi.conj().T;lin=1-np.trace(rho@rho).real
        assert lin>=-1e-13
        rows.append(dict(coupling=g,nominal_tick=tau,hidden_mode_chart_flip=hidden,other_mode_chart_flip=regular,localized_chart_flip=ps[-1],relative_chart_matter_linear_entropy=lin))
    # Exact canonical fermion partition preference for fixed filling from
    # commuting common-frame Hamiltonians and the 2 exceptional levels.
    def factors(energies,beta):
        p=np.array([1.])
        for e in energies:p=np.convolve(p,[1,np.exp(-beta*e)])
        return p
    ea=[-9]+[-1]*9+[3]*6;ee=[-5]+[-1]*10+[3]*5
    thermo=[]
    for beta in [.1,.3,1.]:
        Za=factors(ea,beta);Ze=factors(ee,beta)
        delta=np.log(Za/Ze)/beta # F_e-F_s
        assert np.all(delta[1:-1]>0)
        thermo.append(dict(beta=beta,elliptic_minus_split_free_energy=delta.tolist()))
    return A,E,dict(adjacency_degrees=[int(A[0].sum()),int(E[0].sum())],hidden_rank=int(np.linalg.matrix_rank(Ap-A)),exceptional_eigenvalues=[[9,-3],[1,5]],rabi=rows,fermionic_free_energy=thermo)

def cycle_basis(A):
    n=len(A);edges=[(a,b)for a,b in combinations(range(n),2)if A[a,b]]
    B=np.zeros((n,len(edges)),int)
    for i,(u,v)in enumerate(edges):B[u,i]=1;B[v,i]=-1
    seen={0};queue=deque([0]);tree=[];parent={0:None}
    while queue:
        u=queue.popleft()
        for v in np.flatnonzero(A[u]):
            v=int(v)
            if v not in seen:seen.add(v);queue.append(v);parent[v]=u;tree.append(tuple(sorted((u,v))))
    assert len(seen)==n
    def rootpath(x):
        z=np.zeros(len(edges),int)
        while parent[x] is not None:
            u=parent[x];e=tuple(sorted((u,x)));z[edges.index(e)]+=1 if u<x else -1;x=u
        return z
    paths=[rootpath(x)for x in range(n)]
    cols=[]
    for i,(u,v) in enumerate(edges):
        if (u,v) not in tree:
            e=np.eye(len(edges),dtype=int)[i];cols.append(e+paths[u]-paths[v])
    C=np.stack(cols,axis=1);assert np.all(B@C==0)
    return B,C,paths

def resistance(A,E):
    out=[]
    for name,g,pairs in [('split',A,{'edge':Fraction(5,24),'nonedge':Fraction(11,48)}),('elliptic',E,{'edge':Fraction(3,8),'nonedge':Fraction(7,16)})]:
        D=np.diag(g.sum(1))-g
        Li=np.linalg.pinv(D)
        vals=[]
        for i,j in combinations(range(16),2):
            exact=pairs['edge' if g[i,j] else 'nonedge'];actual=Li[i,i]+Li[j,j]-2*Li[i,j]
            assert abs(float(exact)-actual)<1e-13
            vals.append(float(exact))
        B,C,paths=cycle_basis(g);M=C.T@C;r=len(M)
        # rigorous, coarse sufficient coupling from cutoff trial:
        # E0 <= A_const * sqrt(K/e) * e for a<=pi/2;
        # err <= B_const*e*s/(1-s), s=E0/K <= A_const sqrt(e/K).
        ac=np.pi/2*np.sqrt(np.diag(M)).sum();bc=8*float(np.diag(M).max())/np.pi**2
        # smallest Coulomb energy difference e(3/8-11/48)/2=7e/96
        gap=7/96;need=ac**2*(1+bc/gap)**2
        acondition=(np.pi**2*np.diag(M).max()/4)/(np.pi/2)**4
        out.append(dict(chart=name,resistance={k:str(v)for k,v in pairs.items()},r=r,trace_metric=int(np.trace(M)),metric_largest=float(np.linalg.eigvalsh(M)[-1]),vacuum_bound_constant=ac,twist_bound_constant=bc,sufficient_K_over_e=max(need,acondition)))
    return out

def rotor_test():
    # finite compact U(1) tests: cycles and ladder, actual open flux cutoff.
    graphs=[]
    for L in [3,4,6]:
        A=np.zeros((L,L),int)
        for x in range(L):A[x,(x+1)%L]=A[(x+1)%L,x]=1
        graphs.append((f'C{L}',A,L//2))
    A=np.zeros((6,6),int)
    for i,j in combinations(range(6),2):
        a,b=divmod(i,3);c,d=divmod(j,3)
        if abs(a-c)+abs(b-d)==1:A[i,j]=A[j,i]=1
    graphs.append(('ladder2x3',A,5))
    rows=[]
    for name,A,target in graphs:
        B,C,paths=cycle_basis(A);M=C.T@C;r=len(M);p=paths[target];alpha=np.linalg.solve(M,C.T@p)
        el=p-C@alpha;lower=np.dot(el,el)/2
        c0=np.pi/2*np.sqrt(np.diag(M)).sum();c1=8*float(np.diag(M).max())/np.pi**2
        cut=30 if r==2 else 60
        coords=np.array(list(product(range(-cut,cut+1),repeat=r)));idx={tuple(v):i for i,v in enumerate(coords)}
        nv=len(coords);rr=[];cc=[]
        for i,x in enumerate(coords):
            for j in range(r):
                for s in [-1,1]:
                    y=x.copy();y[j]+=s
                    k=idx.get(tuple(y))
                    if k is not None:rr.append(i);cc.append(k)
        Adj=csr_matrix((np.ones(len(rr)),(rr,cc)),shape=(nv,nv))
        en=np.einsum('ni,ij,nj->n',coords,M,coords)/2
        enq=np.einsum('ni,ij,nj->n',coords+alpha,M,coords+alpha)/2
        for K in [0,1,4,16,64,256,1024]:
            H0=diags(en+K*r)-K*Adj/2;Hq=diags(enq+K*r)-K*Adj/2
            g=np.random.default_rng(41).normal(size=nv);g/=np.linalg.norm(g)
            if K==0:
                x=np.array([en.min()]);y=np.array([enq.min()]);psi=np.eye(1,nv,int(np.argmin(en))).T
            else:
                x,psi=eigsh(H0,k=1,which='SA',v0=g,tol=1e-11)
                y=eigsh(Hq,k=1,which='SA',v0=g,tol=1e-11,return_eigenvectors=False)
            err=float(y[0]-x[0]);assert err>=-1e-8,(name,K,x,y,err,float(np.sum(abs(psi[np.any(abs(coords)==cut,axis=1),0])**2)))
            if K>0:
                s=c0/np.sqrt(K)
                valid=(s<1 and (np.pi**2*np.diag(M).max()/(4*K))**.25<=np.pi/2)
                bound=c1*s/(1-s) if valid else None
                if bound is not None:assert err<bound+1e-8
            else:bound=None
            # verify the ordinary compact sandwich; |p|^2 is shortest path (BFS).
            assert err+lower<=np.dot(p,p)/2+1e-7
            edge=np.any(abs(coords)==cut,axis=1)
            rows.append(dict(graph=name,rank=r,cutoff=cut,K=K,coulomb_energy=lower,source_energy=lower+err,twist_excess=err,rigorous_twist_upper_bound=bound,neutral_boundary_probability=float(np.sum(abs(psi[edge,0])**2))))
    return rows

def loop_counts(A,L):
    # Rooted unoriented simple L-cycles.
    rows=[]
    for root in range(len(A)):
        seen=set()
        def rec(path):
            if len(path)==L:
                if A[path[-1],root]:seen.add(min(tuple(path),tuple([root]+path[:0:-1])))
                return
            for v in np.flatnonzero(A[path[-1]]):
                v=int(v)
                if v not in path:rec(path+[v])
        rec([root]);rows.append(len(seen))
    return rows

def dynamic_ring(A,E):
    assert loop_counts(A,3)==[18]*16 and loop_counts(E,3)==[0]*16 and loop_counts(E,4)==[10]*16
    rows=[]
    for L in [3,4,5,6]:
        N=3*L;Delta=2.;e=1.
        coords=[(x,n)for x in range(L)for n in range(3)]
        # E = n plus oriented prefix string, Gauss = root minus mobile.
        field=np.array([[(n+int(j<x))%3 for j in range(L)]for x,n in coords])
        G=np.eye(L,dtype=int)-np.roll(np.eye(L,dtype=int),1,axis=0)
        for (x,n),f in zip(coords,field):
            q=np.eye(L,dtype=int)[0]-np.eye(L,dtype=int)[x]
            assert np.array_equal((G@f-q)%3,np.zeros(L,dtype=int))
        H0=np.diag([Delta*(x!=0)+e*np.count_nonzero(f)/2 for (x,n),f in zip(coords,field)])
        H1=np.zeros((N,N))
        for x,n in coords:
            z=((x+1)%L,(n+int(x==L-1))%3);i=coords.index((x,n));j=coords.index(z)
            f=field[i].copy();f[x]=(f[x]+1)%3;assert np.array_equal(f,field[j])
            H1[i,j]=H1[j,i]=-1
        P=[i for i,(x,n)in enumerate(coords)if x==0];Q=[i for i in range(N)if i not in P]
        pred=-1/np.prod([Delta+e*x/2 for x in range(1,L)])
        for h in [.1,.05,.025]:
            H=H0+h*H1
            heff=H[np.ix_(P,P)]-H[np.ix_(P,Q)]@np.linalg.solve(H[np.ix_(Q,Q)],H[np.ix_(Q,P)])
            val=float(heff[1,0]/h**L)
            assert abs(val-pred)/abs(pred)<.03
            # actual flux creation amplitude: starting coincident charges and zero flux
            # H^m[j,0] vanishes at m<L, first matrix element exactly (-h)^L.
            Hpow=np.eye(N)
            for m in range(1,L+1):
                Hpow=Hpow@H
                if m<L:assert Hpow[P[1],P[0]]==0
            assert abs(Hpow[P[1],P[0]]-(-h)**L)<1e-13
            state=expm(-1j*.8*H)[:,0]
            rows.append(dict(cycle_length=L,h=h,leading_effective_coefficient=pred,exact_resolvent_coefficient=val,relative_error=abs(val-pred)/abs(pred),root_flux_plus_probability=float(abs(state[P[1]])**2)))
    return dict(split_root_shortest_cycles=18,elliptic_root_shortest_cycles=10,split_first_flux_order=3,elliptic_first_flux_order=4,ring_controls=rows)

def rankmod(A,p):
    A=np.array(A,int)%p;r=0
    for j in range(A.shape[1]):
        ids=np.flatnonzero(A[r:,j])
        if len(ids):
            i=r+ids[0];A[[i,r]]=A[[r,i]]
            A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
            for k in range(len(A)):
                if k!=r:A[k]=(A[k]-A[k,j]*A[r])%p
            r+=1
            if r==len(A):break
    return r

def causal():
    # The Clebsch chart's five directions in standard (Z2)^4
    g=np.c_[np.eye(4,dtype=int),np.ones(4,dtype=int)]
    assert all(np.linalg.det(g[:,i])!=0 for i in combinations(range(5),4))
    # Concrete triangular-bipyramid lift with integer lattice coordinates.
    # Euclidean basis has first two equal lengths, dot product -1/2, third perpendicular.
    V=np.array([[1,0,-1,0,0],[0,1,-1,0,0],[0,0,0,1,-1]])
    T=np.vstack([np.ones(5,dtype=int),V])
    ns=sp.Matrix(T).nullspace();assert len(ns)==1
    z=ns[0];z=np.array(z*sp.ilcm(*[a.q for a in z]),int).ravel()
    z//=np.gcd.reduce(abs(z));assert np.array_equal(T@z,np.zeros(4,dtype=int))
    assert np.any(g@z%2)
    # histories positive/negative parts: equal length & position, differing chart.
    p=np.maximum(z,0);q=np.maximum(-z,0)
    assert np.array_equal(T@p,T@q)
    Eu=np.array([[1.,-.5,0],[0,np.sqrt(3)/2,0],[0,0,1]])@V
    assert np.allclose(np.linalg.norm(Eu,axis=0),1) and np.allclose(Eu.sum(1),0)
    w=np.array([2/9]*3+[1/6]*2)
    assert np.allclose(Eu@w,np.zeros(3)) and np.allclose((Eu*w)@Eu.T,np.eye(3)/3)
    un=Eu@Eu.T/5
    # modulo internal labels one added binary memory coordinate restores this lift.
    hidden=(z%2).tolist()
    # For all possible chart permutations verify parity-kernel independent of selected basis.
    assert len(set(tuple(g[:,list(p0)]@z%2)for p0 in permutations(range(5))))==10 # 2-of-5 label
    # Exact recovery from the shared spacetime coordinate and one internal bit.
    by={}
    for h in product(range(6),repeat=5):
        h=np.array(h,dtype=int); t,x,y,z1=T@h;b=h[3]%2
        r3=(t-x-y-z1)%2;r5=(b-z1)%2
        r=np.array([x+r3,y+r3,r3,b,r5])%2
        cl=tuple(g@h%2);assert tuple(g@r%2)==cl
        by.setdefault(tuple(T@h),set()).add(cl)
    assert max(map(len,by.values()))==2
    # All null directions span the event group but cannot be in an affine
    # hyperplane of constant time increment 1.
    primechecks=[]
    for prime in [2,3,5,7,11]:
        Z=np.array([x for x in product(range(prime),repeat=4)if any(x)],int)
        nr=next((i for i in range(1,prime)if pow(i,(prime-1)//2,prime)==prime-1),None)
        for typ in ['split','elliptic']:
            if typ=='split':N=Z[:,0]*Z[:,1]+Z[:,2]*Z[:,3]
            elif prime==2:N=Z[:,0]*Z[:,1]+Z[:,2]**2+Z[:,2]*Z[:,3]+Z[:,3]**2
            else:N=Z[:,0]*Z[:,1]+Z[:,2]**2-nr*Z[:,3]**2
            Dirs=Z[N%prime==0]
            a=rankmod(Dirs,prime);b=rankmod(np.c_[Dirs,np.ones(len(Dirs),int)],prime)
            assert (a,b)==(4,5)
            primechecks.append(dict(prime=prime,type=typ,directions=len(Dirs),time_functional_ranks=[a,b]))
    return dict(no_time_functional_prime_checks=primechecks,histories_checked=6**5,distinct_spacetime_records=len(by),two_label_records=sum(len(x)==2 for x in by.values()),lift_step_matrix=T.tolist(),primitive_kernel=z.tolist(),two_histories=[p.tolist(),q.tolist()],shared_spacetime_coord=(T@p).tolist(),different_chart_label=(g@z%2).tolist(),unweighted_covariance=un.tolist(),isotropic_weighted_covariance=((Eu*w)@Eu.T).tolist(),weights=w.tolist(),hidden_parity_pattern=hidden)

def main():
    A,E,a=chart();out=dict(chart=a,compact_coulomb_bound=resistance(A,E),rotor_controls=rotor_test(),matter_induced_flux=dynamic_ring(A,E),causal_lift=causal())
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
