"""Native Gaussian-vacuum modular source: exact weighted flow, CTM calibration, transverse obstruction."""
import json,math,itertools as it
import numpy as np
from scipy.special import ellipk
from scipy.linalg import toeplitz,eigh
rng=np.random.default_rng(1316104)
def beta(m2):return 4*ellipk(-np.asarray(m2)/4)
def coeff_form(m):
    kap=((np.sqrt(m*m+4)-m)/2)**2
    return 4*np.sqrt(kap)*ellipk(1-kap*kap)
def cov(m,cs=(1,),L=256,N=32768):
    k=2*np.pi*np.arange(N)/N
    v=np.full(N,float(m*m))
    for r,c in enumerate(cs,1):v+=2*c*(1-np.cos(r*k))
    om=np.sqrt(v);X=np.fft.ifft(.5/om).real;P=np.fft.ifft(.5*om).real
    return X[:L+len(cs)+2],P[:L+len(cs)+2]
def flow(m,cs,L=40):
    x,p=cov(m,cs,L+8);dist=np.arange(L)+.5;A=np.diag(dist);V=np.diag(np.full(L,m*m+2*sum(cs)))
    for r,c in enumerate(cs,1):V+=np.diag(np.full(L-r,-c),r)+np.diag(np.full(L-r,-c),-r)
    X=toeplitz(x[:L]);P=toeplitz(p[:L]);B=(A@V+V@A)/2;R=A@P-X@B
    # bulk first L-R columns; omitted cross-boundary matrix exact.
    C=np.zeros_like(R)
    for j in range(L-len(cs)):
        for k in range(-len(cs),0):
            r=j-k
            if r<=len(cs): C[:,j]=C[:,j]-(j+k+1)/2*cs[r-1]*x[np.arange(L)-k]
    err=float(np.max(abs((R-C)[:,:L-len(cs)])))
    assert err<2e-12
    if len(cs)==1:assert np.max(abs(R[:,:L-1]))<2e-12
    if len(cs)==2:
        assert np.max(abs(R[:,0]-cs[1]*.5*x[np.arange(L)+2]))<2e-12 # check sign k=-2 j=0 -(j+k+1)/2=+.5
        assert abs(R[0,0])>1e-5
    return dict(m=m,couplings=cs,exact_cross_boundary_identity_error=err,max_left_boundary_modular_flow_defect=float(np.max(abs(R[:,:len(cs)]))))
flowtests=[flow(m,cs) for m in (.2,.5,1,2) for cs in ((1,),(1,.1),(1,.6))]
def finite_ctm(m,L=160):
    x,p=cov(m,L=L);X=toeplitz(x[:L]);P=toeplitz(p[:L]);vals,U=eigh(X);Xs=(U*np.sqrt(vals))@U.T
    nu=np.sqrt(eigh(Xs@P@Xs,eigvals_only=True));top=nu[-2:];eps=np.log((top+.5)/(top-.5))
    kap=((np.sqrt(m*m+4)-m)/2)**2;expected=np.pi*ellipk(1-kap*kap)/ellipk(kap*kap)
    W=np.arange(L)+.5;B=np.diag(W*(m*m+2))-np.diag(np.arange(1,L),1)-np.diag(np.arange(1,L),-1)
    wb=np.sqrt(eigh(np.sqrt(W)[:,None]*B*np.sqrt(W)[None,:],eigvals_only=True)[0])
    err=float(max(abs(eps-expected)));berr=float(abs(wb*beta(m*m)-expected))
    assert err<1e-7 and berr<1e-7
    return dict(m=m,lowest_two_entanglement_energies=eps.tolist(),CTM_expected=float(expected),finite_interval_error=err,affine_flow_frequency=wb,beta_beta_relation_error=berr)
ctm=[finite_ctm(m) for m in (.25,.5,1,2,4)]
for m in (.001,.02,.1,.5,1,3,10):
    assert abs(beta(m*m)-coeff_form(m))<1e-11
    assert 0<=1-beta(m*m)/(2*np.pi)<=m*m/16+1e-15
# Finite grid tests of full infinite-transverse Fourier kernel: beta is positive at every harmonic.
tails=[]
for m in (.1,.5,1.):
    N=4096;k=2*np.pi*np.arange(N)/N
    bs=beta(m*m+4*np.sin(k/2)**2);bcoef=np.fft.ifft(bs).real
    assert min(bcoef[:12])>0
    tails.append(dict(m=m,beta_k0=float(bs[0]),beta_kpi=float(bs[N//2]),ratio=float(bs[N//2]/bs[0]),Fourier_first_12=bcoef[:12].tolist()))
# Coherent displacement momentum-only relative entropy cut differences exactly recover dressed source.
# Periodic transverse grid, one layer-normal profile: 2 modes with same physical energy, different modular estimate.
source=[]
N=32;m=.2;k=2*np.pi*np.arange(N)/N;bs=beta(m*m+4*np.sin(k/2)**2)
profile=np.array([.1,.3,1.,.8,.2,.1]);E=.5*profile**2
for mode in (0,1,3,8,16):
    D=bs[mode]*E;R=np.array([sum((i-a+.5)*D[i] for i in range(max(a,0),len(D))) for a in range(-1,len(D)+2)])
    # a=-1..L+1; D(a)=R_a-R_(a+1); second diff = (Dphys_a+Dphys_(a+1))/2
    sec=R[:-2]-2*R[1:-1]+R[2:]
    rec=np.zeros(len(D)+1)
    for a in range(len(D)-1,-1,-1):rec[a]=2*sec[a+1]-rec[a+1]
    assert max(abs(rec[:-1]-D))<1e-13
    source.append(dict(k_index=mode,true_energy=float(sum(E)),inferred_energy_assuming_2pi=float(sum(D)/(2*np.pi)),ratio=float(bs[mode]/(2*np.pi)),cut_recovery_error=float(max(abs(rec[:-1]-D)))))
# Native seven positive-binary-direction Freudenthal scalar graph symbol. Normal Fourier mode factorization.
edges=[e for e in it.product((0,1),repeat=3) if any(e)]
native=[];m=.2
for ky,kz in [(0,0),(.2,.3),(1,.7),(2.,1.3),(3.,0),(np.pi-1e-5,0),(np.pi,0),(np.pi,np.pi)]:
    c=(1+np.exp(1j*ky))*(1+np.exp(1j*kz));J=abs(c)
    aa=m*m+14-2*(np.cos(ky)+np.cos(kz)+np.cos(ky+kz));gap2=aa-2*J
    err=max(abs(m*m+sum(2*(1-np.cos(np.dot(q,e))) for e in edges)-(aa-2*np.real(np.exp(1j*q[0])*c))) for q in [(x,ky,kz) for x in np.linspace(-np.pi,np.pi,51)])
    assert err<2e-14
    if J<1e-10:b=None;pure=True
    else:b=float(beta(gap2/J)/np.sqrt(J));pure=False
    native.append(dict(transverse=[float(ky),float(kz)],normal_spring=float(J),gap2=float(gap2),modular_weight=b,pure_normal_factor=pure,symbol_residual=float(err)))
assert native[0]['normal_spring']==4 and native[-1]['pure_normal_factor']
# Low-momentum regulator error bound for physical momenta and mass, a-scaling.
refine=[]
for a in (1.,.5,.25,.125,.0625):
    M=.8;p=1.1;u=(a*M)**2+4*np.sin(a*p/2)**2;r=1-beta(u)/(2*np.pi)
    assert 0<=r<=a*a*(M*M+p*p)/16
    refine.append(dict(a=a,relative_bias=float(r),bound=a*a*(M*M+p*p)/16))
# Along a fixed transverse slice kz=0, the binary-edge logarithmic singularity produces 1/r tails.
from scipy.integrate import quad
def binweight(ky):
    J=4*abs(np.cos(ky/2));aa=.2**2+14-2*(1+2*np.cos(ky))
    return float(beta((aa-2*J)/J)/np.sqrt(J))
amplitude=4/np.sqrt(.2**2+16)
def regular_part(ky):return binweight(ky)+amplitude*np.log(2*np.cos(ky/2))
asym=[]
for r in (4,5,8,15,16,32,63,64,128,255,256):
    # logarithmic singular part has exact Fourier coefficient amplitude*(-1)^r/(2r).
    rem=quad(regular_part,0,np.pi,weight='cos',wvar=r,epsabs=1e-10,limit=200)[0]/np.pi
    lead=amplitude*(-1)**r/(2*r);v=lead+rem
    asym.append(dict(distance=r,coefficient=v,asymptotic=lead,ratio=v/lead))
assert abs(asym[-1]['ratio']-1)<.02
print(json.dumps(dict(binary_algebraic_tail=asym,nearest_and_long_range_flow=flowtests,finite_gaussian_CTM_replay=ctm,transverse_tail= tails,coherent_source_bias=source,binary_edge_native_modes=native,refinement=refine),indent=2))
