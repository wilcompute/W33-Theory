import itertools,json,math
import numpy as np
from scipy.linalg import eigh,expm
from scipy.sparse import csr_matrix,eye
from scipy.integrate import solve_ivp,quad
def ck(x,tol=1e-9): assert np.max(np.abs(x))<tol, np.max(np.abs(x))
def tableaux(shape):
    def gen(rows,seq):
        if rows==shape:
            yield tuple(seq);return
        for i in range(len(shape)):
            if rows[i]<shape[i] and (i==0 or rows[i]<rows[i-1]):
                r=list(rows);r[i]+=1
                yield from gen(tuple(r),seq+[(i,rows[i])])
    return list(gen((0,)*len(shape),[]))
ts=tableaux((4,4,4));N=len(ts);assert N==462
idx={a:i for i,a in enumerate(ts)}
I=eye(N,format='csr');adj=[]
for i in range(11):
    rows=[];cols=[];vals=[]
    for j,T in enumerate(ts):
        a,b=T[i],T[i+1]
        q=(b[1]-b[0])-(a[1]-a[0])
        rows.append(j);cols.append(j);vals.append(1/q)
        if abs(q)>1:
            t=list(T);t[i],t[i+1]=t[i+1],t[i]
            rows.append(idx[tuple(t)]);cols.append(j);vals.append(math.sqrt(1-1/q**2))
    adj.append(csr_matrix((vals,(rows,cols)),shape=(N,N)))
for i,A in enumerate(adj):
    ck((A@A-I).toarray())
    if i<10: ck((A@adj[i+1]@A-adj[i+1]@A@adj[i+1]).toarray())
    for j in range(i+2,len(adj)): ck((A@adj[j]-adj[j]@A).toarray())
sw={}
for a,b in itertools.combinations(range(12),2):
    X=adj[b-1]
    for j in reversed(range(a,b-1)): X=adj[j]@X@adj[j]
    sw[a,b]=X
# original protected blocks (6 qutrits each).
def Hblock(k):
    A=3*I+sum(sw[a,b] for a,b in itertools.combinations(range(k,k+6),2))
    Q=(3*I+sw[k+3,k+4]-sw[k+3,k+5]-sw[k+4,k+5])/2
    return A+Q-I/2,Q
H1,HA=Hblock(0);H2,HB=Hblock(6);H0=H1+H2
z1,z2=sw[0,1],sw[6,7]
# four positive cross bonds, respecting both encoded Z.
V=sum(sw[a,b] for a in [0,1] for b in [6,7])-4*I/3
for A in [HA,HB,z1,z2]: ck((V@A-A@V).toarray());ck((H0@A-A@H0).toarray())
# select actual invariant space H_A=H_B=1/2; use PSD sum kernel.
L,Q=eigh((HA+HB-I).toarray());Q=Q[:,np.abs(L)<1e-9]
nkeep=Q.shape[1]
# branch by Z eigenvalues.
sectors=[]
for za,zb in itertools.product([-1,1],repeat=2):
    A=(2*I-za*z1-zb*z2)
    L,R=eigh(Q.T@(A@Q));R=Q@R[:,np.abs(L)<1e-9]
    h=R.T@(H0@R);v=R.T@(V@R)
    E,U=eigh(h)
    assert abs(E[0])<1e-8 and E[1]>=6-1e-8
    h=np.diag(E);v=U.T@v@U
    ck(v[0,0]);assert np.max(np.abs((h@v[:,0]-6*v[:,0])))<1e-8
    sectors.append((za,zb,h,v))
print('dims',nkeep,[x[2].shape for x in sectors],file=__import__('sys').stderr)
# analytic second-order: -1/12 (5/3+Z_A)(5/3+Z_B)
# M_i sums = M00+M11+M01+M10 = 8/3 + Z−1/3=7/3+Z, actually 8/3−1/3=7/3.
# pair covariance C2(anti)=4/3, C2(sym)=10/3, equal 7/3+Z.
second=[]
for za,zb,h,v in sectors:
    exact=-(7/3+za)*(7/3+zb)/12
    actual=-np.sum(np.abs(v[1:,0])**2/np.diag(h)[1:])
    ck(actual-exact)
    second.append(float(actual))
def levels(g):
    E=[];gaps=[];overlaps=[]
    for za,zb,h,v in sectors:
        eig,U=eigh(h+g*v)
        E.append(float(eig[0]));gaps.append(float(eig[1]-eig[0]));overlaps.append(float(abs(U[0,0])**2))
    return np.array(E),min(gaps),min(overlaps)
signs=np.array([1,-1,-1,1])
surveys=[]
for g in [.005,.01,.02,.05,.1,.2,.4]:
    e,gap,ov=levels(g)
    cond=signs@e
    surveys.append(dict(g=g,energies=e.tolist(),conditional_rate=float(cond),conditional_rate_g2=float(cond/g**2),gap=gap,min_bare_overlap=ov))
assert abs(surveys[0]['conditional_rate_g2']+1/3)<.005
# Actual smooth positive pulse, no external logical gate. Select T by adiabatic conditional phase:
# g(s)=gmax sin²πs and integrate exact eigenenergies. Then phase cond=π.
gate=[]
for gm in [.05,.1,.2,.4]:
    val=quad(lambda s: float(signs@levels(gm*np.sin(np.pi*s)**2)[0]),0,1,epsabs=1e-10)[0]
    T=np.pi/abs(val)
    amps=[];leaks=[];steps=0
    # remove common phase constant (already removed), integrate exact sector matrices.
    for za,zb,h,v in sectors:
        y0=np.zeros(h.shape[0],complex);y0[0]=1
        def rhs(s,y):return -1j*T*(h+gm*np.sin(np.pi*s)**2*v)@y
        # long times at small gm cost; skip exact time integration for gm=.05, bound only.
        if gm<.09:continue
        sol=solve_ivp(rhs,(0,1),y0,rtol=2e-9,atol=2e-11,method='DOP853')
        out=sol.y[:,-1];amps.append(out[0]);leaks.append(float(np.sum(abs(out[1:])**2)));steps+=sol.nfev
    dat=dict(gmax=gm,T=float(T),adiabatic_conditional_phase=np.pi,weyl_gap_bound=6-2*gm*max(np.linalg.norm(v,2) for za,zb,h,v in sectors))
    if amps:
        cond=np.angle(amps[0]*amps[3]/(amps[1]*amps[2]))
        dat.update(max_final_leak=max(leaks),conditional_phase=float(cond),phase_error=abs(abs(cond)-np.pi),integrator_evaluations=steps,success_probability_min=float(min(1,min(abs(x)**2 for x in amps))))
    gate.append(dat)
# Energy gap across ALL irreps follows minmax: full uncoupled H0 gap 1.5 and PVP=0.
# V0=4 cross swaps on 4 physical qutrits has min -2 max4, V=V0-4/3.
def physicalswap(n,a,b):
    D=3**n;ix=np.arange(D).reshape([3]*n).swapaxes(a,b).ravel()
    return csr_matrix((np.ones(D),(ix,np.arange(D))),shape=(D,D))
vp=sum(physicalswap(4,a,b) for a in [0,1] for b in [2,3]).toarray()-4*np.eye(81)/3
ev=np.linalg.eigvalsh(vp)
ck(ev[0]+10/3);ck(ev[-1]-8/3)
for q in surveys:
    g=q['g'];ee=eigh((H0+g*V).toarray(),subset_by_index=(0,4),eigvals_only=True)
    q['global_singlet_gap']=float(ee[4]-ee[3])
    q['all_irrep_gap_lower_bound']=1.5-10*g/3
    q['dressed_detector_max_rejection']=1-q['min_bare_overlap']
for G in gate:
    G['all_irrep_gap_lower_bound']=1.5-10*G['gmax']/3
print(json.dumps(dict(global_singlet_dimension=N,fixed_auxiliary_dimension=nkeep,sector_dims=[len(x[2]) for x in sectors],second_order=second,surveys=surveys,gates=gate),indent=2))
