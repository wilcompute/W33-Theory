"""Signed Weyl history constraint, compact clock arithmetic and finite lapse closure."""
import itertools as it
import json,math
import numpy as np
import sympy as s

def loop(p,b,Q,orientation):
    # X^p Z^p X^-p Z^-p, or exact reversed ordering.
    ops=[('x',p),('z',p),('x',-p),('z',-p)]
    if orientation<0:ops=[(a,-v) for a,v in ops[::-1]]
    phase=0;start=b
    for a,v in ops:
        if a=='x':b=(b+v)%Q
        else:phase=(phase+v*b)%Q
    assert b==start
    return phase
def bus_test():
    Q=97;checks=0;phys=0;gaps=[]
    for p0,p1,p2,m in it.product(range(-5,6),range(-5,6),range(-5,6),(0,1,2)):
        C=-p0*p0+p1*p1+p2*p2+m*m
        assert abs(C)<Q
        for b in (0,1,Q-1):
            ph=sum(loop(p,b,Q,o) for p,o in ((p0,-1),(p1,1),(p2,1),(m,1)))%Q
            assert ph==C%Q
            checks+=1
        ave=np.exp(2j*np.pi*C*np.arange(Q)/Q).mean()
        assert abs(ave-float(C==0))<1e-12
        phys+=C==0
        if C:gaps.append(4*np.sin(np.pi*C/Q)**2)
    # Generic repaired energy gap includes C=±1 in these modes.
    assert abs(min(gaps)-4*np.sin(np.pi/Q)**2)<1e-12
    # Compact relational histories on exact massless positive-frequency sector.
    modes=[(p1,p2,math.isqrt(p1*p1+p2*p2)) for p1,p2 in it.product(range(-5,6),repeat=2) if 0<math.isqrt(p1*p1+p2*p2)<=8 and math.isqrt(p1*p1+p2*p2)**2==p1*p1+p2*p2]
    rng=np.random.default_rng(19);c=rng.normal(size=len(modes))+1j*rng.normal(size=len(modes));c/=np.linalg.norm(c)
    p0=np.array([-m[-1] for m in modes]);p1=np.array([m[0] for m in modes]);p2=np.array([m[1] for m in modes])
    C=-p0*p0+p1*p1+p2*p2
    clock_checks=[]
    for t in (0.,.1,.7,2.,2*np.pi):
        state=c*np.exp(1j*p0*t)
        err=np.linalg.norm(state-c*np.exp(-1j*np.sqrt(p1*p1+p2*p2)*t))
        assert err<1e-12 and abs(np.linalg.norm(state)-1)<1e-12
        clock_checks.append(dict(alpha=float(t),conditional_error=float(err),norm=float(np.linalg.norm(state))))
    # arbitrarily varied positive/negative lapse multipliers are exact gauge on C=0
    gauge=np.prod([np.exp(-1j*N*C) for N in (1.2,-.3,5.,.012)],axis=0)
    assert np.max(abs(gauge-1))==0
    return dict(Q=Q,modular_checks=checks,physical_basis=phys,group_average_checks=11**3*3,repair_gap=float(min(gaps)),history_modes=len(modes),clock_checks=clock_checks,gauge_schedule_exact=True)
def arithmetic():
    rows=[]
    for R in (8,16,32,64,128,256,512,1024):
      p=np.arange(-R,R+1,dtype=np.int64)
      for m in (0,1,2,3):
        E=p[:,None]**2+p[None,:]**2+m*m
        rt=np.floor(np.sqrt(E)).astype(np.int64)
        mask=(rt*rt==E)&(E>0)
        # Any rational exact square root of an integer must be an integer.
        ref=[]
        for denom in (2,3,8):
            scaled=E*denom*denom
            rr=np.floor(np.sqrt(scaled)).astype(np.int64)
            assert np.array_equal(mask,(rr*rr==scaled)&(E>0))
            ref.append(denom)
        # Q > absolute largest C for clock range ceil(sqrt(2R²+m²)); simple symmetric safe.
        Q=4*R*R+2*m*m+3
        rows.append(dict(R=R,m=m,shear_modes=int(E.size),exact_modes=int(mask.sum()),fraction=float(mask.mean()),tested_clock_denominators=ref,Q=Q,bounded_repair_gap=float(4*np.sin(np.pi/Q)**2)))
    return rows
def approx():
    R=10;m=1
    P=np.arange(-R,R+1);p1,p2=np.meshgrid(P,P,indexing='ij')
    E=np.sqrt(p1*p1+p2*p2+m*m).ravel()
    rng=np.random.default_rng(211);c=rng.normal(size=len(E))+1j*rng.normal(size=len(E));c/=np.linalg.norm(c)
    rows=[]
    for M in (1,2,4,8,16,64,256):
        freq=np.round(M*E)/M
        res=freq**2-E**2
        assert np.max(abs(freq-E))<=.5/M+1e-12
        assert np.max(abs(res))<=max(E)/M+.25/M**2+1e-12
        for t in (.2,1.,5.,10.):
            psi=c*np.exp(-1j*freq*t);target=c*np.exp(-1j*E*t)
            err=np.linalg.norm(psi-target)
            assert err<=min(2,abs(t)/(2*M))+1e-12
            rows.append(dict(M=M,alpha=t,clock_mismatch=float(np.max(abs(freq-E))),constraint_residual=float(np.max(abs(res))),conditional_error=float(err),bound=min(2,abs(t)/(2*M))))
    return rows
def volume_clock():
    # Prior forest isotropic activity N=3R/(1+exp(2 alpha)).
    # Canonical momentum on the coherent chart p_alpha=-theta dN/dalpha.
    a=s.symbols('alpha',real=True);theta=s.symbols('theta',real=True);R=s.symbols('R',positive=True)
    N=3*R/(1+s.exp(2*a))
    deriv=s.simplify(s.diff(N,a))
    assert s.simplify(deriv+3*R/(2*s.cosh(a)**2))==0
    # Berry curvature d(N dtheta)=dN^dtheta=dp_alpha^dalpha for p_alpha=-theta N'.
    p=-theta*deriv
    assert s.simplify(-s.diff(p,theta)-deriv)==0
    vals=[]
    for r in (1,4,16,64):
        for a0 in (0.,1.,2.,3.,5.):
            nn=3*r/(1+np.exp(2*a0))
            bound=3*r*np.pi/(2*np.cosh(a0)**2)
            vals.append(dict(replica=r,alpha=a0,activity=float(nn),max_local_momentum=float(bound)))
    # No globally canonical pair in finite Hilbert, via trace.
    return dict(activity=str(N),momentum=str(p),bounded_clock=vals,bound_formula='(3R*pi/2) sech(alpha)^2')
def coupled_lapse():
    # Two local minisuperspace cells, simple shared nearest-neighbor strain cost.
    a1,a2,b1,b2,pa1,pa2,p1,p2,k=s.symbols('a1 a2 b1 b2 pa1 pa2 p1 p2 k',real=True)
    q=[a1,a2,b1,b2];p=[pa1,pa2,p1,p2]
    d=b1-b2
    C1=-pa1**2+p1**2+k*d**2/2;C2=-pa2**2+p2**2+k*d**2/2
    def PB(f,g):return s.expand(sum(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x) for x,y in zip(q,p)))
    bracket=PB(C1,C2)
    assert s.expand(bracket+2*k*d*(p1+p2))==0
    W={k:s.Rational(1,2),b1:2,b2:0,p1:s.Rational(3,4),p2:0,pa1:s.Rational(5,4),pa2:1}
    assert C1.subs(W)==C2.subs(W)==0 and bracket.subs(W)!=0
    D=d*(p1+p2)
    nextbr=PB(D,C1)
    assert s.expand(nextbr-2*p1*(p1+p2))==0
    W2={k:1,b1:0,b2:0,p1:1,p2:2,pa1:1,pa2:2}
    assert C1.subs(W2)==C2.subs(W2)==D.subs(W2)==0 and nextbr.subs(W2)==6
    # If constraints arise from same C per link, isolated momenta commute;
    # potential coupling generically violates independent first-class lapses.
    return dict(primary_bracket=str(bracket),primary_shell_nonzero=str(bracket.subs(W)),candidate_shift=str(D),nested_bracket=str(nextbr),nested_shell_nonzero=str(nextbr.subs(W2)))
def spectral_clock():
    # Independent copy of the fixed p·sigma spinor generator; no
    # eigenvalue-by-eigenvalue adjustment of the Hamiltonian.
    sx=np.array([[0,1],[1,0]],complex)
    sy=np.array([[0,-1j],[1j,0]],complex)
    sz=np.diag([1.,-1.])
    R=8;m=1
    ks=list(it.product(range(-R,R+1),repeat=2))
    evals=[];spinerr=0.
    for x,y in ks:
        H=x*sx+y*sy+m*sz
        E=x*x+y*y+m*m
        assert np.max(abs(H@H-E*np.eye(2)))<1e-12
        vals,v=np.linalg.eigh(H)
        ep=vals[-1]
        spinerr=max(spinerr,abs(ep-math.sqrt(E)))
        evals.append(ep)
    evals=np.array(evals);D=len(ks)
    exact=np.sqrt(np.array([x*x+y*y+m*m for x,y in ks]))
    assert spinerr<1e-12
    rng=np.random.default_rng(130);c=rng.normal(size=D)+1j*rng.normal(size=D);c/=np.linalg.norm(c)
    # clock and system independent; on the positive branch use history encoded by common momentum label.
    history=np.diag(c)
    tests=[]
    for t in (0.,.1,.7,2.,5.,13.):
        effect=np.exp(1j*evals*t)/np.sqrt(D)
        conditional=effect.conj()@history
        probability=np.vdot(conditional,conditional).real
        psi=conditional/np.sqrt(probability)
        target=c*np.exp(-1j*exact*t)
        err=np.linalg.norm(psi-target)
        assert abs(probability-1/D)<1e-12 and err<1e-12
        tests.append(dict(t=t,probability=float(probability),conditional_error=float(err)))
    # Time-averaged rank-one effect multiplied by D has degenerate J_g blocks.
    # A normalized (Bohr-averaged) effect requires a chosen energy representative or multiplicity frame.
    degeneracy=[]
    for R0 in (8,16,32,64,128,256):
        n=np.arange(-R0,R0+1,dtype=np.int64);E=n[:,None]**2+n[None,:]**2+1
        V,g=np.unique(E,return_counts=True)
        assert 1 in V and 2 in V and 3 in V
        blocks=int(np.sum(g*g))
        # squarefree classes and integer multiples for compact multi-phase clock.
        squaref=set()
        for v in V:
            d=int(v);p0=2
            while p0*p0<=d:
                while d%(p0*p0)==0:d//=p0*p0
                p0+=1
            squaref.add(d)
        degeneracy.append(dict(R=R0,clock_positive_dim=int(E.size),distinct_energies=len(V),max_degeneracy=int(max(g)),matched_constraint_dim=blocks,time_average_rank=len(V),largest_averaged_scaled_eigenvalue=int(max(g)),squarefree_phase_classes=len(squaref)))
    return dict(spinor_checks=D,spinor_max_error=spinerr,rank_one_projection_tests=tests,degeneracy=degeneracy,common_period_exists=False,all_system_modes_have_exact_clock_partner=True)
def run():
    return dict(bus=bus_test(),arithmetic=arithmetic(),approximate=approx(),volume_clock=volume_clock(),coupled_lapse=coupled_lapse(),spectral_clock=spectral_clock())
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
