"""Affine E8 Cartan carrier coupled to a reciprocal compact U(1) ladder.
Replay with OPENBLAS_NUM_THREADS=1 python photon.py.
Physical one-cluster subspaces: exactly one occupied site, with N=3 or N=2
and a co-moving unit-charge record in the corrected N=2 sector.
"""
import itertools as it, json, math
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh,expm_multiply

def mx(x):return float(np.max(np.abs(x)))
def sq(x):return float(np.vdot(x,x).real)
def check(x,tol=2e-10):assert mx(x)<tol,mx(x)
def fid(x,y):return float(abs(np.vdot(x,y))**2/(sq(x)*sq(y)))

# Actual affine line code on nine 3x3 orbitals, signed determinant basis.
pts=list(it.product(range(3),repeat=2));ix={x:i for i,x in enumerate(pts)}
dirs=[d for d in pts if any(d) and next(x for x in d if x)!=2]
b={n:list(it.combinations(range(9),n)) for n in (2,3)}
ib={n:{x:i for i,x in enumerate(b[n])} for n in b}
C=np.zeros((84,4))
for j,d in enumerate(dirs):
    unused=set(range(9))
    while unused:
        p=pts[min(unused)]
        line=[ix[tuple((p[k]+i*d[k])%3 for k in range(2))] for i in range(3)]
        sign=(-1)**sum(line[a]>line[z] for a,z in it.combinations(range(3),2))
        C[ib[3][tuple(sorted(line))],j]=sign/np.sqrt(3)
        unused.difference_update(line)
A=np.zeros((9,36,84))
for j,s in enumerate(b[3]):
    for i,a in enumerate(s):A[a,ib[2][s[:i]+s[i+1:]],j]=(-1)**i
D=np.concatenate([np.sqrt(3)*a@C for a in A],axis=1)
check(D.T@D-np.eye(36));check(D@D.T-np.eye(36))
def controls(h):
    H2=D@np.kron(np.eye(9),h)@D.T
    H3=sum(a.T@H2@a for a in A)/3
    check(H3@C-C@h)
    for a in A:check(H2@a@C-a@C@h)
    return H2,H3

# The signs of intersite N-particle transfer can be chosen consistently on
# the one-cluster sector by using c†_(y,i1)...c†_(y,iN)c_(x,iN)...c_(x,i1).
# Verify explicitly using global Fock action for both orientations, all basis determinants.
def apply_fermion(state,i,creation):
    if creation==(i in state):return None,0
    sign=(-1)**sum(x<i for x in state)
    return tuple(sorted((*state,i))) if creation else tuple(x for x in state if x!=i),sign
transfer_tests=0
for N in (2,3):
    for x,y in ((0,1),(1,0),(0,5),(5,0),(2,4),(4,2)):
        for I in b[N]:
            st=tuple(9*x+i for i in I);sign=1
            for i in I:st,s=apply_fermion(st,9*x+i,False);sign*=s
            for i in I[::-1]:st,s=apply_fermion(st,9*y+i,True);sign*=s
            assert st==tuple(9*y+i for i in I) and sign==1
            transfer_tests+=1

# 3x2 open ladder, links directed in positive coordinate directions.
xyz=list(it.product(range(3),range(2)));vi={x:i for i,x in enumerate(xyz)}
edges=[];ei={}
for x in xyz:
    for k in range(2):
        y=list(x);y[k]+=1;y=tuple(y)
        if y in vi:ei[(vi[x],vi[y])]=len(edges);edges.append((vi[x],vi[y]))
G=np.zeros((6,7),int)
for l,(x,y) in enumerate(edges):G[x,l]=1;G[y,l]=-1
p=np.zeros((6,7),int);tree=[]
for x in xyz[1:]:
    k=max(i for i,v in enumerate(x) if v);z=list(x);z[k]-=1;z=tuple(z)
    l=ei[vi[z],vi[x]];tree.append(l);p[vi[x]]=p[vi[z]];p[vi[x],l]+=1
chords=[l for l in range(7) if l not in tree]
B=np.zeros((7,2),int)
for i,l in enumerate(chords):
    x,y=edges[l];B[:,i]=p[x]-p[y];B[l,i]+=1
assert np.array_equal(B[chords],np.eye(2)) and not np.any(G@B)
plaq=[]
for i in range(2):
    f=np.zeros(7,int)
    for x,y,s in [((i,0),(i+1,0),1),((i+1,0),(i+1,1),1),((i,1),(i+1,1),-1),((i,0),(i,1),-1)]:
        f[ei[vi[x],vi[y]]]=s
    assert not np.any(G@f);plaq.append(f[chords])
paths=[]
for steps in [(0,0,1),(0,1,0),(1,0,0)]:
    x=[0,0];ls=[]
    for k in steps:
        y=x.copy();y[k]+=1;ls.append(ei[vi[tuple(x)],vi[tuple(y)]]);x=y
    paths.append(ls)

# In each source sector E=Q p_x+B n, where fixed -Q is at vertex 0.
# Positive E divergence convention gives G E = Q(e_0-e_x).
# Magnetic translations shift the compact integer cycles, no wrap at cutoffs.
def setup(M,K,e=.2,h=.7):
    rows=np.array(list(it.product(range(-M,M+1),repeat=2)),int);ri={tuple(n):i for i,n in enumerate(rows)}
    n=len(rows);E=rows@B.T
    def shift(d):
        a=[];b=[]
        for i,z in enumerate(rows):
            j=ri.get(tuple(z+d))
            if j is not None:a.append(j);b.append(i)
        return sp.csr_matrix((np.ones(len(a)),(a,b)),shape=(n,n))
    W=[shift(v) for v in plaq];V=sum((-K/2)*(s+s.T) for s in W)
    H0=sp.diags(e*np.sum(E*E,axis=1)/2)+V
    if K==0:
        psi=np.zeros(n);psi[n//2]=1.;ev=0.
    else:
        ev,vec=eigsh(H0,k=1,which='SA',v0=np.ones(n),tol=1e-12)
        psi=vec[:,0];psi*=np.sign(psi[n//2]);ev=float(ev[0])
    return rows,E,shift,V,psi,ev,h,e

# Independent, noncommuting logical scattering potentials at different vertices.
X=np.zeros((4,4));X[0,1]=X[1,0]=1;X[2,3]=X[3,2]=1
Z=np.diag([1.,-1.,1.,-1.])
Y=1j*Z@X
hs=[.18*X,.22*Z,.15*Y,-.11*X,.25*Y,.32*Z]
assert mx(hs[0]@hs[1]-hs[1]@hs[0])>.07
h2,h3=zip(*(controls(x) for x in hs));h2=list(h2);h3=list(h3)

def sector(data,Q,logical=True,do_controls=True):
    rows,E,shift,V,psi,ev,h,e=data;n=len(rows)
    local=[sp.diags(e*np.sum((E+Q*v)**2,axis=1)/2)+V for v in p]
    for v in p:assert np.all((E+Q*v)@G.T==Q*(G@v))
    shifts=[]
    for l,(x,y) in enumerate(edges):
        c=Q*(p[x]-p[y]);c[l]+=Q;v=c[chords]
        assert np.array_equal(B@v,c) and not np.any(G@c)
        shifts.append(shift(v))
    blocks=[[None]*6 for _ in range(6)]
    for i in range(6):blocks[i][i]=local[i]
    for l,(x,y) in enumerate(edges):blocks[y][x]=-h*shifts[l];blocks[x][y]=-h*shifts[l].T
    mot=sp.bmat(blocks,format='csr')
    def full(ctrl):
        r=ctrl[0].shape[0];H=sp.kron(mot,sp.eye(r),format='csr')
        if do_controls:H+=sp.block_diag([sp.kron(sp.eye(n),sp.csr_matrix(m),format='csr') for m in ctrl],format='csr')
        return H
    vs=[]
    for P in paths:
        z=psi.copy()
        for l in P:z=shifts[l]@z
        vs.append(z)
    gram=np.array(vs)@np.array(vs).T;g=gram.sum()/36
    if logical:return full(hs),mot,gram,vs,shifts
    return full(h3),full(h2),mot

def run(M,K):
    data=setup(M,K);rows,E,shift,V,psi,ev,h,e=data;n=len(rows)
    start=np.zeros((6*n,4),complex);ls=np.array([1,1j,1,0])/np.sqrt(3);start[:n]=psi[:,None]*ls
    out={'M':M,'K':K,'cycle_dim':n,'neutral_energy':ev,'charges':{}}
    results={}
    for Q in (2,3):
        H,mot,gram,vs,shifts=sector(data,Q);unit=ev
        vec=expm_multiply(-1j*.025*H,start.ravel()).reshape(6*n,4)
        small=vec[5*n:];g=sum(vs);theory=np.outer(g,ls)
        coeff=float(gram.sum()/36)
        # Compare open-path Gram to the direct closed shift U_loop^Q.
        chord_paths=[]
        for P in paths:
            f=np.zeros(7,int);f[P]=Q;chord_paths.append((f-Q*p[-1])[chords])
        Werr=max(abs(gram[i,j]-np.vdot(psi,shift(chord_paths[j]-chord_paths[i])@psi).real)
                 for i,j in it.combinations(range(3),2))
        scaled=sq(small)/(.025*h)**6
        # Higher order error is small for the displayed coupling.
        assert abs(scaled-coeff)<.004,(scaled,coeff)
        assert fid(small,theory)>.985
        # finite-time trajectory, actual electric energy and Wilson backaction
        long=expm_multiply(-1j*2.0*H,start.ravel()).reshape(6,n,4)
        accepted=long[-1];prob=sq(accepted)
        en=float(np.sum(abs(accepted)**2*np.sum((E+Q*p[-1])**2,axis=1)[:,None])*e/(2*prob))
        wil=[]
        for q in plaq:wil.append(float(np.vdot(accepted,shift(q)@accepted).real/prob))
        result=dict(gram=gram.tolist(),coefficient=coeff,direct_closed_shift_residual=float(Werr),gauss_basis_checks=6*n,small_time_scaled=scaled,
                    conditional_fidelity=fid(small,theory),target_probability_t2=prob,
                    conditional_electric_t2=en,conditional_wilsons_t2=wil,
                    logical_reduced_purity_t2=float(np.trace((long.reshape(-1,4).conj().T@long.reshape(-1,4))@
                    (long.reshape(-1,4).conj().T@long.reshape(-1,4))).real),
                    unconditioned_position_probabilities_t2=np.sum(abs(long)**2,axis=(1,2)).tolist())
        out['charges'][str(Q)]=result;results[Q]=long
    out['charge_probability_difference_t2']=abs(out['charges']['2']['target_probability_t2']-out['charges']['3']['target_probability_t2'])
    out['neutral_wilsons']=[float(np.vdot(psi,shift(q)@psi).real) for q in plaq]
    out['field_update_absolute_delta_t2']=max(abs(x-y) for x,y in zip(out['neutral_wilsons'],out['charges']['3']['conditional_wilsons_t2']))
    return out

def loss_replay(M,K):
    data=setup(M,K);rows,E,shift,V,psi,ev,h,e=data;n=len(rows);N=6*n
    H3,H2,mot=sector(data,3,logical=False)
    L3,_,_,_,_=sector(data,3);L2bare,_,_,_,_=sector(data,2)
    ls=np.array([1,1j,1,0])/np.sqrt(3)
    start=np.zeros((N,4),complex);start[:n]=psi[:,None]*ls
    phys=start@C.T
    T=1.1
    ideal=expm_multiply(-1j*T*L3,start.ravel()).reshape(N,4)
    actual=expm_multiply(-1j*T*H3,phys.ravel()).reshape(N,84)
    physical_error=mx(actual-ideal@C.T)
    check(physical_error)
    # Check actual physical replay at all 9 orbital losses and 3 times.
    maxerr=0.;decodedfid=1.;barefid=1.
    for tau in (0.,.35,.8):
        m=expm_multiply(-1j*tau*H3,phys.ravel()).reshape(N,84) if tau else phys
        for a,Aa in enumerate(A):
            lost=np.sqrt(3)*m@Aa.T
            assert abs(sq(lost)-1)<4e-12
            moved=expm_multiply(-1j*(T-tau)*H2,lost.ravel()).reshape(N,36)
            target=np.sqrt(3)*(ideal@C.T)@Aa.T
            maxerr=max(maxerr,mx(moved-target))
            decoded=(moved@D).reshape(N,9,4)
            decodedfid=min(decodedfid,fid(decoded[:,a,:],ideal))
            check(decoded[:,[j for j in range(9) if j!=a],:])
        # at loss time 0 and origin, a charge record parked at origin makes remaining charge Q2.
        if tau==0:
            bare=expm_multiply(-1j*T*L2bare,start.ravel()).reshape(N,4)
            barefid=fid(bare,ideal) # gauge-coordinate encoding comparison only, NOT gauge-sector overlap
    check(maxerr)
    # Spatially resolved loss: unobserved record makes a dephased position mixture.
    # Fidelity to pure evolved joint state = sum_x p_x^2 (later common dynamics cancel).
    tau=.8
    m=expm_multiply(-1j*tau*L3,start.ravel()).reshape(6,n,4)
    probs=np.sum(abs(m)**2,axis=(1,2));dephase=float(probs@probs)
    assert dephase<.95
    return dict(M=M,K=K,physical_sector_dims=[H3.shape[0],H2.shape[0]],transfer_checks=transfer_tests,
                loss_checks=27,loss_intertwining_residual=maxerr,physical_no_loss_residual=physical_error,
                worst_decoded_fidelity=decodedfid,parked_charge_coordinate_fidelity=barefid,
                loss_position_probabilities=probs.tolist(),position_dephase_fidelity=dephase)

if __name__=='__main__':
    runs=[run(M,K) for M,K in [(7,0.),(7,1.),(7,4.),(11,4.),(15,4.)]]
    loss=loss_replay(5,1.)
    phase=np.linspace(0,2*np.pi,721);q2=(2+2*np.cos(2*phase))/4;q3=(2+2*np.cos(3*phase))/4
    assert abs(q2[360]-1)<1e-14 and abs(q3[360])<1e-14
    result=dict(two_arm_fixed_holonomy_pi=dict(charge2=float(q2[360]),charge3=float(q3[360]),operator_norm_difference=2),graph=dict(vertices=len(xyz),links=len(edges),cycle_rank=2,shortest_paths=paths),
                runs=runs,loss=loss)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',json.dumps(loss,indent=2))
    for r in runs:
        print(r['M'],r['K'],[(q,d['coefficient'],d['target_probability_t2'],d['conditional_electric_t2']) for q,d in r['charges'].items()],r['field_update_absolute_delta_t2'])
