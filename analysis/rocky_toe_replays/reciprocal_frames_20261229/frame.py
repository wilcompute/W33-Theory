"""Reciprocal SU(5) determinant/real-frame exchange, finite exact tests.
Run: OPENBLAS_NUM_THREADS=1 python frame.py
"""
import itertools as it
import json
import numpy as np

d=5
F=list(it.combinations(range(d),2))
B=list(it.combinations_with_replacement(range(d),2))
def generators(basis,fermion):
    n=len(basis); M=np.zeros((d,d,n,n))
    for j,occ in enumerate(basis):
        for a,b in it.product(range(d),repeat=2):
            if b not in occ: continue
            if fermion:
                p=occ.index(b); rem=list(occ); rem.pop(p)
                if a in rem:continue
                r=sum(v<a for v in rem); rem.insert(r,a)
                M[a,b,basis.index(tuple(rem)),j]=(-1)**(p+r)
            else:
                rem=list(occ); rem.remove(b)
                amp=np.sqrt(occ.count(b)*(rem.count(a)+1))
                rem.append(a); rem.sort()
                M[a,b,basis.index(tuple(rem)),j]=amp
    return M
EF,EB=generators(F,True),generators(B,False)
def exchange(A,B):
    Q=sum(np.kron(A[a,b],B[b,a]) for a,b in it.product(range(d),repeat=2))
    return Q
Qff,Qfb,Qbb=exchange(EF,EF),exchange(EF,EB),exchange(EB,EB)
Hff=2*np.eye(100)-Qff
Hfb=2*np.eye(150)-Qfb
Hbb=4*np.eye(225)-Qbb
def spectrum(A):
    e=np.linalg.eigvalsh(A); vals=np.round(e,9)
    return [[float(v),int(sum(vals==v))] for v in np.unique(vals)]
spec=[spectrum(H) for H in (Hff,Hfb,Hbb)]
assert spec==[[[0.,50],[2.,45],[6.,5]],[[0.,105],[4.,45]],[[0.,70],[4.,105],[6.,50]]],spec
# Commutators verify U(5) and covariance generators, not numerical random rotation alone.
res=0
for E in (EF,EB):
    for a,b,c,e in it.product(range(d),repeat=4):
        R=E[a,b]@E[c,e]-E[c,e]@E[a,b]-(E[a,e] if b==c else 0)+(E[c,b] if a==e else 0)
        res=max(res,np.max(abs(R)))
assert res<1e-12
# Test exact kernel on arbitrary rotating determinant W and its spin-one low-band.
rng=np.random.default_rng(291229)
annih=0
for _ in range(50):
    W=np.linalg.qr(rng.normal(size=(5,2))+1j*rng.normal(size=(5,2)))[0]
    f=np.array([np.linalg.det(W[[a,b]]) for a,b in F])
    X=np.zeros((len(B),3),complex)
    x,y=W.T
    for r,(a,b) in enumerate(B):
        if a==b:X[r]=[x[a]**2,np.sqrt(2)*x[a]*y[a],y[a]**2]
        else:X[r]=[np.sqrt(2)*x[a]*x[b],x[a]*y[b]+x[b]*y[a],np.sqrt(2)*y[a]*y[b]]
    annih=max(annih,np.max(abs(Hff@np.kron(f,f))),np.max(abs(Hfb@np.kron(f[:,None],X))))
    assert np.max(abs(X.conj().T@X-np.eye(3)))<1e-12
assert annih<1e-12
# Local basis construction, signs from canonical wedge ordering.
f0=F.index((0,1)); b0=B.index((0,0))
# Using E_mu,a on base fixes the phase consistently across all sites.
local={}
blocks={}
for mu in range(2,5):
    fs0=EF[mu,0][:,f0];fs1=EF[mu,1][:,f0]
    bs=EB[mu,0][:,b0]/np.sqrt(2); bflip=EB[1,0][:,b0]/np.sqrt(2)
    f0v=np.eye(10)[:,f0]; b0v=np.eye(15)[:,b0]
    z=np.column_stack([np.kron(fs0,b0v),np.kron(f0v,bs),np.kron(fs1,bflip)])
    R=z.T@Hfb@z
    assert np.max(abs(Hfb@z-z@R))<1e-12
    assert np.max(abs(Hfb@np.kron(fs1,b0v)))<1e-12
    assert np.max(abs(Hfb@np.kron(f0v,bflip)))<1e-12
    assert np.max(abs(np.linalg.eigvalsh(R)-np.array([0,0,4])))<1e-12
    blocks[mu]=R
    for fs in (fs0,fs1):
        v=np.column_stack([np.kron(fs,f0v),np.kron(f0v,fs)])
        E=np.array([[1,-1],[-1,1.]])
        assert np.max(abs(Hff@v-v@E))<1e-12
    for bsx in (bs,bflip):
        v=np.column_stack([np.kron(bsx,b0v),np.kron(b0v,bsx)])
        assert np.max(abs(Hbb@v-v@(2*E)))<1e-12
    local[str(mu)]=R.tolist()
# General exact one-defect graph matrix. x: F up-hole, y: B high excitation,
# z_ij: F down-hole at i and B flip at j (spin spectator).
def lap(n,edges):
    L=np.zeros((n,n))
    for i,j in edges:
        L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1;L[j,j]+=0
    return L
def sector(L,g,Jb):
    n=len(L); I=np.eye(n)
    H=np.zeros((2*n+n*n,2*n+n*n))
    H[:n,:n]=L
    H[n:2*n,n:2*n]=2*Jb*L
    H[2*n:,2*n:]=np.kron(L,I)+2*Jb*np.kron(I,L)
    for i in range(n):
        ix=[i,n+i,2*n+i*n+i]
        H[np.ix_(ix,ix)]+=g*blocks[2]
    return H
checks=[]
# SU2 lowering of down-hole vectors gives exact eigenvalues:
# S_- acting on down-hole F creates minus up-hole F and sum of B flips;
# sign from generator identity [E_10,E_mu,1]=-E_mu,0
for n in (4,7,13,23):
    L=lap(n,[(i,(i+1)%n) for i in range(n)])
    for g in (.2,1.,4.):
        for Jb in (0,.25,.5):
            H=sector(L,g,Jb)
            vals,v=np.linalg.eigh(L)
            err=0.
            for j,e in enumerate(vals):
                w=np.concatenate([-v[:,j],np.zeros(n),np.kron(v[:,j],np.ones(n)*np.sqrt(2))])
                w/=np.linalg.norm(w)
                err=max(err,np.linalg.norm(H@w-e*w))
            assert err<1e-10
            es=np.linalg.eigvalsh(H)
            assert es[0]>-1e-10
            checks.append(float(err))
# Actual reciprocal creation of B excitations from F wavepacket at a site.
# e^(-i H t) in sector gives finite carrier backaction and conservation.
n=7;L=lap(n,[(i,(i+1)%n) for i in range(n)])
H=sector(L,.7,0);ev,V=np.linalg.eigh(H)
v0=np.eye(len(H))[:,0]; out=[]
for t in (0.,.25,.5,1.,2.,4.):
    w=V@(np.exp(-1j*t*ev)*(V.T@v0))
    probs=[float(np.sum(abs(w[s])**2)) for s in (slice(0,n),slice(n,2*n),slice(2*n,None))]
    assert abs(sum(probs)-1)<1e-12
    out.append([t,*probs])
assert max(r[2] for r in out)>.01
# Exact (one branch) dispersion and quadratic scaling on rings.
rows=[]
for n in (16,32,64,128,256,512,1024,4096):
    p=2*np.pi/n;e=2-2*np.cos(p)
    rows.append([n,e,e/p**2,e/p])
assert abs(rows[-1][2]-1)<1e-6 and rows[-1][3]<.002
# Spin-2 representation obstruction: equivariant decomposition of Hom(C2,C3) 
# if SU2 rotates input as spin-1/2.  All possible SU2 representations on complement dim3.
# In doubled spin notation, tensor j with spin1/2 gives j±1/2 (discard negative).
def tensorhalf(s): return [x for x in (s-1,s+1) if x>=0]
partitions=[[2],[1,0],[0,0,0]]
dec=[[s for p in par for s in tensorhalf(p)] for par in partitions]
assert all(4 not in v for v in dec)
assert tensorhalf(3)==[2,4] # minimal dimension4 complement
# Conjugate-record duplex: exact pair operator and coherent-state symbol.
QC=sum(np.kron(EF[a,b],EF[a,b]) for a,b in it.product(range(d),repeat=2))
Hc=8*np.eye(100)-QC
pair_spec=spectrum(Hc)
assert pair_spec==[[0.,1],[5.,24],[8.,75]],pair_spec
singlet=np.eye(10).reshape(-1)/np.sqrt(10)
assert np.linalg.norm(Hc@singlet)<1e-12
def coherent(Z):
    vals,vec=np.linalg.eigh(np.eye(2)-Z.conj().T@Z)
    W=np.vstack([(vec*np.sqrt(vals))@vec.conj().T,Z])
    f=np.array([np.linalg.det(W[[a,b]]) for a,b in F])
    return W,f
symres=0.;curv=[]
for _ in range(24):
    Z=(rng.normal(size=(3,2))+1j*rng.normal(size=(3,2)))*.15
    Y=(rng.normal(size=(3,2))+1j*rng.normal(size=(3,2)))*.15
    W,f=coherent(Z);V,g=coherent(Y)
    phi=np.kron(f,g.conj())
    val=float(np.real(phi.conj()@Hc@phi))
    target=8-np.linalg.norm(W.conj().T@V)**2
    symres=max(symres,abs(val-target))
    A=(rng.normal(size=(3,2))+1j*rng.normal(size=(3,2)))
    C=(rng.normal(size=(3,2))+1j*rng.normal(size=(3,2)))
    for eps in (.001,.0001):
        Wa,fa=coherent(eps*A);Wc,fc=coherent(eps*C)
        e=8-np.linalg.norm(Wa.conj().T@Wc)**2
        delta=np.linalg.norm(A-C)**2
        curv.append([eps,float(abs((e-6)/(eps**2)-delta))])
assert symres<1e-12
# Frequencies of coherent chart linearization with opposite Berry forms:
# i dot Z=(e+g)Z-g Y, -i dot Y=(e+g)Y-g Z.
# q=(Z+Y)/sqrt2, r=(Z-Y)/sqrt2 => i dot q=e+2g times r.
freq=[]
for n in (16,32,64,128,256,1024):
    k=2*np.pi/n;e=2-2*np.cos(k)
    for G in (.3,1.,3.):
        H=np.array([[e+G,-G],[G,-e-G]])
        e0=np.linalg.eigvals(H)
        omega=np.sqrt(e*(e+2*G))
        assert np.max(abs(np.sort(e0)-[-omega,omega]))<1e-11
        freq.append([n,G,omega,omega/k,float(omega/np.sqrt(2*G)/k)])
print(json.dumps(dict(spectra=spec,covariance_residual=float(res),random_rotated_kernel_checks=50,max_kernel_residual=float(annih),local_blocks=local,graph_cases=len(checks),graph_residual=max(checks),dispersion_rows=rows,dynamical_backreaction_rows=out,complement_spin_decomposition_twice_j=dec,minimal_spin2_complement_twice_j=tensorhalf(3),conjugate_pair_spectrum=pair_spec,pair_symbol_residual=symres,quadratic_symbol_residual_max_eps_1e4=max(r[1] for r in curv if r[0]==.0001),duplex_spin_wave_rows=freq),indent=2))