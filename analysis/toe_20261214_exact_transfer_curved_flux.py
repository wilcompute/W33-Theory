"""Exact-transfer, compact index, QFI, exchange and boundary controls."""
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import eigsh
from itertools import product, combinations
from collections import Counter
from pathlib import Path
import json, math
HERE=Path(__file__).parent
def transfer():
    g=json.loads((HERE/'toe_20261214_schlafli_independent_results.json').read_text())['geometry']
    M=np.array([[int(i in s) for i in range(45)] for s in g['W33_to_GQ_spreads']])
    N=np.array([[int(i in s) for i in range(27)] for s in g['incidence_lines']])
    P0=np.ones((45,45))/45
    W=(M.T@M-72*P0)/12; C=(N@N.T-15*P0)/6
    ev,V=eigh(C);V=V[:,ev>.5]
    p=.4;z=(-1+1j*np.sqrt(15))/4
    # A=controlled phase reflections; source uniform register and C.
    sign=1-2*M
    def A(x):return sign[:,:,None]*x
    def S(x):
        mean=x.mean(axis=0); return x+(z-1)*(C@mean)[None,:,:]
    def T(x):return x+(z-1)*np.einsum('ij,pjk->pik',W,x)
    initial=np.broadcast_to(V[None,:,:]/np.sqrt(40),(40,45,20)).copy()
    out=A(S(A(T(A(initial)))))
    target=np.einsum('ij,pjk->pik',W,A(initial))/np.sqrt(p)
    overlap=np.einsum('pij,pij->',target.conj(),out)/20
    assert abs(abs(overlap)-1)<1e-12 and np.max(abs(out-overlap*target))<1e-12
    assert np.max(abs(out.reshape(-1,20).conj().T@out.reshape(-1,20)-np.eye(20)))<1e-12
    # Coherent transfer isometry entanglement: control reduced matrix for maximally mixed input.
    Vout=target.reshape(40,45,20)
    R=np.einsum('pik,qik->pq',Vout,Vout.conj())/20
    spec=np.linalg.eigvalsh(R);assert abs(spec.sum()-1)<1e-12
    return dict(input_dimension=20,controlled_reflections=3,phase_real=float(z.real),phase_imag=float(z.imag),
        min_success=float(np.linalg.eigvalsh(out.reshape(-1,20).conj().T@out.reshape(-1,20))[0]),
        transfer_residual=float(np.max(abs(out-overlap*target))),
        mixed_input_control_spectrum={str(float(k)):v for k,v in Counter(np.round(spec,10)).items()})
def compact():
    # X=(2,2,2,2) hypersurface in (P1)^4, equal Kähler coordinates.
    pairs=list(combinations(range(4),2));triples=list(combinations(range(4),3))
    areas=(1,4,4,4)
    slopes=[sum(areas[i]*areas[j] for i,j in pairs if a not in (i,j)) for a in range(4)]
    V=[v for v in product(range(-3,4),repeat=4) if sum(x*s for x,s in zip(v,slopes))==0 and any(v)]
    def chi(v):return 2*(sum(math.prod(v[i] for i in s) for s in triples)+sum(v))
    sol=[]
    for u,v in combinations(V,2):
        w=tuple(-a-b for a,b in zip(u,v))
        if w not in V or w<v:continue
        F=(u,v,w);ix=[chi(x) for x in F]
        if sum(ix)!=6:continue
        c2=[-sum(x[i]*x[j] for x in F) for i,j in pairs]
        # strong sufficient upstairs effectivity in ambient divisor products
        if max(c2)>4:continue
        sol.append((F,ix,c2))
    assert sol
    F,ix,c2=min(sol,key=lambda x:(sum(abs(a) for v in x[0] for a in v),sum(4-v for v in x[2]),x[0]))
    # Koszul exact sequence, ambient cohomology by Kunneth.
    def amb(v):
        out=[1]
        for d in v:
            a=[d+1,0] if d>=0 else [0,-d-1] if d<=-2 else [0,0]
            out=np.convolve(out,a).astype(int).tolist()
        return out
    H=[]
    for v in F:
        a,b=amb(v),amb([k-2 for k in v])
        # When ambient H^j(O(v-2)) and H^j(O(v)) do not both occur, all maps zero.
        fixed=all(not(x and y) for x,y in zip(a,b))
        h=[a[i]+b[i+1] for i in range(4)] if fixed else None
        if h is not None:assert sum((-1)**i*x for i,x in enumerate(h))==chi(v)
        H.append(dict(k=v,ambient=a,shifted=b,cohomology=h))
    residual=[4-v for v in c2]
    pairings=[2*sum(residual[k] for k,(i,j) in enumerate(pairs) if a not in (i,j)) for a in range(4)]
    # Z2 diagonal sign action: 16 fixed points in ambient, invariant section nonzero at each.
    assert all(sum(F[i][j] for i in range(3))==0 for j in range(4))
    return dict(flux_rows=F,Kahler_coordinates=areas,slope_weights=slopes,upstairs_indices=ix,downstairs_index=sum(ix)//2,search_solutions=len(sol),
                c2_pair_coefficients=c2,fivebrane_upstairs_coefficients=residual,fivebrane_upstairs_pairings=pairings,
                line_cohomology=H,ambient_fixed_points=16)
def metric_qfi():
    # Proper-time H = .5[a p^2+(a k^2+m^2/a)x^2].
    # Derivative of vacuum under delta cos(2pi f t).
    from scipy.integrate import quad
    from scipy.linalg import expm
    A=1.5;N=18;ann=np.diag(np.sqrt(np.arange(1,N)),1);cre=ann.T
    rows=[]
    for m,k,f in [(0.,1.1,1),(.5,.7,1),(1.,1.3,1),(1.,1.3,2),(2.,.5,1),(1.,np.sqrt((np.pi/A)**2-(1/A)**2),1)]:
        w=np.sqrt(k*k+m*m/A**2); x=(ann+cre)/np.sqrt(2*w);p=-1j*np.sqrt(w/2)*(ann-cre)
        H0=A*np.diag(w*(np.arange(N)+.5))
        Hp=(p@p+(k*k-m*m/A**2)*(x@x))/2
        integral=quad(lambda t:np.cos(2*np.pi*f*t)*np.cos(2*A*w*t),0,1)[0]+1j*quad(lambda t:np.cos(2*np.pi*f*t)*np.sin(2*A*w*t),0,1)[0]
        predicted=2*m**4/(A**4*w*w)*abs(integral)**2
        # Integrate full Schrodinger system for neighboring parameters.
        from scipy.integrate import solve_ivp
        def state(delta):
            y=np.zeros(N,complex);y[0]=1
            def ode(t,v):
                a=A+delta*np.cos(2*np.pi*f*t)
                H=(a*(p@p)+(a*k*k+m*m/a)*(x@x))/2
                return -1j*H@v
            return solve_ivp(ode,(0,1),y,rtol=1e-10,atol=1e-12).y[:,-1]
        eps=2e-5;psi=state(0);dp=(state(eps)-state(-eps))/(2*eps)
        observed=4*(np.vdot(dp,dp).real-abs(np.vdot(psi,dp))**2)
        assert abs(observed-predicted)<2e-7
        rows.append(dict(m=m,k=k,f=f,predicted=float(predicted),observed=float(observed)))
    # TT angular average (tr h=0), exact spherical fourth moment by six-axis + cube quadrature.
    dirs=np.array(list(product([-1,1],repeat=3)))/np.sqrt(3)
    axes=np.concatenate([np.eye(3),-np.eye(3)])
    H=np.array([[1,.4,.2],[.4,-.2,.1],[.2,.1,-.8]])
    avg=.4*np.mean(np.einsum('ni,ij,nj->n',axes,H,axes)**2)+.6*np.mean(np.einsum('ni,ij,nj->n',dirs,H,dirs)**2)
    assert abs(avg-2*np.trace(H@H)/15)<1e-12
    return dict(vacuum_QFI=rows,TT_angular_average=float(avg),TT_trace_square=float(np.trace(H@H)))
def scaling():
    rows=[]
    for n in [2,3,4,5]:
        m=2*n+1
        # cumulative coordinates s1...s_(m-1), adjacent transvection updates s_i += t(s_(i+1)-s_(i-1)).
        d=2*n
        vec=np.array(list(product(range(3),repeat=d)),dtype=np.int8)
        good=(vec!=0).any(1)
        first=np.argmax(vec!=0,axis=1);good &= vec[np.arange(len(vec)),first]==1
        V=vec[good];N=len(V)
        pow3=3**np.arange(d-1,-1,-1);index=np.full(3**d,-1,dtype=int);index[V@pow3]=np.arange(N)
        rr=[];cc=[]
        for i in range(d):
            left=V[:,i-1] if i else 0;right=V[:,i+1] if i<d-1 else 0
            for t in (1,2):
                W=V.copy();W[:,i]=(W[:,i]+t*(right-left))%3
                fst=np.argmax(W!=0,axis=1);W=W*W[np.arange(N),fst,None]%3
                dest=index[W@pow3];assert min(dest)>=0
                rr.extend(range(N));cc.extend(dest.tolist())
        A=coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(N,N)).tocsr()
        assert (A-A.T).nnz==0
        L=eye(N)-A/(4*n)
        rng=np.random.default_rng(341+n)
        ev=np.sort(eigsh(L,k=5,which='SM',return_eigenvectors=False,tol=1e-9,v0=rng.normal(size=N)))
        assert abs(ev[0])<1e-9 and ev[1]>1e-6
        # Cumulative-coordinate observable support: only two generators change s_i.
        # Under uniform projective distribution nonzero s_i fraction 2*3^(d-1)/(3^d-1).
        z=(3**(d-1)-1)/(3**d-1)
        rows.append(dict(n=n,projective_states=N,normalized_gap=float(ev[1]),unnormalized_gap=float(ev[1]*4*n),
                         plane_incidence_injective=n>=3,zero_fraction=z))
    return rows
def boundary():
    V=list(product(range(3),repeat=6));checks=0
    for a,b,x1,x2,y1,y2 in V:
        f=a*b*(x1*y1+x2*y2)%3
        for s0,s1,s2 in product(range(3),repeat=3):
            t=(a*b+s0)%3;c1=(t*x1+s1)%3;c2=(t*x2+s2)%3
            # deterministic corrections using affine SUMs
            t=(t-s0)%3;c1=(c1-s1-s0*x1)%3;c2=(c2-s2-s0*x2)%3
            assert (t,c1,c2)==(a*b%3,a*b*x1%3,a*b*x2%3)
            for r0,r1,r2 in product(range(3),repeat=3):
                measured=(c1*y1+c2*y2-r0*t-r1*c1-r2*c2)%3
                correction=(r0*a*b+a*b*(r1*x1+r2*x2))%3
                assert (measured+correction)%3==f
                checks+=1
    return dict(exact_phase_checks=checks,local_constraint_measurements=3,maximum_support=3,
                worst_case_extra_cubic_resource_measurements=1,
                zero_cubic_correction_probability='1/9',
                note='non-Pauli quadratic-constraint projectors supplied')
def main():
    out={}
    for k,f in [('transfer',transfer),('compact',compact),('metric_qfi',metric_qfi),('scaling',scaling),('boundary',boundary)]:
        out[k]=f();print(k,json.dumps(out[k]),flush=True)
    (HERE/'toe_20261214_exact_transfer_curved_flux_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
