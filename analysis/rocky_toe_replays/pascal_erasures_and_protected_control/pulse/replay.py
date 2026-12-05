"""Exactly restrict the actual check Hamiltonian to the supplied 8-block sector."""
from pathlib import Path
import sys,json
import math
from fractions import Fraction
from collections import Counter
from itertools import product
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh

def model(base):
    base=Path(base);sys.path.insert(0,str(base))
    from orbit_activation import table
    V,O,A,B=table()
    rep={int(i):1 if int(k)==1 else -1 for i,k in
         (t.split(':') for t in (base/'min_weights.txt').read_text().splitlines()[0].split(';')[1].split())}
    checks=[[i for i in rep if (r>>i)&1] for r in A]
    graph={i:set() for i in rep}
    for c in checks:
        if len(c)==2:
            a,b=c;graph[a].add(b);graph[b].add(a)
    rest=set(rep);components=[]
    while rest:
        q=[min(rest)];rest.remove(q[0])
        for a in q:q.extend(sorted(graph[a]&rest));rest.difference_update(graph[a])
        components.append(q)
    assert len(components)==8 and {len(c) for c in components}=={8}
    Q=np.array([[sum(rep[i] for i in c if i in row) for c in components] for row in checks])
    Q=Q[np.any(Q%3,axis=1)]%3
    assert np.all(Q.sum(axis=1)%3==0)
    energies=[int(np.count_nonzero(Q@np.array([m>>i&1 for i in range(8)])%3)) for m in range(256)]
    f=[Fraction(1)]+[Fraction(0)]*255
    for m in range(1,256):
        f[m]=sum(f[m^(1<<i)] for i in range(8) if m>>i&1)
        if m<255:f[m]/=energies[m]
    assert f[255]==Fraction(19801,199065600)
    coords=np.array(list(product(range(3),repeat=7)))
    n=len(coords); radix=3**np.arange(6,-1,-1);ii=np.arange(n)
    E=np.count_nonzero(coords@Q[:,:7].T%3,axis=1)
    assert int(np.min(E[1:]))==8
    V=[]
    for charge in (0,1):
        vals=[];rows=[];cols=[]
        for i in range(8):
            y=coords.copy()
            if i<7:y[:,i]=(y[:,i]+1)%3
            else:y=(y-1)%3
            j=y@radix
            alpha=np.exp(2j*np.pi*charge/3) if i==7 else 1
            vals.extend([alpha]*n);rows.extend(j);cols.extend(ii)
        M=coo_matrix((vals,(rows,cols)),shape=(n,n)).tocsr()
        V.append(M+M.conj().T)
    return E.astype(float), V

def main():
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    base = sys.argv[1]
    E, V = model(base)
    n=len(E)
    for v in V:
        z = v.getcol(0).toarray().ravel()
        assert abs(np.linalg.norm(z)-4) < 1e-10
        assert abs(np.linalg.norm(E*z)-48) < 1e-10
        assert abs(np.linalg.norm(v@z)-math.sqrt(720)) < 1e-10
    ini=np.zeros((2,n), complex); ini[:,0]=1
    target=2*np.pi/3

    def spec(h):
        ret=[]
        for v in V:
            H=diags(E)-h*v
            w,x=eigsh(H,k=1,which='SA',tol=1e-11,v0=np.ones(n))
            assert np.linalg.norm(H@x[:,0]-w[0]*x[:,0])<3e-9
            ret.append((float(w[0]),float(1-abs(x[0,0])**2)))
        return ret

    def evo(y,T,fn,tol=2e-8,rate=24):
        if T==0:return y,0.
        def fun(t,z):
            z=z.reshape(2,n);h=fn(t/T)
            return np.array([-1j*(E*z[k]-h*(V[k]@z[k])) for k in range(2)]).ravel()
        out=solve_ivp(fun,(0,T),y.ravel(),rtol=tol,atol=tol*0.012,
                      method='DOP853',t_eval=np.linspace(0,T, int(rate*T)+2))
        assert out.success
        states=out.y.reshape(2,n,-1)
        end=states[:,:,-1]
        assert np.max(np.abs(np.linalg.norm(end,axis=1)-1))<1e-6
        return end,max(0.,float(np.max(1-np.abs(states[:,0,:])**2)))

    # H^T = J H J under simultaneous inversion of the syndrome coordinates.
    # Reversing the ramp gives U_down = J U_up^T J. Thus the exact hold
    # amplitude is (J U_up|0>)^T exp(-i H T) U_up|0>.
    inv=np.array([sum(((-int(x))%3)*3**(6-j) for j,x in enumerate(s))
                  for s in product(range(3),repeat=7)])
    from scipy.linalg import eigh
    def prepare(h,R,spectra,tol=2e-9,rate=128):
        def ramp(s):return h*(3*s*s-2*s**3)
        u, peak = evo(ini,R,ramp,tol,rate)
        w,b,c = [],[],[]
        for k,(eig,F) in enumerate(spectra):
            p=F.conj().T@u[k]
            w.append(eig)
            b.append((u[k,inv]@F)*p)
            c.append(p)
        w,b,c=np.array(w),np.array(b),np.array(c)
        def amplitude(T):return np.sum(b*np.exp(-1j*T*w),axis=1)
        def finish(T):
            at_end=c*np.exp(-1j*T*w)
            v=np.array([spectra[k][1]@at_end[k] for k in range(2)])
            v,peak_down=evo(v,R,lambda s:ramp(1-s),tol,rate)
            assert np.max(np.abs(v[:,0]-amplitude(T)))<2e-7
            during=0.
            for times in np.array_split(np.linspace(0,T,int(rate*T)+2),max(1,int(T))):
                for k in range(2):
                    a=np.exp(-1j*np.outer(times,w[k]))@(spectra[k][1][0]*c[k])
                    during=max(during,float(np.max(1-np.abs(a)**2)))
            return max(peak,during,peak_down)
        return amplitude,finish
    rows=[]
    for h in (.65,.8,1.,1.2,1.3,1.4,1.45,1.6,1.8):
        [a,b]=spec(h); gap=b[0]-a[0]
        _,q=evo(ini,0.55,lambda s:h)
        row=dict(h=h,split=gap,ground_leakage=max(a[1],b[1]),square_peak_first_055=q,
                 square_peak_upper_bound=4*min(.5,max(a[1],b[1]))*(1-min(.5,max(a[1],b[1]))),
                 square_spectral_time=target/gap)
        rows.append(row)
    for row in rows:
        print(json.dumps(row))
    if len(sys.argv)>2 and sys.argv[2]=='spec':
        return
    for h,choices in ((1.4,(1,2,3,4,6)),(1.425,(2,4,6,8)),(1.45,(2,4,6,8))):
        [a,b]=spec(h); gap=b[0]-a[0]; guess=target/gap
        spectra=[eigh((diags(E)-h*v).toarray(),overwrite_a=True) for v in V]
        for R in choices:
            amp,finish=prepare(h,R,spectra)
            def err(T):
                u=amp(T)
                return np.angle(u[1]/u[0])+target
            hold=brentq(err,max(0,guess-2*R-3),guess+R+3,xtol=1e-9)
            peak=finish(hold); final=float(max(1-np.abs(amp(hold))**2)); theta=err(hold)-target
            assert abs(theta+target)<3e-7
            # For P=|a|² use |P''|≤2|a'|²+2|a''|. The curvature
            # bound controls interpolation error; no interval ODE arithmetic.
            curvature=32*h*h+8*1.5*h/R+2*(48*h+math.sqrt(720)*h*h)
            cap=peak+curvature/(8*128**2)
            if h==1.425 and R==6:
                assert abs(2*R+hold-44.819729743)<1e-5
                assert cap<.35 and final<.002
            if h==1.4 and R==6:
                assert cap<.325 and final<.00013
            print(json.dumps(dict(h=h,ramp=R,hold=hold,time=2*R+hold,
                                  sampled_peak=peak,peak_with_interpolation_margin=cap,
                                  end_leak=final,phase=theta)))
    bound=brentq(lambda a:3*((np.exp(2*a)-np.exp(-a))/3)**8-np.sqrt(3*(1-0.01)),0,1)
    print(json.dumps(dict(integrated_drive_lower_bound_at_one_percent=bound)))
if __name__=='__main__': main()
