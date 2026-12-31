import itertools,json
import numpy as np
from scipy.linalg import expm,eigh
I=np.eye
def sw(d,n,a,b):
    states=list(itertools.product(range(d),repeat=n))
    lookup={s:i for i,s in enumerate(states)}
    M=np.zeros((d**n,d**n))
    for i,s in enumerate(states):
        t=list(s);t[a],t[b]=t[b],t[a];M[lookup[tuple(t)],i]=1
    return M
def err(x): return float(np.max(np.abs(x)))
def ck(x): assert err(x)<1e-10
# Full three-qutrit native exterior and neutral octet multiplicity.
d=3;n=3
s,t,u=sw(d,n,0,1),sw(d,n,1,2),sw(d,n,0,2)
unit=I(27); center=(s+t+u)/3
P0=(unit + s@t+t@s -s-t-u)/6
P10=(unit + s@t+t@s +s+t+u)/6
P8=unit-P0-P10
ck(P8@P8-P8);ck(P0@P0-P0)
Z=s-center;X=(t-u)/np.sqrt(3);Y=1j*X@Z
for a in [X,Y,Z]:
    ck(a@a-P8);ck(a@P0);ck(a@P10)
ck(X@Y-1j*Z);ck(Y@Z-1j*X);ck(Z@X-1j*Y)
Ps=[(unit-a)/2-P0 for a in [s,t,u]]
for a,b in itertools.combinations(Ps,2): ck(a@b@a-a/4)
rho=Ps[0]/8
U=expm(-1j*np.pi/4*X)
r=U@rho@U.conj().T
expect=[np.trace(r@a).real for a in [X,Y,Z]]
ck(np.array(expect)-[0,1,0])
# All eight su3 generators; collective action commutes with native references.
gens=[]
for a,b in itertools.combinations(range(3),2):
    E=np.zeros((3,3));E[a,b]=1
    gens+=[E+E.T,1j*(E-E.T)]
gens += [np.diag([1,-1,0]),np.diag([1,1,-2])/np.sqrt(3)]
for g in gens:
    L=np.kron(np.kron(g,I(3)),I(3))+np.kron(np.kron(I(3),g),I(3))+np.kron(np.kron(I(3),I(3)),g)
    for a in [X,Y,Z,rho,r]: ck(a@L-L@a)
# Positive-only control at one resonant duration: X pulse plus uniform swap coefficient
theta=np.pi/4
J=2*np.pi/3
H=theta*X+J*(s+t+u)
# all pair coefficients positive; singlet/decouplet phases exactly one
ck(expm(-1j*H)-U)
neutral_res=err(expm(-1j*H)-U)
neutral_coeffs=[J,J+theta/np.sqrt(3),J-theta/np.sqrt(3)]
# Exact doubled rail in full four-qutrit space and one-excitation subspace per colour.
d=3;n=4
pa=sw(d,n,0,2)+sw(d,n,1,3)
cr=sw(d,n,0,3)+sw(d,n,1,2)
ra=sw(d,n,0,1);rb=sw(d,n,2,3)
vac=np.zeros(d**n);vac[0]=1
railres=[]
for color in [1,2]:
    B=np.zeros((d**n,2))
    for site in [0,1]:
        for arm in [0,1]:
            a=[0]*n;a[2*site+arm]=color
            B[np.ravel_multi_index(a,(d,)*n),site]=(-1)**arm/np.sqrt(2)
    sx=np.array([[0,1],[1,0]])
    ck((pa-cr)@B-2*B@sx);ck((pa-cr)@vac)
    for theta in [.1,.35,1.05,np.pi/3]:
        # physical positive-only native pair exchanges; vacuum-relative exact
        K=theta*pa+(np.pi-theta/2)*(ra+rb)
        vacE=vac@K@vac
        Uf=expm(1j*K)
        expected=expm(1j*theta*sx)
        ck(Uf@B-np.exp(1j*vacE)*B@expected)
        railres.append(err(Uf@B-np.exp(1j*vacE)*B@expected))
# Dual rails carry conjugate colour but all complete cross-constituent swaps
# realize I+SWAP in exterior encoding; verify each physical 2-block exchange.
eps=np.zeros((9,3))
for i,a,b in itertools.permutations(range(3)):
    sign=(-1)**sum(x>y for x,y in itertools.combinations([i,a,b],2))
    eps[3*a+b,i]=sign/np.sqrt(2)
Bdual=np.kron(eps,eps)
Slogical=sw(3,2,0,1)
Hdual=sum(sw(3,4,a,b) for a in [0,1] for b in [2,3])
ck(Hdual@Bdual-Bdual@(I(9)+Slogical))
# signed rail law extends exactly because each complete dual swap contributes I.
# ring chiral interface at finite size: actual positive-only rail Hamiltonian on one-excitation subspace.
def layer(N,edges,time=1):
    # 2 physical rails per logical position. Swap relative vacuum is permutation-I in one-excitation space.
    p=2*N;H=np.zeros((p,p))
    def add(i,j,w):
        H[i,i]-=w;H[j,j]-=w;H[i,j]+=w;H[j,i]+=w
    for i,j,a in edges:
        for k in [0,1]: add(2*i+k,2*j+k,a)
        for k in [i,j]: add(2*k,2*k+1,np.pi-a/2)
    return expm(1j*time*H),H
samples=[]
timing=[]
for ncell in [8,16,32,64]:
    N=2*ncell;B=np.zeros((2*N,N))
    for i in range(N):B[2*i:2*i+2,i]=[1/np.sqrt(2),-1/np.sqrt(2)]
    for A,Bval in [(.35,1.05),(.2,1.35)]:
        a=np.repeat([Bval,A],ncell//2);b=np.repeat([A,Bval],ncell//2)
        Ua,Ha=layer(N,[(2*j,2*j+1,a[j]/2) for j in range(ncell)])
        Ub,Hb=layer(N,[(2*j+1,(2*j+2)%N,b[j]) for j in range(ncell)])
        V=B.T@Ua@Ub@Ua@B
        Gamma=np.diag([1,-1]*ncell)
        ck(Gamma@V@Gamma-V.conj().T)
        leak=err(Ua@Ub@Ua@B-B@V)
        kph=np.sort(np.abs(np.angle(np.linalg.eigvals(V))))
        # A single global duration error in any layer creates only a common phase;
        # after subtracting known common phase the encoded map remains chiral in symmetric frame.
        if ncell==8:
            e=.03
            Ua2,_=layer(N,[(2*j,2*j+1,a[j]/2) for j in range(ncell)],1+e)
            Ub2,_=layer(N,[(2*j+1,(2*j+2)%N,b[j]) for j in range(ncell)],1+e)
            V2=B.T@Ua2@Ub2@Ua2@B
            Vcenter=np.exp(1j*6*np.pi*e)*V2
            ck(Gamma@Vcenter@Gamma-Vcenter.conj().T)
            timing.append(dict(e=e,centered_chiral_residual=err(Gamma@Vcenter@Gamma-Vcenter.conj().T),raw_chiral_residual=err(Gamma@V2@Gamma-V2.conj().T)))
        samples.append(dict(ncell=ncell,A=A,B=Bval,lowest_abs_phases=kph[:2].tolist(),leak=leak,chiral_residual=err(Gamma@V@Gamma-V.conj().T)))
# strict sign obstruction: positive J(S-I) negative semidefinite on full physical system
# and hence no nonzero continuously exact traceless block; numeric spectrum witness.
w=[.2,.8,.1,.4,.6,.3];H=sum(a*(sw(3,4,i,j)-I(81)) for a,(i,j) in zip(w,itertools.combinations(range(4),2)))
assert np.linalg.eigvalsh(H)[-1]<1e-10
# Center superselection of opposite color: phases zeta, zeta^-1; any cross block commutator
# residual equals sqrt3 times that block's norm, invariant ancilla/catalyst cannot help.
zeta=np.exp(2j*np.pi/3)
C=np.diag([zeta]*3+[zeta.conjugate()]*3)
Mix=np.block([[np.zeros((3,3)),I(3)],[I(3),np.zeros((3,3))]])
assert abs(np.linalg.norm(C@Mix-Mix@C,2)-np.sqrt(3))<1e-12
print(json.dumps(dict(octet_rank=int(round(np.trace(P8))),singlet_rank=int(round(np.trace(P0))),decuplet_rank=int(round(np.trace(P10))),pair_exterior_overlap=.25,neutral_phase_expectation=expect,positive_neutral_pulse_coefficients=neutral_coeffs,neutral_pulse_residual=neutral_res,physical_four_qutrit_checks=len(railres),rail_residual=max(railres),dual_pair_residual=err(Hdual@Bdual-Bdual@(I(9)+Slogical)),interface=samples,timing=timing,center_mixing_commutator=float(np.linalg.norm(C@Mix-Mix@C,2))),indent=2))
