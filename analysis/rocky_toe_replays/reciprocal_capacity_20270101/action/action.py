"""Reciprocal quantum clock-flow phase-volume test, standalone."""
from fractions import Fraction as F
from itertools import product,combinations,permutations
from collections import Counter
import math,json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from scipy.special import logsumexp
import sympy as sp
E=list(combinations(range(4),2));C=np.zeros((4,6),int)
for j,(u,v) in enumerate(E):C[u,j]=1;C[v,j]=-1
B=C[1:];TT=[t for t in combinations(range(6),3) if abs(int(sp.Matrix(B[:,t]).det()))==1];assert len(TT)==16
cuts=np.array([[int(i in S) for i in range(4)] for r in (1,2,3) for S in combinations(range(4),r) if 0 in S],int)
assert len(cuts)==7
cutabs=abs(cuts@C)

def classical(w):
    w=[F(str(x)) for x in w];T=sum(math.prod(w[i] for i in t) for t in TT)
    Z=F(0)
    for p in permutations(range(4)):
        z=F(1)
        for r in (1,2,3):
            S=set(p[:r]);v=sum(w[j] for j,(a,b) in enumerate(E) if (a in S)!=(b in S));z/=v
        Z+=z
    return Z,T

def coords(q):
    return np.array(list(product(range(q),repeat=3)),int)
def modcent(x,q):return (x+q//2)%q-q//2
def flow_capacity(q,w,dp):
    # Every cut using an exact rational grid; p four-coordinate charge neutral.
    M=coords(q);pc=modcent(M,q);charge=np.column_stack((-pc.sum(axis=1),pc))
    # avoid alias: in all admissible capacity flows every charge component lies strictly inside +/-q/2.
    deg=abs(C)@np.array(w)
    assert np.max(deg)<q*dp/2
    # entire q-grid: p0 need lie in centered range, otherwise no continuum charge-neutral lift in this box
    ok=(abs(charge[:,0])<=q//2)
    W=[F(str(x)) for x in w];dp=F(str(dp))
    # Use exact grid dp input optionally passed as Fraction; lcm constructs integer comparison.
    cw=[sum(W[j]*int(c[j]) for j in range(6)) for c in cutabs]
    # integer exact inequality dp*|cut charge|<=cw
    cvals=abs(charge@cuts.T);ok &= np.all(cvals<=np.array([int(v/dp) for v in cw]),axis=1)
    return M[ok],charge[ok],cw

def qcost(q,w,dx):
    t=coords(q);v=np.column_stack((np.zeros(len(t),int),t))
    return dx*(abs(modcent(v@C,q))@np.asarray(w,float))
def analytic_fourier(q,dx):
    # wrapped-distance one-dimensional Fourier spectrum: all nonzero coefficients negative
    k=np.arange(1,q,dtype=float);theta=np.pi*k/q
    # parity formula from centered odd-grid distance discrete Laplacian
    val=-(1-(-1.)**k*np.cos(theta))/(2*q*np.sin(theta)**2)*dx
    a=np.r_[dx*(q*q-1)/(4*q),val]
    direct=np.fft.fft(dx*abs(modcent(np.arange(q),q)))/q
    assert np.max(abs(a-direct))<1e-12 and np.max(a[1:])<0
    return a
def hard(q,w,dx,dp,betas=(.5,1.,1.5,2.)):
    assert q%2==1
    dx=float(dx);p,charge,cw=flow_capacity(q,w,dp);n=len(p);D=q**3
    dp=float(dp);Q=qcost(q,w,dx)
    # Explicit Fourier coefficients of actual graph potential, not supplied separate momentum hopping.
    cf=np.fft.fftn(Q.reshape(q,q,q))/D
    assert np.max(abs(cf.imag))<1e-12
    ca=analytic_fourier(q,dx);formula=np.zeros((q,q,q))
    for e in range(6):
        for k in range(q):
            r=tuple((k*B[:,e])%q);formula[r]+=float(w[e])*ca[k]
    assert np.max(abs(cf.real-formula))<1e-11
    hh=np.empty((n,n),float)
    for start in range(0,n,128):
        diff=(p[start:start+128,None,:]-p[None,:,:])%q
        hh[start:start+128]=cf.real[diff[:,:,0],diff[:,:,1],diff[:,:,2]]
    assert np.max(abs(hh-hh.T))<1e-12
    off=hh.copy();np.fill_diagonal(off,0)
    assert np.max(off)<1e-10
    eig=eigh(hh,eigvals_only=True,check_finite=False)
    assert eig[0]>-1e-10
    # Independent small Fourier matrix projection for q9, entire selected band.
    resid=None
    if q==9:
        Fmat=np.exp(2j*np.pi*coords(q)@p.T/q)/math.sqrt(D)
        hh2=Fmat.conj().T@(Q[:,None]*Fmat)
        resid=float(np.max(abs(hh-hh2)))
        assert resid<1e-10
    Z,T=classical(w);hbar=q*dx*dp/(2*math.pi);cap=8*float(T)
    rows=[]
    for b in betas:
        actual=float(np.exp(-b*eig).sum());upper=float(n*np.exp(-b*Q).mean())
        clas=cap*float(Z)*b**(-3)/(2*math.pi*hbar)**3
        assert 0<actual<=upper+1e-9 and actual<upper-1e-8
        rows.append(dict(beta=b,quantum=actual,finite_Berezin_upper=upper,continuum_classical=clas,
                         quantum_over_finite_upper=actual/upper,discrete_over_continuum=upper/clas,quantum_over_continuum=actual/clas))
    return dict(q=q,weights=w,band_states=n,ambient=D,dx=dx,dp=dp,hbar=hbar,Z_G=str(Z),T_G=str(T),ZT=str(Z*T),
                capacity_volume=cap,capacity_grid_volume=n*dp**3,cut_sums=[str(x)for x in cw],
                matrix_range=[float(eig[0]),float(eig[-1])],negative_offdiags=int((off< -1e-11).sum()),
                independent_DFT_residual=resid,rows=rows)
def cut_controls(w):
    # Exact LP comparator: minimal normalized maximal edge flow given divergence p.
    # variables f1...f6, congestion M. Constraints ±f_i≤w_i M.
    rng=np.random.default_rng(2027);maxerr=0;num=0
    ww=np.array(w,float);cw=cutabs@ww
    Aub=np.vstack((np.c_[np.eye(6),-ww],np.c_[-np.eye(6),-ww]))
    for i in range(40):
        p=rng.integers(-6,7,3);P=np.r_[-sum(p),p]
        cut=max(abs(cuts@P)/cw)
        lp=linprog([0]*6+[1],A_ub=Aub,b_ub=np.zeros(12),A_eq=np.c_[B,np.zeros(3)],b_eq=p,
                   bounds=[(None,None)]*6+[(0,None)],method='highs')
        assert lp.success
        maxerr=max(maxerr,abs(cut-lp.fun));num+=1
    assert maxerr<1e-9
    return dict(weights=w,tests=num,max_residual=maxerr)
def symmetry(w,q=9):
    # All signed vertex relabels of the actual modular coordinate t and dual integer charge p.
    dx=F(6,q);dp=F(8,q);M=coords(q);Q=qcost(q,w,float(dx));orig,charge,_=flow_capacity(q,w,dp)
    code=lambda X: X[:,0]*q*q+X[:,1]*q+X[:,2]
    perm_checks=0
    Eidx={e:i for i,e in enumerate(E)}
    for pi in permutations(range(4)):
        ww=[w[Eidx[tuple(sorted((pi[i],pi[j])))]] for i,j in E]
        # New label i receives old pi[i]; new pinned t_i subtract old t_pi0.
        T=np.column_stack((np.zeros(len(M),int),M));U=(T[:,pi[1:]]-T[:,pi[0],None])%q
        rr=qcost(q,ww,float(dx));assert np.max(abs(rr[code(U)]-Q))<1e-10
        newp,_,_=flow_capacity(q,ww,dp);newcharge=charge[:,pi][:,1:]%q
        assert set(code(newcharge))==set(code(newp))
        perm_checks+=len(M)+len(orig)
    return dict(weights=w,permutations=24,checks=perm_checks)
def soft_small(w,q=7):
    # Soft reciprocal congestion norm, with exact minimum over integer lifts
    # because some finite modular charges do not admit a centered neutral lift.
    dx=6/q;dp=8/q;M=coords(q);pc=modcent(M,q)
    charges=modcent(np.column_stack((-pc.sum(axis=1),pc)),q);cw=cutabs@np.array(w,float);deg=abs(C)@np.array(w,float)
    pcost=[]
    for p in charges:
        # candidate exact lift with one coordinate shifted; then exhaustive cut-derived singleton bound.
        p0=p.copy();p0[0]-=sum(p0)
        upper=max(abs(cuts@p0)/cw)
        ranges=[range(math.ceil((-upper*d-pj-1e-10)/q),math.floor((upper*d-pj+1e-10)/q)+1) for d,pj in zip(deg,p)]
        best=upper
        for x in product(*ranges):
            lift=p+q*np.array(x)
            if np.sum(lift):continue
            best=min(best,max(abs(cuts@lift)/cw))
        pcost.append(dp*best)
    Bp=np.array(pcost);Q=qcost(q,w,dx);cf=np.fft.fftn(Q.reshape(q,q,q))/q**3
    diff=(M[:,None,:]-M[None,:,:])%q
    A=cf.real[diff[:,:,0],diff[:,:,1],diff[:,:,2]]
    # Momentum-diagonal B. Matrix forms exact Hermitian Fourier pair.
    comm=float(np.sum((A*(Bp[None,:]-Bp[:,None]))**2));assert comm>0
    eig=eigh(A+np.diag(Bp),eigvals_only=True,check_finite=False)
    rows=[]
    for beta in (.005,.01,.02,.5,1.):
        Zq=float(np.exp(-beta*eig).sum());Zgt=float(np.exp(-beta*Q).mean()*np.exp(-beta*Bp).sum())
        ratio=(Zgt-Zq)/(beta**4*comm/24)
        assert Zq<=Zgt+1e-10 and Zq<Zgt
        if beta==.005:assert abs(ratio-1)<.1
        rows.append(dict(beta=beta,Z_quant=Zq,Z_GT=Zgt,ratio_to_quartic_commutator=ratio))
    return dict(q=q,weights=w,commutator_HS_squared=comm,rows=rows)
def bound_example():
    # Explicit normalized ball window φ=(1−|p|²)_+; by beta integral ||grad φ||²/||φ||²=d(d+4)/2.
    # This gives E|Q| ≤ ℏ/δ sqrt(d(d+4)/2).
    d=3;C0=math.sqrt(d*(d+4)/2)
    rows=[]
    for h in (1.,.1,.01,.001,1e-4,1e-5,1e-6):
        beta=1.
        # minimize d*(-log(1−δ))+β√d C h/δ analytically
        a=beta*math.sqrt(d)*C0*h
        de=2*a/(a+math.sqrt(a*a+4*a*d))
        lo=(1-de)**d*math.exp(-a/de)
        soft=math.exp(-math.sqrt(2*d**1.5*h)*beta)
        # Regular tetra Mahler factor 32/3 vs C4 factor10; certified comparison if lower >10/(32/3).
        rows.append(dict(hbar=h,hard_delta=de,hard_lower=lo,soft_lower=soft,hard_regular_beats_C4=bool(lo>15/16),maximizer_spread_over_sum_bound=min(1.,math.sqrt(8*(1-lo)))))
    return dict(d=d,packet_position_constant=C0,rows=rows)
def stability():
    # Full integer coefficient certificate for global quadratic shape gap.
    from collections import defaultdict
    zero=(0,)*6
    def lin(a):return {tuple(int(i==j) for i in range(6)):x for j,x in enumerate(a) if x}
    def scale(p,s):return {a:c*s for a,c in p.items()}
    def add(*P):
        R=defaultdict(int)
        for p in P:
            for a,c in p.items():R[a]+=c
        return dict(R)
    def mul(A,B):
        R=defaultdict(int)
        for a,c in A.items():
            for b,d in B.items():R[tuple(x+y for x,y in zip(a,b))]+=c*d
        return dict(R)
    def prod(seq):
        p={zero:1}
        for x in seq:p=mul(p,x)
        return p
    perms=[tuple(E.index(tuple(sorted((p[a],p[b])))) for a,b in E)for p in permutations(range(4))]
    seen=set();rows=[]
    for o in permutations(range(6)):
        if o in seen:continue
        seen|={tuple(p[e] for e in o)for p in perms}
        w=[{} for _ in range(6)]
        for i,e in enumerate(o):w[e]=lin([int(j<=i)for j in range(6)])
        d=[add(*(w[e] for e,(a,b) in enumerate(E)if i in (a,b)))for i in range(4)]
        sets=({0,1},{0,2},{0,3});c=[add(*(w[e]for e,(a,b)in enumerate(E)if (a in S)!=(b in S)))for S in sets]
        L=d+c;D=prod(L)
        N={}
        for p in permutations(range(4)):
            S=set(p[:2]);S=S if 0 in S else set(range(4))-S;k=sets.index(S)+4
            N=add(N,prod(L[i] for i in range(7)if i not in {p[0],p[-1],k}))
        T=add(*(prod(w[e]for e in t)for t in TT))
        P=add(scale(D,32),scale(mul(T,N),-3));assert min(P.values())>=0
        S=add(*w);R=lin([0,1,1,1,1,1])
        lhs=mul(P,mul(S,S));rhs=mul(D,mul(R,R))
        zz=[F(lhs.get(a,0),c)for a,c in rhs.items()if c]
        mn=min(zz);assert mn>=4 and min(add(lhs,scale(rhs,-4)).values())>=0
        rows.append(dict(order=o,min_ratio=str(mn),positive_rhs_coefficients=len(zz),equality_coefficients=sum(x==4 for x in zz)))
    assert len(seen)==720 and len(rows)==30 and min(F(r['min_ratio']) for r in rows)==4
    return dict(chambers=rows,coefficient_tests=sum(r['positive_rhs_coefficients'] for r in rows),gap_constant='4/3',
                bound='ZT <= 32/3 - (4/3)*(spread/sum_weights)^2')

def adiabatic_mass(q):
    w=[1]*6;dx=6/q;dp=F(8,q);P,charge,cw=flow_capacity(q,w,dp);n=len(P)
    # Verify fixed band under all six independent +/- tiny changes.
    for e in range(6):
        for sg in (-1,1):
            z=w.copy();z[e]+=sg*.001
            pp,_,_=flow_capacity(q,z,dp);assert np.array_equal(pp,P)
    cf=analytic_fourier(q,dx);diff=(P[:,None,:]-P[None,:,:])%q
    deriv=[]
    for e in range(6):
        Fq=np.zeros((q,q,q))
        for k in range(q):Fq[tuple((B[:,e]*k)%q)]+=cf[k]
        deriv.append(Fq[diff[:,:,0],diff[:,:,1],diff[:,:,2]])
    H=sum(deriv)
    eig,vec=eigh(H,check_finite=False);gap=eig[1:]-eig[0]
    psi=vec[:,0];psi=psi*np.sign(psi.sum());assert min(psi)>0 and gap[0]>0
    L=np.column_stack([vec[:,1:].T@(D@psi) for D in deriv])
    hbar=q*dx*float(dp)/(2*math.pi)
    M=2*hbar*hbar*(L.T/gap**3)@L
    FS=(L.T/gap**2)@L
    ev=np.linalg.eigvalsh(M);ef=np.linalg.eigvalsh(FS)
    assert ev[0]>-1e-11 and ev[1]>0 and np.max(abs(M@np.ones(6)))<1e-11
    assert np.max(abs(FS@np.ones(6)))<1e-11
    return dict(q=q,band_states=n,ground_energy=float(eig[0]),gap=float(gap[0]),ground_min_amplitude=float(min(psi)),
                mass_eigenvalues=ev.tolist(),quantum_metric_eigenvalues=ef.tolist(),mass_radial_residual=float(np.linalg.norm(M@np.ones(6))),
                Berry_max_abs=0.,mass=M.tolist(),Fubini_Study=FS.tolist())

if __name__=='__main__':
    W=[[1]*6,[1.5,1,1,1,1,.5],[1.5,.5,1,1,.5,1.5],[1.5,.9,.6,1.1,.8,1.1]]
    rows=[]
    for q in (9,13,17,21):
        for w in W if q<21 else W[:2]:
            r=hard(q,w,F(6,q),F(8,q))
            print('hard',q,w,r['band_states'],r['rows'][2],flush=True)
            rows.append(r)
    controls=[cut_controls(w) for w in W]
    sym=[symmetry(w) for w in W]
    soft=[soft_small(w) for w in W[:3]]
    z=dict(status='PASS',hard=rows,cut_flow=controls,symmetry=sym,soft=soft,analytic_bounds=bound_example(),stability=stability(),adiabatic=[adiabatic_mass(q) for q in (9,13)])
    Path(__file__).with_suffix('.json').write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
