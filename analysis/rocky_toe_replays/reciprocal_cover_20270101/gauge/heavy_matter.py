"""Fixed-coupling derivative bounds for local massive scalar + Wilson fermion matter.

All sampled fields are exact plaquette fields of open cubical complexes.
Run directly to reproduce heavy_matter.json (no random physics approximation to theorem).
"""
from pathlib import Path
from itertools import product, combinations
import math, json
import numpy as np
from numpy.polynomial.hermite import hermgauss

HERE=Path(__file__).resolve().parent

def closed_sum(r):
    """sum over even ell >= 4 of ell^3 r^ell (closed-form)."""
    z=r*r
    return 8*z*((1+4*z+z*z)/(1-z)**4-1)

def bound_scalar(k,q,D=4):
    r=2*D*k
    assert 0<=r<1
    return q*q*closed_sum(r)/4

def bound_fermion(k,q,D=4):
    r=4*D*k
    assert 0<=r<1
    return q*q*closed_sum(r)   # four spin components times 2^ell per walk

def bound_theta(mu,q):
    r=math.exp(-mu/2)
    lo=1-2*r/(1-r)
    assert lo>0
    a=2*r/(1-r)**2
    b=2*r*(1+r)/(1-r)**3
    return q*q*(b/lo+(a/lo)**2)

def constants(beta,k_s,q_s,k_f,q_f,mu,q_p):
    cs=bound_scalar(k_s,q_s)
    cf=bound_fermion(k_f,q_f)
    cp=bound_theta(mu,q_p)
    C=cs+cf+cp
    assert C<beta
    K=beta-C
    c1=1/(beta+C); c2=1/K
    delta=5*c2**3/4
    L=max(0,math.sqrt(c1/2)-math.sqrt(delta))**2
    U=(math.sqrt(c2)+math.sqrt(delta))**2
    assert L>0
    alpha=math.sqrt(L/(4*U))
    M=next(m for m in range(2,10000) if 2*(math.sqrt(c2/(1+m*m))+math.sqrt(delta))**2<=L/4)
    rows=[]
    for size in (32,64,128,256,512,1024,2048):
        s=math.sqrt(3)*2*math.sin(math.pi/(2*size)) # all-lowest open modes
        if M*s>2: continue
        rows.append(dict(size=size,s=s,E_min=2*math.asinh(alpha*s/2),E_max=2*math.asinh(M*s/2),
                         weight_lower=L*s/(2*math.sqrt(2)),weight_upper=U*M*s/2))
    return dict(beta=beta,k_s=k_s,q_s=q_s,k_f=k_f,q_f=q_f,mu=mu,q_p=q_p,
                C_scalar=cs,C_fermion=cf,C_theta=cp,C=C,K=K,c1=c1,c2=c2,
                sin_error_cov_upper=delta,sin_at_equal_frequency_lower=L,sin_static_upper=U,
                alpha=alpha,M=M,rows=rows)

# Explicit open cubical coboundaries.
def complex_box(shape):
    D=len(shape); axes=range(D)
    vs=list(product(*map(range,shape))); vid={x:i for i,x in enumerate(vs)}
    es=[(x,a) for x in vs for a in axes if x[a]+1<shape[a]]
    ei={e:i for i,e in enumerate(es)}
    ps=[(x,a,b) for x in vs for a,b in combinations(axes,2) if x[a]+1<shape[a] and x[b]+1<shape[b]]
    def shift(x,a):
        z=list(x);z[a]+=1;return tuple(z)
    d0=np.zeros((len(es),len(vs)))
    for i,(x,a) in enumerate(es):
        d0[i,vid[x]]=-1;d0[i,vid[shift(x,a)]]=1
    d1=np.zeros((len(ps),len(es)))
    for i,(x,a,b) in enumerate(ps):
        for e,sg in (((x,a),1),((shift(x,a),b),1),((shift(x,b),a),-1),((x,b),-1)):
            d1[i,ei[e]]=sg
    assert np.max(abs(d1@d0))==0
    # Deterministic exact-cell ordering and reorthogonalized column basis.
    # Unlike arbitrary SVD singular vectors this fixes the physical quadrature grid.
    basis=[]
    for col in d1.T:
        v=col.copy()
        for _ in range(2):
            for q in basis: v-=q*np.dot(q,v)
        z=np.linalg.norm(v)
        if z>1e-10:basis.append(v/z)
    Q=np.array(basis).T
    rank=len(basis)
    A=np.linalg.lstsq(d1,Q,rcond=1e-12)[0]
    assert np.max(abs(Q.T@Q-np.eye(rank)))<1e-12
    assert np.max(abs(d1@A-Q))<1e-12
    assert rank==len(es)-len(vs)+1
    return vs,vid,es,ps,d0,d1,Q,A

def gamma():
    I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex)
    Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex)
    gs=[np.kron(X,X),np.kron(X,Y),np.kron(X,Z),np.kron(Y,I)]
    for i,a in enumerate(gs):
        for j,b in enumerate(gs): assert np.max(abs(a@b+b@a-2*np.eye(4)*(i==j)))<1e-12
    G=gs[0]@gs[1]@gs[2]@gs[3]
    assert np.max(abs(G@G-np.eye(4)))<1e-12
    return gs,G
GS,G5=gamma()

def matrix_derivatives(box,x,k,q,fermion):
    vs,vid,es,ps,d0,d1,Q,A=box
    a=A@x;R=len(x);s=4 if fermion else 1;n=s*len(vs)
    mat=np.eye(n,dtype=complex)
    first=np.zeros((R,n,n),complex);second=np.zeros((R,R,n,n),complex)
    I=np.eye(s)
    for l,(v,j) in enumerate(es):
        w=list(v);w[j]+=1;w=tuple(w)
        vi=s*vid[v];wi=s*vid[w]
        rows=slice(vi,vi+s);cols=slice(wi,wi+s)
        for sg,row,col in ((1,rows,cols),(-1,cols,rows)):
            sp=I-sg*GS[j] if fermion else I
            B=-k*sp*np.exp(1j*sg*q*a[l])
            coeff=1j*sg*q*A[l]
            mat[row,col]+=B
            first[:,row,col]+=coeff[:,None,None]*B[None,:,:]
            second[:,:,row,col]+=np.outer(coeff,coeff)[:,:,None,None]*B[None,None,:,:]
    sign,logabs=np.linalg.slogdet(mat)
    assert abs(sign-1)<1e-10
    if fermion:
        g=np.kron(np.eye(len(vs)),G5)
        assert np.max(abs(mat.conj().T-g@mat@g))<1e-12
    inv=np.linalg.inv(mat)
    w=inv@first
    h=np.einsum('ab,ijba->ij',inv,second)-np.einsum('iab,jba->ij',w,w)
    gr=np.trace(w,axis1=-2,axis2=-1)
    assert np.max(abs(h.imag))<1e-10 and np.max(abs(gr.imag))<1e-10
    return float(logabs),gr.real,h.real

def theta_data(x,mu,q):
    p=np.arange(1,13)
    weight=2*np.exp(-mu*p*p/2)
    phase=(q*x[:,None])*p
    theta=1+np.cos(phase)@weight
    a=-q*np.sin(phase)@(p*weight)
    b=-q*q*np.cos(phase)@(p*p*weight)
    return theta,a,b

def hessian_tests(config):
    k_s=config['k_s'];k_f=config['k_f'];q_s=config['q_s'];q_f=config['q_f'];beta=config['beta']
    mu=config['mu'];q_p=config['q_p'];rows=[]
    for shape in ((2,2),(3,2),(2,2,2),(2,2,2,2)):
        box=complex_box(shape);Q,A=box[-2:];rank=Q.shape[1]
        n=rank
        for scale in (0.,.5,2.):
            x=scale*np.sin(np.arange(n)*1.37+.4)
            lds,gs,hs=matrix_derivatives(box,x,k_s,q_s,False)
            ldf,gf,hf=matrix_derivatives(box,x,k_f,q_f,True)
            # check evenness of both actions and determinant positivity
            ns,_,_=matrix_derivatives(box,-x,k_s,q_s,False)
            nf,_,_=matrix_derivatives(box,-x,k_f,q_f,True)
            assert abs(ns-lds)<1e-10 and abs(nf-ldf)<1e-10
            th,a,b=theta_data(Q@x,mu,q_p)
            hp=Q.T@((a*a/th**2-b/th)[:,None]*Q)
            h=beta*np.eye(n)+hs-hf+hp
            norm=lambda m: float(max(abs(np.linalg.eigvalsh(m))))
            nh=[norm(hs),norm(hf),norm(hp)]
            assert nh[0]<=config['C_scalar']+1e-10
            assert nh[1]<=config['C_fermion']+1e-10
            assert nh[2]<=config['C_theta']+1e-10
            eh=np.linalg.eigvalsh(h)
            assert eh[0]>=config['K']-1e-10 and eh[-1]<=beta+config['C']+1e-10
            # one directional second derivative from direct log determinants
            u=np.cos(np.arange(n)+.2);u/=np.linalg.norm(u)
            dx=.0002*u
            def V(y):
                z,_,_=matrix_derivatives(box,y,k_s,q_s,False)
                v,_,_=matrix_derivatives(box,y,k_f,q_f,True)
                return beta*np.dot(y,y)/2+z-v-np.log(theta_data(Q@y,mu,q_p)[0]).sum()
            residual=abs((V(x+dx)+V(x-dx)-2*V(x))/.0002**2-u@h@u)
            assert residual<1e-4
            rows.append(dict(shape=shape,field_rank=n,scale=scale,scalar_hessian_norm=nh[0],fermion_hessian_norm=nh[1],
                             theta_hessian_norm=nh[2],full_hessian_min=float(eh[0]),full_hessian_max=float(eh[-1]),
                             independent_fd_residual=float(residual)))
    return rows

def direct_ring_logdet(x,k,q,fermion):
    # one square. Gauge flux all on closing link. Exact deterministic quadrature control.
    vs=4;s=4 if fermion else 1
    mat=np.eye(vs*s,dtype=complex);I=np.eye(s)
    for a,(i,j,axis,sg0) in zip((0.,0.,0.,x),((0,1,0,1),(1,2,1,1),(2,3,0,-1),(3,0,1,-1))):
        for sg,v,w in ((1,i,j),(-1,j,i)):
            sp=I-sg*sg0*GS[axis] if fermion else I
            mat[v*s:(v+1)*s,w*s:(w+1)*s]=-k*sp*np.exp(1j*sg*q*a)
    sign,logabs=np.linalg.slogdet(mat)
    assert abs(sign-1)<1e-10
    return float(logabs)

def quadrature(config,n):
    beta=config['beta']; nodes,w=hermgauss(n);x=nodes*math.sqrt(2/beta)
    logS=np.array([direct_ring_logdet(v,config['k_s'],config['q_s'],False) for v in x])
    logF=np.array([direct_ring_logdet(v,config['k_f'],config['q_f'],True) for v in x])
    th=theta_data(x,config['mu'],config['q_p'])[0]
    W=w*np.exp(logF-logS)*th;W/=W.sum()
    var=float(W@(x*x));sinvar=float(W@np.sin(x)**2);error=float(W@(np.sin(x)-x)**2)
    assert config['c1']<=var<=config['c2']
    assert error<=config['sin_error_cov_upper']
    assert sinvar>0
    return dict(nodes=n,lifted_variance=var,bounded_sin_variance=sinvar,error_variance=error,
                scalar_flux_logdet_change=direct_ring_logdet(math.pi,config['k_s'],config['q_s'],False)-direct_ring_logdet(0,config['k_s'],config['q_s'],False),
                fermion_flux_logdet_change=direct_ring_logdet(math.pi,config['k_f'],config['q_f'],True)-direct_ring_logdet(0,config['k_f'],config['q_f'],True))

def leading_stiffness():
    # Verify loop trace and determinant coefficients at progressively tiny hopping.
    I=np.eye(4);a,b=GS[0],GS[1]
    z=np.trace((I-a)@(I-b)@(I+a)@(I+b))
    assert abs(z+8)<1e-12
    rows=[]
    for k in (.04,.025,.015,.01):
        s=(direct_ring_logdet(math.pi,k,1,False)-direct_ring_logdet(0,k,1,False))/k**4
        f=-(direct_ring_logdet(math.pi,k,1,True)-direct_ring_logdet(0,k,1,True))/k**4
        rows.append([k,s,f])
    assert abs(rows[-1][1]-4)<.02 and abs(rows[-1][2]-32)<.2
    return dict(wilson_spin_trace=float(z.real),predicted_pi_minus_zero_scalar_over_k4=4,
                predicted_pi_minus_zero_fermion_over_k4=32,rows=rows)

def main():
    configs=[constants(12,.04,1,.01,1,8.,1),constants(16,.05,1,.015,2,7.,2)]
    checks=hessian_tests(configs[0])
    integ=[quadrature(configs[0],n) for n in (24,48,96)]
    for key in ('lifted_variance','bounded_sin_variance','error_variance'):
        assert abs(integ[-1][key]-integ[-2][key])<1e-12
    out=dict(constants=configs,hessian_checks=checks,quadrature=integ,leading_stiffness=leading_stiffness())
    (HERE/'heavy_matter.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS: Hessians',len(checks),'max FD residual',max(z['independent_fd_residual'] for z in checks))
    for cfg in configs:print('C, alpha, M',cfg['C'],cfg['alpha'],cfg['M'],'L1024',next(z for z in cfg['rows'] if z['size']==1024))
    print('quadrature',integ[-1]);print('leading stiffness',out['leading_stiffness'])
if __name__=='__main__': main()
