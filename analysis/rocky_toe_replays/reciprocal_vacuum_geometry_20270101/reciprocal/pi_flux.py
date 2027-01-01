"""Cayley-vacuum pi-flux cubic regulator: exact vectorlike Dirac spectrum and
carrier vacuum-polarization comparison. Compact nonlinear photon not claimed.
"""
from pathlib import Path
from fractions import Fraction
import json,math,itertools as it
import numpy as np
X=np.array([[0,1],[1,0]],int);Z=np.diag([1,-1]);I=np.eye(2,dtype=int)
G=np.array([np.kron(X,I),np.kron(Z,X),np.kron(Z,Z)])
I4=np.eye(4,dtype=int)

def algebra_and_realspace():
    for i,j in it.product(range(3),repeat=2):assert np.array_equal(G[i]@G[j]+G[j]@G[i],2*(i==j)*I4)
    chi=1j*G[0]@G[1]@G[2]
    assert np.array_equal(chi@chi,I4) and np.trace(chi)==0
    for g in G:assert np.array_equal(g@chi,chi@g)
    # Explicit link signs in all three coordinate directions. Every square pi.
    def sign(x,i):return (1,(-1)**x[0],(-1)**(x[0]+x[1]))[i]
    dim=6;dirs=np.eye(3,dtype=int);checks=0
    for x in it.product(range(dim),repeat=3):
        x=np.array(x)
        for i,j in it.combinations(range(3),2):
            assert sign(x,i)*sign(tuple((x+dirs[i])%dim),j)*sign(tuple((x+dirs[j])%dim),i)*sign(x,j)==-1
            checks+=1
    # Magnetic-cell Fourier convention includes intra-cell positions in phase.
    cell=list(it.product(range(2),range(2),range(1)))
    ind={x:i for i,x in enumerate(cell)};size=np.array([2,2,1])
    rng=np.random.default_rng(2394);res=0
    for k in rng.uniform(-np.pi,np.pi,size=(80,3)):
        H=np.zeros((4,4),complex)
        for x in cell:
            for i in range(3):
                y=tuple((np.array(x)+dirs[i])%size);a,b=ind[x],ind[y]
                H[b,a]+=-sign(x,i)*np.exp(-1j*k[i]);H[a,b]+=-sign(x,i)*np.exp(1j*k[i])
        B=-2*np.einsum('i,ijk->jk',np.cos(k),G)
        res=max(res,float(np.max(abs(H-B))))
    assert res<1e-12
    return dict(plaquette_sign_checks=checks,magnetic_Bloch_residual=res,Dirac_nodes=2,
        Weyl_each_chirality_per_Dirac_node=1,cell_sites=4,velocity_in_t_units=2)

def energies(L):
    # Even lengths, midpoint twist avoiding exact zero modes. pi cell has L/2
    # x and y Bloch coordinates. Filled valence energy per physical site.
    full=-np.pi+(np.arange(L)+.5)*2*np.pi/L
    half=-np.pi/2+(np.arange(L//2)+.5)*2*np.pi/L
    c0=np.cos(full);c=np.cos(half);pi2=c[:,None]**2+c[None,:]**2
    pi_sea=-sum(np.sqrt(pi2+z*z).mean() for z in c0)/L # 2 valence /4 sites * 2t
    zero_sea=-sum(np.abs(c0[:,None]+c0[None,:]+z).mean() for z in c0)/L
    # Sign average Jensen pointwise: for each magnitude triple, expectation
    # absolute sum <= Euclidean norm, strictly unless <=1 nonzero coordinate.
    aa=np.abs(c);rhs=np.sqrt(aa[:,None,None]**2+aa[None,:,None]**2+aa[None,None,:]**2)
    lhs=np.zeros_like(rhs)
    for s in it.product((-1,1),repeat=3):lhs+=np.abs(s[0]*aa[:,None,None]+s[1]*aa[None,:,None]+s[2]*aa[None,None,:])/8
    assert np.min(rhs-lhs)>-1e-12 and pi_sea<zero_sea
    return dict(L=L,pi_sea_energy_per_site_t=float(pi_sea),zero_sea_energy_per_site_t=float(zero_sea),
                improvement=float(zero_sea-pi_sea),minimum_pointwise_Jensen_slack=float(np.min(rhs-lhs)))

def response(L,qs):
    # Units t=1. Nested midpoint sum, transverse x current and wavevector q z.
    full=-np.pi+(np.arange(L)+.5)*2*np.pi/L
    half=-np.pi/2+(np.arange(L//2)+.5)*2*np.pi/L
    cx=np.cos(half)[:,None];cy=np.cos(half)[None,:];sx=np.sin(half)[:,None]
    xy2=cx*cx+cy*cy
    # normalize by physical sites = 4 times number of magnetic cells.
    norm=L*(L//2)**2*4
    D=0.;chi0=0.;ks=np.zeros(len(qs));kw=np.zeros(len(qs))
    for kz in full:
        cz=np.cos(kz);r=np.sqrt(xy2+cz*cz);delta=4*r
        nxc2=cx*cx/(r*r)
        wx0=4*sx*sx*(2-2*nxc2)
        D+=float(np.sum(4*cx*cx/r))
        base=2*wx0/delta;chi0+=float(np.sum(base))
        for i,q in enumerate(qs):
            # Difference pair energies: 2r+2r', trace factors.
            cz2=np.cos(kz+q);r2=np.sqrt(xy2+cz2*cz2);d=2*(r+r2)
            # P_occ(k) Gamma_x P_emp(k+q) Gamma_x trace factor.
            wx=4*sx*sx*(1-(cx*cx-cy*cy-cz*cz2)/(r*r2))
            ks[i]+=float(np.sum(base-2*wx/d))
            omega=2*q
            kw[i]+=float(np.sum(base*omega**2/(delta**2+omega**2)))
    D/=norm;chi0/=norm;ks/=norm;kw/=norm
    rows=[]
    for q,a,b in zip(qs,ks,kw):
        assert a>0 and b>0
        rows.append(dict(q=q,static_subtracted=a,euclidean_time_subtracted=b,
                         space_coefficient=a/q**2,time_coefficient=b/(2*q)**2,
                         common_cone_ratio=a/b))
    return dict(L=L,diamagnetic=D,uniform_current_susceptibility=chi0,
                finite_twist_curvature=D-chi0,rows=rows)

def main():
    alg=algebra_and_realspace()
    energy=[energies(L)for L in (8,16,32,64,128)]
    # Identical UV regulator; compare the two IR logarithms in natural v=2 units.
    rr=response(96,[np.pi/8,np.pi/16,np.pi/24])
    rf=response(192,[np.pi/8,np.pi/16,np.pi/32,np.pi/48])
    deep=response(384,[np.pi/32,np.pi/64,np.pi/96])
    # Coefficients predicted by the continuum nodal annulus, two four-component nodes:
    time_slope=1/(6*np.pi**2);space_slope=4*time_slope
    a,b=deep['rows'][:2]
    measured_space=(b['space_coefficient']-a['space_coefficient'])/math.log(2)
    measured_time=(b['time_coefficient']-a['time_coefficient'])/math.log(2)
    assert abs(measured_space/space_slope-1)<.1 and abs(measured_time/time_slope-1)<.1
    # Show harmonic photon pole from heavy environment ring term alone.
    C=Fraction(-528,343);K=2*abs(C)/28**3
    # H=κ E² + K/2 (curl a)² => ω²=2κK qhat².
    scales=[]
    for t in (.5,.25,.125,.0625):
        k=float(K)*t**4;kappa=k/10
        scales.append(dict(t=t,K4=k,kappa=kappa,photon_velocity=math.sqrt(2*kappa*k),
                           bare_Dirac_velocity=2*t,ratio=math.sqrt(2*kappa*k)/(2*t)))
    out=dict(pi_flux=alg,ground_energy=energy,quadratic_gauge_response=[rr,rf,deep],
             leading_log=dict(space_slope=space_slope,time_slope=time_slope,
                 measured_space_doubling_slope=measured_space,measured_time_doubling_slope=measured_time),
             environment_only_harmonic_photon_stiffness_coefficient=str(K),
             weak_coupling_example=scales,
             scope='background-field half-filled vectorlike free uniform carrier; projected quadratic gauge response, no interacting compact pole or chiral gauge proof')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('Bloch',alg,'sea',energy[-1], 'last response',rf['rows'][-1])
if __name__=='__main__':main()
