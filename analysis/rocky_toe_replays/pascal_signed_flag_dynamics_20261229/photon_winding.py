#!/usr/bin/env python3
"""Exact-identity numerical control: flat Brownian factors and local winding phase."""
import numpy as np,json
S=sum(np.outer(d,d) for d in np.array(list(np.ndindex(2,2,2)))[1:])
Sinv=np.linalg.inv(S)
assert np.max(abs(Sinv-(.5*np.eye(3)-.125*np.ones((3,3)))))<1e-12
dirs=np.array(list(np.ndindex(2,2,2)))[1:]
out=[]
for L in [8,16,32,48,64]:
    ell=L//4;V=L**3
    rho=np.zeros((L,L,L));rho[0,0,0]=1;rho[ell,0,0]=-1
    q=np.array(np.meshgrid(*([2*np.pi*np.fft.fftfreq(L)]*3),indexing='ij'))
    symbol=sum(2*(1-np.cos(np.tensordot(d,q,axes=1))) for d in dirs)
    inv=np.zeros_like(symbol);inv[symbol>1e-12]=1/symbol[symbol>1e-12]
    phi=np.fft.ifftn(np.fft.fftn(rho)*inv).real
    l=np.stack([phi-np.roll(phi,-d,axis=(0,1,2)) for d in dirs])
    h=(ell/V)*(dirs@Sinv@np.array([1,0,0]))
    gamma=np.zeros_like(l);gamma[np.where((dirs==[1,0,0]).all(1))[0][0],:ell,0,0]=1
    pcurl=gamma-l-h[:,None,None,None]
    dist=pcurl-np.rint(pcurl)
    e0=float(np.sum(l*l));eh=float(V*np.dot(h,h));sensitivity=float(np.sum(dist*dist))
    assert abs(sensitivity-e0-eh)<1e-10 and abs(eh-3*ell*ell/(8*V))<1e-12
    assert e0<3+np.pi**2/(12*L)
    # Divergence of gradients/curl projection; rolled source orientation.
    div=lambda a:sum(x-np.roll(x,d,axis=(0,1,2)) for x,d in zip(a,dirs))
    assert np.max(abs(div(l)-rho))<1e-11
    assert np.max(abs(div(pcurl)))<1e-11
    out.append(dict(L=L,ell=ell,coulomb_projection_norm2=e0,harmonic_norm2=eh,
                    bare_path_norm2=ell,periodic_winding_sensitivity_norm2=sensitivity,
                    flat_Brownian_factor_at_T_equals_ell_U_equals_1=float(np.exp(-ell*(e0+eh)/2)),
                    max_fractional_winding=float(np.max(abs(dist)))))
print(json.dumps(dict(S=S.tolist(),S_inverse=Sinv.tolist(),controls=out,scope="Projection identities, not curl-phase expectation or perimeter lower bound."),indent=2))

