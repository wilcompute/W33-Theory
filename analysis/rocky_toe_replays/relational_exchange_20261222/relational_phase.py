"""Pin a quantum reference cell only, leaving actual frame and reference transitions.
Compute exact induced interaction on its two ternary registers, not the old frame-only penalty."""
from pathlib import Path
import numpy as np,json,collections,itertools,math
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh
ns={'__file__':__file__}
exec(Path(__file__).with_name('relational_hamiltonian.py').read_text().split('# exact all-coupling gap:')[0],ns)
R,V,flags,idx,cells,F,orth= [ns[k] if k in ns else None for k in ['R','V','flags','idx','cells','F','orth']]
# find the two D4 supports from frame pairs sharing 4 lines
C0=sorted(cells[0])
def orthto(mask):
    b=(1<<120)-1
    # derive orth mask from standalone source
    os=ns['ns']['orth']
    while mask:
        z=mask&-mask;mask^=z;b&=os[z.bit_length()-1]
    return b
common=next(F[a]&F[b] for a,b in itertools.combinations(C0,2) if (F[a]&F[b]).bit_count()==4)
C=orthto(common);D=orthto(C);X=sorted({F[f]&C for f in C0});Y=sorted({F[f]&D for f in C0});assert len(X)==len(Y)==3
fi={f:i for i,f in enumerate(F)}
P=[idx[(fi[x|y],0)] for x in X for y in Y];N=len(flags);Z=R+V
assert np.all(np.asarray(Z.sum(axis=1)).ravel()==10)
def run(x,y,K=10):
    v0=np.zeros(N,dtype=np.int64);v0[P]=np.outer(x,y).ravel()
    norm=int(v0@v0);vs=[v0];E=[0]
    for n in range(1,K+1):
        assert 10*int(np.max(np.abs(vs[-1])))*9<2**62
        Av=Z@vs[-1];val=int(-v0@Av);assert val%norm==0;En=val//norm;E.append(En)
        assert np.array_equal(Av[P]+En*v0[P],np.zeros(9,dtype=np.int64))
        assert 10*int(np.max(np.abs(vs[-1])))+sum(abs(E[k])*int(np.max(np.abs(vs[n-k]))) for k in range(1,n+1)) < 2**62
        for k in range(1,n+1):Av+=E[k]*vs[n-k]
        Av[P]=0;vs.append(Av)
    return E
E00=run([1,1,1],[1,1,1]);E01=run([1,1,1],[1,-1,0]);E11=run([1,-1,0],[1,-1,0]);D=[a+c-2*b for a,b,c in zip(E00,E01,E11)]
assert D[:5]==[0,0,0,0,-108]
# numerical full isolated band; exact symmetry explains degeneracy.
pot=np.ones(N);pot[P]=0
res=[]
for k in (.01,.02,.04):
    e,u=eigsh(diags(pot)-k*Z,k=14,ncv=90,which='SA',tol=1e-10)
    order=np.argsort(e);e=e[order];u=u[:,order]
    assert np.ptp(e[1:5])<1e-8 and np.ptp(e[5:9])<1e-8
    d=float(e[0]+np.mean(e[5:9])-2*np.mean(e[1:5]))
    res.append({'kappa_over_lambda':k,'D':d,'leading_ratio':d/(-108*k**4),'band_gap':float(e[9]-e[8]),'cell_weight':float(np.sum(u[P,:9]**2)/9)})
print(json.dumps({'selected_flags':P,'energies':[E00,E01,E11],'nonadditive_phase_series':D,'full_numerical':res},indent=2))
