"""Spacetime Villain monopole tails and exact conditional photon comparator."""
import itertools as it, json, math
import numpy as np
from scipy.special import logsumexp

def complex_cells(dim,L=None):
    cells=[]
    for k in range(dim+1):
        row=[]
        for dirs in it.combinations(range(dim),k):
            ran=[range(L) if L else range(1 if a in dirs else 2) for a in range(dim)]
            row += [(dirs,x) for x in it.product(*ran)]
        cells.append(row)
    ds=[]
    for k in range(dim):
        index={c:i for i,c in enumerate(cells[k])}
        d=np.zeros((len(cells[k+1]),len(cells[k])),dtype=int)
        for i,(dirs,x) in enumerate(cells[k+1]):
            for j,a in enumerate(dirs):
                rest=dirs[:j]+dirs[j+1:]; xp=list(x); xp[a]+=1
                if L: xp[a]%=L
                s=(-1)**j
                d[i,index[(rest,tuple(xp))]]+=s
                d[i,index[(rest,x)]]-=s
        ds.append(d)
    return cells,ds

def checks():
    rng=np.random.default_rng(127)
    periodic=[]
    for L in (2,3):
        cells,ds=complex_cells(4,L); a,b,c=ds[1:]
        assert not np.any(b@a) and not np.any(c@b)
        eig=np.linalg.eigvalsh(b@b.T); norm=float(eig[-1]); assert norm<=16+1e-9
        P=np.eye(len(cells[2]))-a@np.linalg.pinv(a)
        assert np.max(abs(b@P-b))<1e-9
        ranks=[int(np.linalg.matrix_rank(d)) for d in ds]
        # H^2(T^4) rank six; d2 sees all other complementary dimensions.
        assert len(cells[2])-ranks[1]-ranks[2]==6
        periodic.append(dict(L=L,counts=list(map(len,cells)),ranks=ranks,operator_norm_sq=norm,h2_rank=6))
    cells,ds=complex_cells(4); a,b,c=ds[1:]; C=b@b.T
    assert np.array_equal(np.sort(np.rint(np.linalg.eigvalsh(C)).astype(int)),[0]+[6]*4+[8]*3)
    # Orient all cubes consistently as boundary faces of the 4-cell.
    signs=c[0]; assert np.all(abs(signs)==1)
    B=np.diag(signs)@b; C=B@B.T
    assert np.all(C.sum(axis=0)==0)
    assert np.linalg.matrix_rank(B)==7
    # Integer cochain image all zero-sum face charges; direct graph edge basis.
    assert np.all((B==1).sum(axis=0)==1) and np.all((B==-1).sum(axis=0)==1)
    m=np.array(list(it.product(range(-2,3),repeat=7)),dtype=np.int16)
    m=np.column_stack([m,-m.sum(axis=1)]); m=m[abs(m[:,-1])<=2]
    G=np.linalg.pinv(C); energies=np.einsum('ni,ij,nj->n',m,G,m)
    probes=[np.eye(8)[0],np.eye(8)[0]-np.eye(8)[1],np.ones(8)]
    probes += [rng.integers(-2,3,size=8) for _ in range(50)]
    rows=[]
    for beta in (.3,.7,1.2,2.5,4):
        lw=-2*math.pi**2*beta*energies; logZ=logsumexp(lw); w=np.exp(lw-logZ)
        # cutoff enumeration; tails not used as proof of infinite distribution.
        errors=[]
        for f in probes:
            for t in (.1,1,2):
                actual=logsumexp(lw+t*(m@f))-logZ
                bound=t*t*(f@C@f)/(8*math.pi**2*beta)
                errors.append(actual-bound)
        assert max(errors)<1e-10
        events=[]
        for n in range(1,9):
            inds=np.arange(n); prob=float(w[np.all(m[:,inds]!=0,axis=1)].sum())
            bound=min(1.,(2*math.exp(-math.pi**2*beta/8))**n)
            assert prob<=bound+1e-12
            events.append([n,prob,bound])
        cov=m.T@(w[:,None]*m)
        assert np.linalg.eigvalsh(C/(4*math.pi**2*beta)-cov).min()>-1e-10
        # Full Villain Wilson loop: exactly Gaussian Maxwell factor times
        # current characteristic. Positive dual-theta factor in infinite sum.
        # Here finite current box gives approximation to that factor.
        char=[]
        for face in range(len(a)):
            v=B[:,face]@G
            z=float(w@np.cos(2*math.pi*(m@v)))
            assert -1e-10<z<=1+1e-12
            char.append(z)
        rows.append(dict(beta=beta,logZ=float(logZ),max_mgf_excess=float(max(errors)),events=events,wilson_extra_factor_range=[min(char),max(char)]))
    # Gaussian reciprocal current interaction on the zero harmonic monopole-free box.
    # Each oriented face boundary is an exactly conserved integer current.
    K=np.linalg.pinv(a.T@a); P1=K@(a.T@a)
    checks=[]
    for beta in (.4,1.2,3):
        for _ in range(60):
            i,j=rng.choice(len(a),size=2,replace=False); J=a[i]; H=a[j]
            assert not np.any(ds[0].T@J) and not np.any(ds[0].T@H)
            assert np.max(abs(P1@J-J))<1e-10
            W=lambda q: -q@K@q/(2*beta)
            cross=W(J+H)-W(J)-W(H)
            assert abs(cross+J@K@H/beta)<1e-10
            checks.append(abs(cross))
    # Exact temporal correlation from finite periodic Fourier sum; compare image-summed pole.
    pole=[]
    for L in (4,8,16,32,64,128):
        p=2*math.pi/L; om=2*math.sin(p/2); E=2*math.asinh(om/2)
        T=8*L; nu=2*math.pi*np.arange(T)/T
        beta=2.5
        vals=[]
        for t in (0,1,L//2,L):
            Cn=np.mean(np.cos(t*nu)/(beta*(4*np.sin(nu/2)**2+om**2)))
            exact=(math.exp(-E*t)+math.exp(-E*(T-t)))/(2*beta*math.sinh(E)*(1-math.exp(-E*T)))
            assert abs(Cn-exact)<1e-9
            vals.append(abs(Cn-exact))
        pole.append(dict(L=L,energy=E,speed=E/p,max_residual=max(vals)))
    return dict(periodic=periodic,hypercube_spectrum=[0]+[6]*4+[8]*3,hypercube_enumerated=len(m),gaussian_checks=rows,mgf_checks=len(probes)*3*len(rows),reciprocal_current_checks=len(checks),max_cross_current=float(max(checks)),pole=pole,unoriented_path_threshold=8*math.log(14)/math.pi**2,directed_path_threshold=8*math.log(7)/math.pi**2)
if __name__=='__main__': print(json.dumps(checks(),indent=2))
