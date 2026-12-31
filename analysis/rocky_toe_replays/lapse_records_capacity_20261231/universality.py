"""Massive conformal averaging, dynamical Weyl compensation, and its preferred-frame obstruction."""
import json
import numpy as np
from scipy.linalg import eigh
from scipy.special import ellipj,ellipk
from fractions import Fraction as F

def band(f,p,xi,m,N=7,grid=96):
    # H=(-i grad+k)^2 + (1-6xi) Lap a/a + m^2 a^2, a=exp(f).
    # f and p=Lap f+|grad f|^2 sampled on 2D torus.
    V=(1-6*xi)*p+m*m*np.exp(2*f)
    G=np.array([(i,j) for i in range(-N,N+1) for j in range(-N,N+1)])
    d=G[:,None,:]-G[None,:,:]
    Vhat=np.fft.fftn(V)/V.size
    H=Vhat[d[:,:,0]%grid,d[:,:,1]%grid]+np.diag(np.sum(G*G,axis=1))
    assert np.max(np.abs(H-H.conj().T))<1e-12
    vals,vec=eigh(H); v=vec[:,0]; E=vals[0]
    Hprime=G*v[:,None]
    M=vec[:,1:].conj().T@Hprime
    A=np.eye(2)-4*np.real(M.conj().T@(M/(vals[1:]-E)[:,None]))
    assert np.max(np.linalg.eigvalsh(A))<=1+1e-10 and np.min(np.linalg.eigvalsh(A))>0
    # finite Bloch roots along two directions: quadratic coefficient via symmetric differences.
    checks=[]
    for e in (np.array([1.,0.]),np.array([1.,1.])/np.sqrt(2)):
        h=.003
        Hp=H+np.diag(2*h*G@e+h*h)
        Hm=H+np.diag(-2*h*G@e+h*h)
        Ep=eigh(Hp,eigvals_only=True,subset_by_index=[0,0])[0]
        Em=eigh(Hm,eigvals_only=True,subset_by_index=[0,0])[0]
        est=(Ep+Em-2*E)/(2*h*h)
        err=abs(est-e@A@e); assert err<2e-5
        checks.append(float(err))
    # exact perturbative coefficient of I-A / m^4 at t=0 using potential a^2 and free resolvent.
    scale=np.fft.fftn(np.exp(2*f))/V.size
    ks=np.fft.fftfreq(grid)*grid
    gx,gy=np.meshgrid(ks,ks,indexing='ij'); g2=gx*gx+gy*gy; g2[0,0]=np.inf
    weight=4*abs(scale)**2/g2**3
    K=np.array([[np.sum(weight*gx*gx),np.sum(weight*gx*gy)],[np.sum(weight*gx*gy),np.sum(weight*gy*gy)]])
    return dict(xi=xi,m=m,N=N,E=float(E),speed_squared=A.tolist(),eigenvalues=np.linalg.eigvalsh(A).tolist(),
                max_finite_k_residual=max(checks),perturbative_tensor=K.tolist(),
                perturbative_observed=((np.eye(2)-A)/m**4).tolist() if m and xi==1/6 else None)

def profile(grid=96, one=False):
    x=np.arange(grid)*2*np.pi/grid
    X,Y=np.meshgrid(x,x,indexing='ij')
    b=.22;c=0 if one else .17;d=0 if one else .12
    f=b*np.cos(X)+c*np.cos(Y)+d*np.cos(X+Y)
    px=-b*np.sin(X)-d*np.sin(X+Y);py=-c*np.sin(Y)-d*np.sin(X+Y)
    p=-b*np.cos(X)-c*np.cos(Y)-2*d*np.cos(X+Y)+px*px+py*py
    return f,p

def elliptic():
    # t=1-6xi>0, a=A dn(kappa x;s). m^2 A^2=2t kappa^2 guarantees constant V.
    rows=[]
    for t in [.25,1.,2.]:
        for s in [.2,.55,.85]:
            m=1.3;K=ellipk(s);kappa=K/np.pi;A=np.sqrt(2*t*kappa*kappa)/m
            x=np.arange(4096)*2*np.pi/4096
            sn,cn,dn,_=ellipj(kappa*x,s);a=A*dn
            k=np.fft.fftfreq(len(x),1/len(x))
            da2=np.fft.ifft(-k*k*np.fft.fft(a)).real
            V=t*da2/a+m*m*a*a;C=t*kappa*kappa*(2-s)
            err=np.max(abs(V-C)); assert err<5e-8
            # independent Fourier mode spectral check on three momenta.
            G=np.arange(-12,13);vh=np.fft.fft(V)/len(x);q=G[:,None]-G[None,:]
            spec=[]
            for b in [0,.1,.3]:
                H=np.diag((G+b)**2)+vh[q%len(x)]
                E=eigh(H,eigvals_only=True,subset_by_index=[0,0])[0]
                spec.append(float(abs(E-(C+b*b))))
            assert max(spec)<1e-9
            # Different bare masses with the same xi cannot both cancel V.
            V2=t*da2/a+(2*m)**2*a*a
            assert np.ptp(V2)>1e-3
            rows.append(dict(t=t,elliptic_parameter=s,amplitude=A,predicted_E=C,
                             V_const_residual=float(err),spectral_residual=max(spec),
                             other_mass_variation=float(np.ptp(V2)),curvature_max=float(np.max(abs(-6*da2/a**3)))))
    return rows

def constrained_energy():
    # Dynamic conformal compensator on connected graph, energy E = sum |pi|^2 + edge + lambda|sigma|^4.
    rng=np.random.default_rng(419);rows=[]; min_slack=np.inf;max_uniform_error=0; tests=0
    for V in [5,9,23,60]:
        lam=.7;Q=1.3*V; S=(Q*Q*V/(8*lam))**(1/3);R=np.sqrt(S/V);omega=Q/(2*S)
        assert abs(omega**2-2*lam*R*R)<1e-12
        bound=Q*Q/(4*S)+lam*S*S/V
        e=np.array([(i,(i+1)%V) for i in range(V)]+[(i,(i+2)%V) for i in range(V)])
        w=rng.uniform(.2,2,len(e))
        def energy(s,p):
            return np.vdot(p,p).real+np.sum(w*abs(s[e[:,0]]-s[e[:,1]])**2)+lam*np.sum(abs(s)**4)
        for _ in range(400):
            s=rng.normal(size=V)+1j*rng.normal(size=V)
            s*=rng.uniform(.25,2)*R*np.sqrt(V/np.vdot(s,s).real)
            p=rng.normal(size=V)+1j*rng.normal(size=V)
            p+=1j*s*((Q-2*np.vdot(s,p).imag)/(2*np.vdot(s,s).real))
            assert abs(2*np.vdot(s,p).imag-Q)<1e-10
            slack=energy(s,p)-bound;assert slack>=-1e-10;min_slack=min(min_slack,slack);tests+=1
        s=np.full(V,R,dtype=complex);p=1j*omega*s
        max_uniform_error=max(max_uniform_error,abs(energy(s,p)-bound))
        # conformal field variables chi_i=sigma_i/a_i, mass term g^2 a_i^2|chi_i|^2 constant
        a=np.exp(rng.normal(scale=.6,size=V));chi=s/a;g=.8
        mass_sq=g*g*a*a*abs(chi)**2
        assert np.max(abs(mass_sq-(g*R)**2))<1e-12
        rows.append(dict(V=V,charge=Q,R=R,omega=omega,minimum_energy=bound,probe_mass_sq=float(mass_sq[0])))
    # Goldstone branch preferred frame; stable radial branch.
    omega=rows[0]['omega'];disp=[]
    for k in [.5,.1,.02,.005]:
        w2=np.array([k*k+3*omega*omega-np.sqrt(9*omega**4+4*omega*omega*k*k),
                     k*k+3*omega*omega+np.sqrt(9*omega**4+4*omega*omega*k*k)])
        # independent eigenvalues from linearized Hamilton equations in u,v:
        M=np.array([[0,0,1,0],[0,0,0,1],[-k*k-2*omega*omega,0,0,2*omega],[0,-k*k,-2*omega,0]])
        vals=np.linalg.eigvals(M);freq2=np.sort(np.imag(vals)**2)[::2]
        assert np.max(abs(freq2-w2))<1e-10
        disp.append(dict(k=k,Goldstone_speed_sq=float(w2[0]/k**2),radial_E_sq=float(w2[1])))
    assert abs(disp[-1]['Goldstone_speed_sq']-1/3)<1e-5
    # supplied GR radiation solution: 8 pi G=1 for illustration, a=a0+sqrt(lambda R^4) eta
    grav=1.; lam=.7; R=rows[0]['R']; adot=np.sqrt(grav*lam*R**4)
    times=np.linspace(0,9,23); a=1+adot*times
    rho=3*lam*R**4/a**4; press=rho/3; H=adot/a**2
    fried=np.max(abs(H*H-grav*rho/3))
    continuity=np.max(abs(-4*rho*adot/a**2+3*H*(rho+press)))
    acceleration=np.max(abs(-adot**2/a**4+grav*(rho+3*press)/6))
    assert max(fried,continuity,acceleration)<1e-14
    backreaction=dict(a_slope=float(adot),friedmann_residual=float(fried),continuity_residual=float(continuity),acceleration_residual=float(acceleration),physical_mass_ratio=float(1/a[-1]))
    return dict(graph_cases=rows,random_exact_charge_tests=tests,min_energy_margin=float(min_slack),backreaction=backreaction,
                uniform_saturation_residual=float(max_uniform_error),dispersion=disp)

def run():
    f,p=profile(); arr=[band(f,p,1/6,m) for m in [0,.05,.1,.2,.5,1.,2.]]
    arr += [band(f,p,x,1.) for x in [0,1/12,.2]]
    # compare spectral convergence for 2D nonseparable example
    ref=band(f,p,1/6,1.,10); err=np.max(abs(np.array(ref['speed_squared'])-np.array(arr[5]['speed_squared'])))
    assert err<1e-7
    f1,p1=profile(one=True); one=band(f1,p1,1/6,1.)
    assert abs(one['speed_squared'][1][1]-1)<1e-12 and one['speed_squared'][0][0]<1
    return dict(two_dimensional=arr,convergence_residual=float(err),one_dimensional=one,
                elliptic=elliptic(),compensator=constrained_energy())
if __name__=='__main__': print(json.dumps(run(),indent=2))
