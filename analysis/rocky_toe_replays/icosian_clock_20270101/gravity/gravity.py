import itertools as it, json, pathlib, numpy as np, sympy as sp
P=pathlib.Path(__file__).parent
rng=np.random.default_rng(38417)
I=np.eye(3)
E=np.eye(3,dtype=int)
s0=np.zeros(3,dtype=int); s1=np.ones(3,dtype=int)
s=lambda i,j:(E[i]+E[j])%2
EPS=np.zeros((3,3,3),int)
for a,b,c in [(0,1,2),(1,2,0),(2,0,1)]: EPS[a,b,c]=1;EPS[a,c,b]=-1
basis=[np.outer(E[i],E[i]) for i in range(3)]+[(np.outer(E[i],E[j])+np.outer(E[j],E[i]))/np.sqrt(2) for i,j in [(0,1),(0,2),(1,2)]]
basis=np.array(basis)
def d(f,o,a):
    return np.roll(f,-1,axis=a)-f if o[a]==0 else f-np.roll(f,1,axis=a)
def dd(f,o,a,b):
    return d(d(f,o,b),(o+E[b])%2,a)
def lap(f,o):return sum(dd(f,o,a,a) for a in range(3))
def tr(h):return sum(h[i,i] for i in range(3))
def div(h,c=0):return np.array([sum(d(h[i,j],(s(i,j)+c)%2,j) for j in range(3)) for i in range(3)])
def ric(h):
    v=div(h);t=tr(h)
    return np.array([[(-lap(h[i,j],s(i,j))-dd(t,s0,i,j)+d(v[j],E[j],i)+d(v[i],E[i],j))/2 for j in range(3)] for i in range(3)])
def ric_adj(z):
    v=div(z); vv=sum(d(v[i],E[i],i) for i in range(3))
    return np.array([[(-lap(z[i,j],s(i,j))-(vv if i==j else 0)+d(v[j],E[j],i)+d(v[i],E[i],j))/2 for j in range(3)] for i in range(3)])
def B(p,c=0):
    return np.array([[sum(EPS[i,a,b]*d(p[b,j],(s(b,j)+c)%2,a)+EPS[j,a,b]*d(p[b,i],(s(b,i)+c)%2,a) for a,b in it.product(range(3),repeat=2) if EPS[i,a,b] or EPS[j,a,b])/2 for j in range(3)] for i in range(3)])
def symgrad(v):
    return np.array([[d(v[i],E[i],j)+d(v[j],E[j],i) for j in range(3)] for i in range(3)])
def C_adj(n):
    return np.array([[-lap(n,s0)*(i==j)+dd(n,s0,i,j) for j in range(3)] for i in range(3)])
def K(p):return p-I[:,:,None,None,None]*tr(p)/2
def L(h):r=ric(h);return 2*r-I[:,:,None,None,None]*tr(r)
def symrand(n,integer=False):
    x=rng.integers(-3,4,(3,3,n,n,n)) if integer else rng.normal(size=(3,3,n,n,n))
    return x+x.swapaxes(0,1)
def norm(x):return float(np.max(np.abs(x)))
def inner(x,y):return float(np.sum(x*y))
def sumsite(z,c):
    o=np.array(c)+np.zeros(3,int)
    out=0
    for i,j in it.product(range(3),repeat=2):
        offs=(s(i,j)+o)%2
        w=z[i,j]**2
        # Transport squared sample to common cube-center chart c=1, or vertex chart c=0.
        # For shifted i,j components the offset relative to common chart is s(i,j).
        for a in range(3):
            if s(i,j)[a]:w=(w+np.roll(w,-1 if o[a]==1 else 1,axis=a))/2
        out=out+w
    return out
def avg_back(w,c,i,j):
    for a in range(3):
        if s(i,j)[a]:w=(w+np.roll(w,1 if c else -1,axis=a))/2
    return w
def quartgrad(z,c):
    w=sumsite(z,c)
    return np.array([[avg_back(w,c,i,j)*z[i,j] for j in range(3)] for i in range(3)])
def check_real(n):
    h,p=symrand(n,True),symrand(n,True);v=rng.integers(-3,4,(3,n,n,n));eta=rng.integers(-3,4,(n,n,n))
    x=ric(h);z=symrand(n,True)
    p0=C_adj(eta)
    # Exact dyadic integer arithmetic for these operations in double.
    checks={'ric_gauge':norm(ric(symgrad(v))), 'div_L':norm(div(L(h))), 'div_C_adj':norm(div(p0)), 'B_C_adj':norm(B(p0)), 
    'ric_adjoint':abs(inner(x,z)-inner(h,ric_adj(z))), 'B_adjoint':abs(inner(B(p),z)-inner(p,B(z,1))),
    'K_constraint':norm(tr(ric(K(p)))-sum(d(div(p)[i],E[i],i) for i in range(3))),
    'nonlinear_p_gauge':norm(ric_adj(quartgrad(ric(h+symgrad(v)),0))-ric_adj(quartgrad(x,0))),
    'nonlinear_p_constraint':norm(div(ric_adj(quartgrad(x,0)))),
    'nonlinear_h_constraint':norm(tr(ric(B(quartgrad(B(p),1),1))))}
    # Construct TT via a completely local differential map, without Fourier projection.
    hTT=B(B(ric(h)),1); pTT=B(B(ric(p)),1)
    EE=2*ric(hTT); BB=B(pTT)
    checks.update({'TT_local_div_h':norm(div(hTT)),'TT_local_trace_h':norm(tr(hTT)),
      'TT_local_div_p':norm(div(pTT)),'TT_local_trace_p':norm(tr(pTT)),
      'exchange_Edot':norm(2*ric(K(pTT))-B(BB,1)),
      'exchange_Bdot':norm(-B(L(hTT))+B(EE)),
      'Ricci_Bianchi':norm(div(ric(h))-np.array([d(tr(ric(h)),s0,i)/2 for i in range(3)]))})
    assert max(checks.values())==0,checks
    # finite exact nonlinear symplectic composition on arbitrary constraints; C shifts by div D only.
    h,p=symrand(n),symrand(n)
    hstart,pstart=h.copy(),p.copy()
    cstart=tr(ric(h));dvstart=div(p)
    drift=sum(d(dvstart[i],E[i],i) for i in range(3))
    tau=.011;g=.0003;beta=.0005
    def push(h,p,t):
        return p-t*(L(h)+g*ric_adj(quartgrad(ric(h),0)))
    def adv(h,p,t):
        return h+t*(K(p)+beta*B(quartgrad(B(p),1),1))
    p=push(h,p,tau/2);h=adv(h,p,tau);p=push(h,p,tau/2)
    drift_err=norm(tr(ric(h))-cstart-tau*drift)
    div_err=norm(div(p)-dvstart)
    # time reversal
    p=push(h,p,-tau/2);h=adv(h,p,-tau);p=push(h,p,-tau/2)
    rev=max(norm(h-hstart),norm(p-pstart))
    assert max(drift_err,div_err,rev)<1e-10
    # gradient independent finite differences
    q,z=symrand(n),symrand(n)
    def energy(x,c):return np.sum(sumsite(x,c)**2)/4
    e=1e-4
    f=lambda t:energy(ric(q+t*z),0)
    fp=lambda t:energy(B(q+t*z),1)
    def diff(f):return (-f(2*e)+8*f(e)-8*f(-e)+f(-2*e))/(12*e)
    err1=abs(diff(f)-inner(z,ric_adj(quartgrad(ric(q),0))))/max(1,abs(diff(f)))
    err2=abs(diff(fp)-inner(z,B(quartgrad(B(q),1),1)))/max(1,abs(diff(fp)))
    assert max(err1,err2)<1e-8
    # The canonical TT energy is exactly the minimum exchange-current cost of E and B.
    sample_n=n
    qsym=sum(4*np.sin(np.pi*np.fft.fftfreq(n).reshape(tuple(n if i==j else 1 for i in range(3))))**2 for j in range(3))
    inv=np.zeros_like(qsym);np.divide(1,qsym,out=inv,where=qsym>0)
    def solve(source,c):
        y=np.fft.ifftn(np.fft.fftn(source,axes=(-3,-2,-1))*inv,axes=(-3,-2,-1)).real
        js=np.array([[[ -d(y[i,j],(s(i,j)+c)%2,a) for i in range(3)] for j in range(3)] for a in range(3)]).swapaxes(1,2)
        dj=np.array([[sum(d(js[a,i,j],(s(i,j)+c+E[a])%2,a) for a in range(3)) for j in range(3)] for i in range(3)])
        # Construct a divergence-free current from any complementary plaquette potential.
        z=symrand(n);j0=np.zeros_like(js)
        for i,j in it.product(range(3),repeat=2):
            o=(s(i,j)+c+E[0]+E[1])%2
            j0[0,i,j]=d(z[i,j],o,1);j0[1,i,j]=-d(z[i,j],o,0)
        return {'divergence_error_relative':norm(dj-source)/max(1,norm(source)), 'cost':inner(js,js),
                'inverse_kernel_cost':inner(source,y),'orthogonality_relative':abs(inner(js,j0))/max(1,np.sqrt(inner(js,js)*inner(j0,j0))),
                'cost_increment':inner(js+j0,js+j0)-inner(js,js),'circulation_cost':inner(j0,j0)}
    curE,curB=solve(EE,0),solve(BB,1)
    canonical=(inner(hTT,L(hTT))+inner(pTT,K(pTT)))/2
    cur_cost=(curE['cost']+curB['cost'])/2
    relative=abs(cur_cost-canonical)/max(1,canonical)
    assert relative<1e-13 and max(curE['divergence_error_relative'],curB['divergence_error_relative'],curE['orthogonality_relative'],curB['orthogonality_relative'])<1e-13
    return {'n':n,'minimum_current_energy':{'canonical':canonical,'current_cost':cur_cost,'relative_error':relative,'electric':curE,'magnetic':curB},'exact_checks':checks,'nonlinear_step_constraint_drift_residual':drift_err,'nonlinear_step_momentum_constraint_residual':div_err,'inverse_step_residual':rev,'quartic_gradient_relative_residuals':[err1,err2]}

def symbol(k):
    q=k@k
    G=np.array([[2*(B@k)[j] for j in range(3)] for B in basis])
    D=G.T/2
    C=np.array([q*np.trace(B)-k@B@k for B in basis])
    Kmat=np.eye(6)-np.outer([np.trace(B) for B in basis],[np.trace(B) for B in basis])/2
    Lmat=np.array([[q*np.sum(A*B)-2*(A@k)@(B@k)+np.trace(A)*k@B@k+np.trace(B)*k@A@k-q*np.trace(A)*np.trace(B) for B in basis] for A in basis])
    return G,D,C,Kmat,Lmat

def checks_modes(n):
    modes=0;err=0; maxdisp=0; minrank=10; minq=100; maxrad=0
    tau=.4; max_exchange=0.; max_bracket=0.; max_coincidence=0.
    for m in it.product(range(n),repeat=3):
        if m==(0,0,0):continue
        k=2*np.sin(np.pi*np.fft.fftfreq(n)[list(m)])
        q=k@k;G,D,C,Km,Lm=symbol(k)
        mat=np.block([[np.zeros((3,6)),D],[C[None,:],np.zeros((1,6))]])
        minrank=min(minrank,np.linalg.matrix_rank(mat,tol=1e-9))
        null=np.vstack([D,(np.array([np.trace(B) for B in basis]))])
        _,_,vh=np.linalg.svd(null,full_matrices=True);tt=vh[4:].T
        # Curl is Hermitian in the Fourier chart; i represents the derivative.
        curl=np.einsum('rij,iab,a,sbj->rs',basis,EPS,k,basis)*1j
        ctt=tt.T@curl@tt
        R2=Lm+np.outer([np.trace(A) for A in basis],C)
        bracket=R2@curl.conj().T
        max_exchange=max(max_exchange,norm(ctt@ctt-q*np.eye(2)),norm(R2@Km@tt-curl@curl@tt))
        max_bracket=max(max_bracket,norm(bracket-q*tt@ctt@tt.T))
        max_coincidence=max(max_coincidence,norm(np.linalg.eigvalsh(ctt)-np.array([-np.sqrt(q),np.sqrt(q)])))
        residual=max(norm(Lm@G),norm(C@G),norm(C@Km+k@D),norm(Lm@tt-q*tt),norm(Km@tt-tt))
        err=max(err,residual)
        step=np.array([[1-tau*tau*q/2,tau],[-tau*q*(1-tau*tau*q/4),1-tau*tau*q/2]])
        ev=np.linalg.eigvals(step)
        maxdisp=max(maxdisp,abs(abs(np.angle(ev[0]))-2*np.arcsin(tau*np.sqrt(q)/2)))
        maxrad=max(maxrad,max(abs(abs(ev)-1)))
        minq=min(minq,q);modes+=1
    assert minrank==4 and max(err,max_exchange,max_bracket,max_coincidence)<1e-10 and minq>0 and maxrad<1e-12
    return {'n':n,'nonzero_momenta':modes,'min_constraint_rank':int(minrank),'exact_physical_configuration_modes':2*modes,'zero_momentum_unconstrained_configuration_modes':6,'minimum_khat_squared':minq,'max_symbol_residual':err,'max_step_phase_residual':maxdisp,'max_step_radius_residual':maxrad,'max_exchange_residual':max_exchange,'max_canonical_record_bracket_residual':max_bracket,'max_curl_helicity_residual':max_coincidence,'max_canonical_energy_weight_inverse_q':1/minq}

def interaction():
    # fixed common direction k along x, TT diagonal yy=-zz. Add two plane waves with frequencies 1,2.
    n=17; x=np.arange(n)[:,None,None]; amp=np.cos(2*np.pi*x/n)+.7*np.cos(4*np.pi*x/n)
    h=np.zeros((3,3,n,n,n));h[1,1]=amp;h[2,2]=-amp
    r=ric(h);force=ric_adj(quartgrad(r,0));F=np.fft.fft(force[1,1,:,0,0])/n
    # q-only interaction force generates higher harmonics though constraints preserved.
    assert abs(F[3])>1e-5 and abs(F[6])>1e-5 and norm(div(force))<1e-12
    return {'n':n,'seed_modes':[1,2],'generated_force_mode_absolute':{str(i):float(abs(F[i])) for i in range(1,8)},'divergence_residual':norm(div(force))}
def weighted_measure():
    out=[]
    for n in [4,6,8,12]:
        m=(1+np.arange(n)%2)[:,None,None]*np.ones((n,n,n))
        p=np.zeros((3,3,n,n,n));p[0,0]=1/m
        d0=div(m*p);drift=tr(ric(K(p)));repaired=tr(ric(K(m*p)))
        assert norm(d0)==0 and norm(drift)==1 and norm(repaired)==0
        out.append({'n':n,'alternating_positive_measure':[1,2],'weighted_momentum_violation':norm(d0),'scalar_constraint_drift_naive':norm(drift),'scalar_constraint_drift_trivial_canonical_repair':norm(repaired)})
    return out
def main():
    # exact polynomial check costs: Hessian symbol never depends on a nonlinear discrete product.
    x,y,z=sp.symbols('x y z',real=True);k=sp.Matrix([x,y,z]);q=(k.T*k)[0]
    b=sp.Matrix(3,3,lambda i,j:sp.Symbol('h%d%d'%(min(i,j),max(i,j))))
    v=sp.Matrix(sp.symbols('v:3'));g=k*v.T+v*k.T
    R=lambda h:(q*h+(sp.trace(h))*k*k.T-k*(h*k).T-(h*k)*k.T)/2
    C=lambda h:sp.trace(R(h))
    K=lambda h:h-sp.eye(3)*sp.trace(h)/2
    L=lambda h:2*R(h)-sp.eye(3)*C(h)
    B=lambda h:sp.Matrix(3,3,lambda i,j:sum(sp.LeviCivita(i,a,b)*k[a]*h[b,j]+sp.LeviCivita(j,a,b)*k[a]*h[b,i] for a,b in it.product(range(3),repeat=2))/2)
    tests=list(R(g))+list(L(b)*k)+[C(K(b))+(k.T*b*k)[0]]+list(B(q*sp.eye(3)-k*k.T))+[C(B(b))]
    assert all(sp.expand(t)==0 for t in tests)
    out={'symbolic_polynomial_checks':len(tests),'real_lattice_checks':[check_real(n) for n in [3,4,5,8]],'mode_checks':[checks_modes(n) for n in [2,3,4,5,6,7,8,9,10,11,12]],'nonlinear_interaction':interaction(),'variable_measure_counterexample':weighted_measure()}
    (P/'gravity.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',sum(z['nonzero_momenta'] for z in out['mode_checks']),out['nonlinear_interaction'])
if __name__=='__main__':main()
