import numpy as np,itertools,json
from pathlib import Path
from fractions import Fraction
from scipy.linalg import eigh,eigvalsh
from scipy.optimize import minimize_scalar

def fermion(bits,a,b):
    if not (bits>>b)&1:return None
    sign=(-1)**((bits&((1<<b)-1)).bit_count());bits^=1<<b
    if (bits>>a)&1:return None
    sign*=(-1)**((bits&((1<<a)-1)).bit_count());return bits^(1<<a),sign

def model(N,external):
    bs=[sum(1<<j for j in r) for r in itertools.combinations(range(2*N),N)]
    rows=list(itertools.product(bs,range(4) if external else range(1)));ix={r:i for i,r in enumerate(rows)};d=len(rows)
    def spin(k):
        # prefix through site k, static endpoints included if present
        z=np.zeros(d);R=np.zeros((d,d))
        for i,(b,s) in enumerate(rows):
            for x in range(k+1):
                z[i]+=.5*(((b>>(2*x))&1)-((b>>(2*x+1))&1))
                v=fermion(b,2*x,2*x+1)
                if v:R[ix[(v[0],s)],i]+=v[1]
            if external:
                for j,x in [(0,0),(1,N-1)]:
                    if x<=k:
                        z[i]+=((s>>j)&1)-.5
                        if not ((s>>j)&1): R[ix[(b,s|(1<<j))],i]+=1
        return np.diag(z*z)+(R@R.T+R.T@R)/2,z
    C,z=spin(N-1);sel=np.where(z==0)[0];vals,V=eigh(C[np.ix_(sel,sel)]);P=np.zeros((d,np.count_nonzero(vals<1e-9)));P[sel,:]=V[:,vals<1e-9]
    E=sum(spin(k)[0]/2 for k in range(N-1))
    mass=np.diag([sum((-1)**x*(((b>>(2*x))&1)+((b>>(2*x+1))&1)) for x in range(N)) for b,s in rows])
    hop=np.zeros((d,d))
    for i,(b,s) in enumerate(rows):
        for x in range(N-1):
            for c in range(2):
                for a,bb in [(2*x+c,2*(x+1)+c),(2*(x+1)+c,2*x+c)]:
                    v=fermion(b,a,bb)
                    if v:hop[ix[(v[0],s)],i]-=v[1]
    assert np.max(abs(C@hop-hop@C))<1e-10
    assert np.max(abs(C@E-E@C))<1e-10
    assert np.max(abs(P.T@C@P))<1e-10
    return [P.T@h@P for h in (E,mass,hop)],P,rows,(E,mass,hop)

def run(N):
    (E,M,T),P,rows,full=model(N,True);(E0,M0,T0),_,_,_=model(N,False)
    m0=(N-1)*3/16
    # identify unmixed string (all odd sites double) and screened (one at endpoints, rest same)
    fstr=sum(3<<(2*x) for x in range(1,N,2));fscr=(fstr&~(3<<(2*(N-1))))|(1<<(2*(N-1)))|1
    occ=lambda b:[((b>>(2*x))&1)+((b>>(2*x+1))&1) for x in range(N)]
    os=occ(fstr);ot=occ(fscr)
    S=P.T@np.diag([float(occ(b)==os) for b,s in rows])@P
    R=P.T@np.diag([float(occ(b)==ot) for b,s in rows])@P
    # physical string subspace is one dimensional; fully screened unique lowest E within endpoint occupancy.
    sv,sp=eigh(S);psi=sp[:,-1];assert abs(sv[-1]-1)<1e-10
    rv,rp=eigh(R);Q=rp[:,rv>1-1e-9];ee,U=eigh(Q.T@E@Q);scr=Q@U[:,0]
    assert abs(psi@E@psi-3*(N-1)/8)<1e-9
    assert abs(scr@E@scr)<1e-9
    assert abs(scr@M@scr-psi@M@psi-2)<1e-9
    def H(m,h):return E+m*M+h*T
    vals=eigvalsh(H(m0,0));assert abs(vals[1]-vals[0])<1e-9
    # Leading offdiagonal perturbation in degenerate source subspace.
    H0=H(m0,0);vv,UU=eigh(H0);Q=UU[:,vv>vv[0]+1e-9];Rres=(Q/(vv[0]-vv[vv>vv[0]+1e-9]))@Q.T
    W=T.copy();orders=[]
    for order in range(1,N):
        orders.append(float(abs(scr@W@psi)))
        W=W@Rres@T
    assert max(orders[:-1],default=0.)<1e-8
    # Exact rational leading path amplitude in the original integer spin/Fock basis.
    # H0*16 has integer entries and integer singlet eigenvalues.
    Ef,Mf,Tf=full
    Bf=16*(Ef+m0*Mf-vv[0]*np.eye(len(Ef)))
    Bi=np.rint(Bf).astype(int);Ti=np.rint(Tf).astype(int)
    assert np.max(abs(Bf-Bi))<1e-8 and np.max(abs(Tf-Ti))<1e-12
    roots=sorted(set(np.rint(16*(vv-vv[0])).astype(int)))
    assert np.max(abs(16*(vv-vv[0])-np.rint(16*(vv-vv[0]))))<1e-8
    sv0=np.rint(P@psi*np.sqrt(2)).astype(int);rv0=np.rint(P@scr*2).astype(int)
    assert np.max(abs(P@psi*np.sqrt(2)-sv0))<1e-8 and np.max(abs(P@scr*2-rv0))<1e-8
    def matvec(A,v):
        return [sum((int(A[i,j])*v[j] for j in np.flatnonzero(A[i])),Fraction(0)) for i in range(len(v))]
    def factor(v,b):
        return [a-b*c for a,c in zip(matvec(Bi,v),v)]
    def resolvent(v):
        # Verify the exact rational vector has support only on this spectral polynomial.
        w=v
        for b in roots:w=factor(w,b)
        assert not any(w)
        out=[Fraction(0)]*len(v)
        for b in roots:
            if b==0:continue
            w=v
            denominator=1
            for c in roots:
                if c==b:continue
                w=factor(w,c);denominator*=int(b-c)
            fac=Fraction(-16,int(b)*denominator)
            out=[a+fac*x for a,x in zip(out,w)]
        return out
    vv1=[Fraction(int(a)) for a in sv0];exact=[]
    for order in range(1,N):
        vv1=matvec(Ti,vv1)
        exact.append(sum((int(a)*b for a,b in zip(rv0,vv1)),Fraction(0)))
        if order<N-1:vv1=resolvent(vv1)
    assert not any(exact[:-1])
    assert abs(abs(float(exact[-1]))/(2*np.sqrt(2))-orders[-1])<1e-10
    scans=[]
    for h in (.2,.1,.05,.025,.0125):
        def gap(m):
            v=eigvalsh(H(m,h),subset_by_index=[0,1]);return v[1]-v[0]
        opt=minimize_scalar(gap,bounds=(max(.001,m0-.2),m0+.2),method='bounded',options={'xatol':1e-13})
        m=opt.x;v,V=eigh(H(m,h));gapv=v[1]-v[0]
        vacuum=eigvalsh(E0+m*M0+h*T0)[0]
        # evolve string through inverse-gap time, dynamic screening prob
        u=V.T@psi;scramp=scr@V
        time=np.pi/gapv
        prob=abs(np.dot(scramp,u*np.exp(-1j*(v-v[0])*time)))**2
        scans.append(dict(h=h,crossing_mass=float(m),gap=float(gapv),scaled_gap=float(gapv/h**(N-1)),source_energy=float(v[0]-vacuum),screening_probability=float(prob),half_period=float(time)))
    # direct h0 source potential at two m values
    static=[]
    for m in (m0/2,m0*2):
        a=eigvalsh(H(m,0))[0]-eigvalsh(E0+m*M0)[0]
        assert abs(a-min(3*(N-1)/8,2*m))<1e-9
        static.append(dict(m=m,potential=float(a)))
    return dict(N=N,links=N-1,source_singlet_dimension=len(E),neutral_singlet_dimension=len(E0),m_cross_bare=m0,scans=scans,static=static,offdiag_perturbation=orders,predicted_gap_coeff=2*orders[-1],exact_scaled_numerators=[str(abs(x)) for x in exact])
if __name__=='__main__':
    out=[run(N) for N in (2,4)]
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS')
    for x in out:print(x['N'],x['source_singlet_dimension'],x['scans'][-2:])
