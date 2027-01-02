"""Static finite-range programmed packet clock with compact orthogonal ticks.
Exact rational dispersion/packet identities, exact code-level error certificate,
numerical cyclic Fourier and direct matrix-exponential controls.
"""
from pathlib import Path
import math, json
from fractions import Fraction
import numpy as np
import sympy as S
from scipy.linalg import expm
from scipy.sparse import csr_matrix,eye,kron
from scipy.sparse.linalg import expm_multiply
from itertools import product

def rational_stencil(r):
    """h'(k)=2 Pr((1+cos k)/2)-1, h(0)=0, h'=sum d_s cos(sk)."""
    z,x=S.symbols('z x')
    P=sum(S.binomial(2*r-1,j)*x**j*(1-x)**(2*r-1-j) for j in range(r,2*r))
    assert S.expand(P+P.subs(x,1-x)-1)==0
    G=S.expand(2*P.subs(x,(2+z+1/z)/4)-1)
    assert G.coeff(z,0)==0
    d={s:S.factor(2*G.coeff(z,s))for s in range(1,2*r)}
    d={s:a for s,a in d.items()if a}
    assert sum(d.values())==1 and all(s%2==1 for s in d)
    assert all(sum(a*s**(2*j)for s,a in d.items())==0 for j in range(1,r))
    leading=S.factor((-1)**(r+1)*sum(a*s**(2*r)for s,a in d.items())/S.factorial(2*r))
    assert leading==S.Rational(2*math.comb(2*r-1,r),4**r)>0
    a={s:Fraction(d0.numerator,d0.denominator)/s for s,d0 in d.items()}
    return a,leading

def packet(r,b,q):
    m=2*r+1
    ell=(m+1)*b; L=q*ell
    f=np.array([1],dtype=object)
    for j in range(m+1):f=np.convolve(f,np.ones(b,dtype=object))
    assert len(f)==ell-m and sum(f)==b**(m+1)
    norm2=sum(x*x for x in f)
    f0=np.asarray(f,dtype=float)/math.sqrt(norm2)
    v=np.pad(f0,(0,L-len(f)))
    # finite difference works as integer linear operator with exact no-boundary overlap.
    diff=f.copy()
    for j in range(m):diff=np.convolve(diff,np.array([1,-1],dtype=object))
    assert len(diff)==ell
    dn2=sum(x*x for x in diff)
    assert dn2==b*math.comb(2*m,m)
    exact_ratio=math.sqrt(dn2/norm2)
    bound=math.sqrt((m+1)*math.comb(2*m,m))/b**m
    assert exact_ratio<=bound+1e-14
    return ell,L,v,norm2,dn2,exact_ratio,bound

def dispersion(k,a):
    return sum(float(c)*np.sin(s*k) for s,c in a.items())

def derivative(k,a):
    return sum(float(c*s)*np.cos(s*k) for s,c in a.items())

def C(r):
    m=2*r+1
    return 2*math.comb(2*r-1,r)/(4**r*m)*(math.pi/2)**m

def test(r,b,q,a):
    ell,L,f,norm2,dn2,ratio,dbound=packet(r,b,q)
    k=2*np.pi*np.fft.fftfreq(L)
    h=dispersion(k,a)
    fv=np.fft.fft(f,norm='ortho')
    rows=[]; m=2*r+1
    # exact uniform spectral bound, using |k-h| <= C |1-exp(ik)|^m
    lhs=np.abs(k-h); rhs=C(r)*np.abs(1-np.exp(1j*k))**m
    assert np.max(lhs-rhs)<3e-13
    for n in (1,q,2*q):
        p=np.exp(-1j*n*ell*h)
        target=np.exp(-1j*n*ell*k)
        err=np.abs(fv*(p-target))**2
        # columns translated by ell; Gram circulant; alias labels k index modulo q
        opnorm=math.sqrt(q*max(sum(err[t::q])for t in range(q)))
        one=math.sqrt(sum(err))
        bound=n*ell*C(r)*ratio
        assert opnorm<=bound+1e-11
        actual=np.fft.ifft(fv*p,norm='ortho')
        j=n%q
        good=float(np.sum(abs(actual[j*ell:(j+1)*ell])**2))
        assert 1-good<=one**2+2e-12
        globalerror=float(np.max(abs(p-target)))
        rows.append(dict(n=n,operator_error=opnorm,one_packet_error=one,
                         bound_exact_diff=bound,bound_closed=n*ell*C(r)*dbound,
                         wrong_cell=1-good,full_space_error=globalerror))
    if L<=120:
        E=np.column_stack([np.roll(f,j*ell)for j in range(q)])
        A=np.fft.fft(E,axis=0,norm='ortho')
        diff=np.fft.ifft(A*(np.exp(-1j*ell*h)-np.exp(-1j*ell*k))[:,None],axis=0,norm='ortho')
        assert np.linalg.norm(E.T@E-np.eye(q))<1e-12
        assert abs(np.linalg.norm(diff,ord=2)-rows[0]['operator_error'])<1e-12
    return dict(r=r,b=b,q=q,ell=ell,L=L,exact_packet_norm_squared=int(norm2),
                exact_difference_norm_squared=int(dn2),derivative_ratio=ratio,
                rows=rows)

def random_unitary(d,rng):
    X=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    Q,R=np.linalg.qr(X)
    return Q

def shift_matrix(q,ell,d,gates):
    L=q*ell
    T=np.zeros((L*d,L*d),complex)
    for x in range(L):
        block=gates[x//ell]if x%ell==ell-1 else np.eye(d)
        T[((x+1)%L)*d:((x+1)%L+1)*d,x*d:(x+1)*d]=block
    assert np.linalg.norm(T.conj().T@T-np.eye(L*d),ord=np.inf)<1e-11
    return csr_matrix(T)

def programmed(r,b,q,d,a,rng):
    ell,L,f,norm2,dn2,ratio,dbound=packet(r,b,q)
    gs=[random_unitary(d,rng)for _ in range(q)]
    T=shift_matrix(q,ell,d,gs)
    E=np.kron(np.column_stack([np.roll(f,j*ell)for j in range(q)]),np.eye(d))
    I=eye(L*d,dtype=complex,format='csr')
    H=0*T
    for s,c in a.items():
        H=H+float(c)*(T.conjugate().T**s-T**s)/(2j)
    assert float(np.max(abs((H-H.conjugate().T).data),initial=0))<1e-12
    G=csr_matrix(np.zeros((q*d,q*d),complex))
    G=np.zeros((q*d,q*d),complex)
    for j,g in enumerate(gs):G[((j+1)%q)*d:((j+1)%q+1)*d,j*d:(j+1)*d]=g
    assert np.linalg.norm(T**ell@E-E@G)<1e-11
    # each finite physical hop crosses at most one programmed boundary because range < ell
    R=2*r-1
    ii,jj=H.nonzero();dd=(ii//d-jj//d)%L
    assert np.all(np.minimum(dd,L-dd)<=R)
    # H zero on-site (except lattice aliases structurally excluded)
    assert not np.any(dd==0)
    m=2*r+1
    D=(I-T)**m@E
    assert np.linalg.norm(D.conj().T@D-(ratio**2)*np.eye(q*d),ord=np.inf)<1e-10
    rows=[]
    for n in (1,q):
        target=E@np.linalg.matrix_power(G,n)
        actual=expm_multiply(-1j*n*ell*H,E,traceA=0)
        err=float(np.linalg.norm(actual-target,ord=2))
        bound=n*ell*C(r)*ratio
        assert err<=bound+1e-10
        # verified unitary monodromy in the arbitrary full register; nontrivial target not imposed by branch root.
        rows.append(dict(n=n,error=err,bound=bound))
    mons=np.linalg.matrix_power(G,q)
    assert np.linalg.norm(mons-np.eye(q*d))>0.01
    comm=max(np.linalg.norm(gs[i]@gs[j]-gs[j]@gs[i])for i in range(q)for j in range(q))
    return dict(r=r,b=b,q=q,d=d,L=L,noncommutativity=comm,rows=rows)

def archive_control(r,b,a):
    """Explicit static gate path with fresh coherent data+archive wires.
    3 logical slots: store qudit coherently; dephase retained label by copy;
    use classical label; clear it reversibly into archive. Gates all unitary.
    Input/reference + output wires are tracked separately; no claim fully
    autonomous physical environment reset.
    """
    # 5 payload qutrits: A,B,C current/future data, M live, R archive copy.
    Rr=3; d=3**5; q=3
    # basis mapping and gates, applied only at boundary.
    states=np.array(list(product(range(3),repeat=5)),int)
    def perm(fn):
        X=states.copy();fn(X)
        dest=np.ravel_multi_index(tuple(X.T),(3,)*5)
        M=csr_matrix((np.ones(d),(dest,np.arange(d))),shape=(d,d),dtype=complex)
        assert len(np.unique(dest))==d
        return M
    def g0(x):x[:,[0,3]]=x[:,[3,0]]
    # live M was A; B output got coherent controlled-add, then archive R copies M.
    def g1(x):x[:,1]=(x[:,1]+x[:,3])%3;x[:,4]=(x[:,4]+x[:,3])%3
    # next C is controlled by classical-dephased M. Uncompute M from R (R retains
    # record and must not affect released earlier outputs; this is actual archive reuse).
    def g2(x):x[:,2]=(x[:,2]+x[:,3])%3;x[:,3]=(x[:,3]-x[:,4])%3
    gs=[perm(g)for g in (g0,g1,g2)]
    # Verify exact ideal state with A maximally entangled with spectator reference,
    # B,C arbitrary computational inputs 1,2 and M,R initialized 0.
    y=np.zeros((d,3),complex)
    for j in range(3):y[np.ravel_multi_index((j,1,2,0,0),(3,)*5),j]=1/math.sqrt(3)
    records=[];y0=y.copy()
    for j,g in enumerate(gs):
        y=g@y
        # live reduced rank; joint state with ref whether M coherent or copied.
        Y=y.reshape((3,3,3,3,3,3))
        # live-reference density after tracing A,B,C,R; M,REF kept
        Z=Y.transpose((3,5,0,1,2,4)).reshape(9,-1)
        rho=Z@Z.conj().T
        PT=rho.reshape(3,3,3,3).transpose(0,3,2,1).reshape(9,9)
        neg=float((np.linalg.norm(PT,ord='nuc')-1)/2)
        # after first store N=1; after dephase N=0; after clear M=0.
        records.append(dict(slot=j+1,live_ref_negativity=neg,live_rank=int(np.linalg.matrix_rank(rho.reshape(3,3,3,3).trace(axis1=1,axis2=3),tol=1e-10))))
    assert records[0]['live_ref_negativity']>.9999 and abs(records[1]['live_ref_negativity'])<1e-12
    assert records[-1]['live_rank']==1
    # Actual static covariant shifts applied implicitly with sparse blocks.
    ell,L,f,norm2,dn2,ratio,dbound=packet(r,b,q)
    blocks=[]
    for x in range(L):blocks.append(gs[x//ell] if x%ell==ell-1 else eye(d,format='csr'))
    # shift by one physical position with attached payload gate
    ii=[];jj=[];val=[]
    for x,g in enumerate(blocks):
        co=g.tocoo();ii.extend(((x+1)%L*d+co.row).tolist());jj.extend((x*d+co.col).tolist());val.extend(co.data.tolist())
    T=csr_matrix((val,(ii,jj)),shape=(L*d,L*d))
    H=0*T
    for s,c in a.items():H+=float(c)*(T.conjugate().T**s-T**s)/(2j)
    actual=np.kron(f[:,None],y0)
    initial=actual.copy();target_payload=y0.copy();errors=[]
    for n in range(1,q+1):
        target_payload=gs[n-1]@target_payload
        ideal=np.kron(np.roll(f,n*ell)[:,None],target_payload)
        actual=expm_multiply(-1j*ell*H,actual,traceA=0)
        err=float(np.linalg.norm(actual-ideal))
        bound=n*ell*C(r)*ratio
        assert err<=bound+1e-8
        errors.append(dict(n=n,error=err,bound=bound))
    return dict(q=q,d=d,ell=ell,L=L,live_records=records,actual_errors=errors,
                scope='A coherent input is stored, then a copied label supplies classical control, then live M is cleared using the retained archive. Archive is counted among payload; not an optimally archived comb, no perpetual reset.')

def main():
    rng=np.random.default_rng(5012028)
    st={};rows=[];program=[]
    for r in range(1,6):
        a,lead=rational_stencil(r)
        k=np.linspace(-np.pi,np.pi,4001)
        dv=derivative(k,a)
        assert np.max(abs(dv))<1+1e-12
        st[str(r)]=dict(coefficients={str(s):str(v)for s,v in a.items()},range=2*r-1,
                        leading_derivative_deficit=str(lead),C=C(r),
                        min_velocity=float(min(dv)),max_velocity=float(max(dv)))
        for b,q in product((3,6,12,24,48),(3,7,12,40)):
            rows.append(test(r,b,q,a))
        if r<=3:
            for b,q,d in ((3,3,2),(4,7,3),(6,4,3)):
                program.append(programmed(r,b,q,d,a,rng))
    archive=archive_control(2,5,rational_stencil(2)[0])
    obj=dict(stencil=st,cases=rows,programmed=program,archive=archive,
             scope='Finite static covariant hopping ring, compact exactly orthogonal time states; supplied graph, programmed gates, hopping strengths and initialized packets; no gravity or autonomous eligibility claim.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(obj,indent=2)+'\n')
    print('scalar controls',len(rows),'programmed controls',len(program),'archive',archive)
    for r in range(1,6):
       print('r',r,[(x['b'],x['rows'][1]['operator_error'],x['rows'][1]['bound_exact_diff'])for x in rows if x['r']==r and x['q']==40])
if __name__=='__main__':main()
