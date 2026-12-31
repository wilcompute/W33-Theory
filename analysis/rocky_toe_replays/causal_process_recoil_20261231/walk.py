"""Exact excitation-block dispersion, finite-ring replay, and speed distinction."""
import numpy as np, json
from scipy.optimize import minimize_scalar
def blocks(k,a,b):
    x=np.array([[0,1],[1,0]],complex)
    y=np.array([[0,np.exp(-1j*k)],[np.exp(1j*k),0]],complex)
    return (np.cos(b)*np.eye(2)+1j*np.sin(b)*y)@(np.cos(a)*np.eye(2)+1j*np.sin(a)*x)
def phase(k,a,b):
    return np.arccos(np.clip(np.cos(a)*np.cos(b)-np.sin(a)*np.sin(b)*np.cos(k),-1,1))
def v(k,a,b):
    A=np.cos(a)*np.cos(b); B=np.sin(a)*np.sin(b)
    return B*np.sin(k)/np.sqrt(1-(A-B*np.cos(k))**2)
def ring(n,a,b):
    U=np.eye(n,dtype=complex)
    for i in range(0,n,2):
        x=U[[i,i+1]].copy(); U[[i,i+1]]=np.array([[np.cos(a),1j*np.sin(a)],[1j*np.sin(a),np.cos(a)]])@x
    for i in range(1,n,2):
        j=(i+1)%n
        x=U[[j,i]].copy(); U[[j,i]]=np.array([[np.cos(b),1j*np.sin(b)],[1j*np.sin(b),np.cos(b)]])@x
    return U
def main():
    rng=np.random.default_rng(837)
    worst=0.; nchecks=0; spec=0.; slope=0.; speed=0.
    for _ in range(400):
        a,b=rng.uniform(.03,1.49,2); k=rng.uniform(-np.pi,np.pi)
        U=blocks(k,a,b)
        worst=max(worst,float(np.max(abs(U.conj().T@U-np.eye(2)))),abs(np.trace(U).real/2-np.cos(phase(k,a,b))))
        nchecks+=1
        # analytic maximum group speed min(sin a,sin b) (derive via exact critical point)
        opt=minimize_scalar(lambda k:-v(k,a,b),bounds=(1e-6,np.pi-1e-6),method='bounded')
        speed=max(speed,abs(-opt.fun-min(np.sin(a),np.sin(b))))
        d=1e-5
        exact=abs((phase(k+d,a,b)-phase(k-d,a,b))/(2*d))
        slope=max(slope,abs(exact-abs(v(k,a,b))))
    for n in [8,12,18,24,40,64]:
        for a,b in [(.3,.3),(.3,.7),(np.pi/3,np.pi/3),(.7,.3),(.2,1.2)]:
            U=ring(n,a,b)
            # compare spectrum by traces of powers rather than phase sort at degeneracy
            analytic=np.array([z for k in 2*np.pi*np.arange(n//2)/(n//2) for z in [np.exp(1j*phase(k,a,b)),np.exp(-1j*phase(k,a,b))]])
            for p in range(1,8):
                spec=max(spec,abs(np.trace(np.linalg.matrix_power(U,p))-np.sum(analytic**p))/n)
    cases=[]
    for t in [.2,.75]:
        a=np.arcsin(np.sqrt(t))
        cases.append({'t':t,'coherent_cone_speed':float(np.sin(a)),'causal_support_speed':1,'twirled_product_shock_speed':t if t==.2 else None})
    # exact support and long-time ballistic second moment in coherent walk
    n=4096; pairs=np.arange(0,n,2); odds=np.arange(1,n,2); wrap=(odds+1)%n
    def layer(psi,i,j,a):
        x,y=psi[i].copy(),psi[j].copy()
        psi[i]=np.cos(a)*x+1j*np.sin(a)*y
        psi[j]=1j*np.sin(a)*x+np.cos(a)*y
    packets=[]
    for a,b in [(.3,.3),(.3,.7),(np.pi/3,np.pi/3),(np.arcsin(np.sqrt(.2)),np.arcsin(np.sqrt(.2)))]:
        k=np.linspace(.000001,np.pi-.000001,100000)
        predicted=float(np.trapezoid(v(k,a,b)**2,k)/np.pi)
        psi=np.zeros(n,complex); center=n//2; psi[center]=1
        for step in range(1,401):
            layer(psi,pairs,pairs+1,a);layer(psi,wrap,odds,b)
            if step in [100,400]:
                p=abs(psi)**2; coords=(np.arange(n)-center)/2
                ms=float(np.dot(coords**2,p)/step**2)
                outside=float(p[abs(coords)>step+1].sum())
                assert abs(p.sum()-1)<1e-11 and outside<1e-20
                packets.append({'a':a,'b':b,'steps':step,'second_moment_per_step2':ms,'predicted':predicted,'outside':outside})
    assert worst<1e-13 and spec<1e-12 and speed<1e-7 and slope<1e-6
    assert max(abs(r['second_moment_per_step2']-r['predicted']) for r in packets if r['steps']==400)<.004
    print(json.dumps({'status':'pass','random_block_checks':nchecks,'unitarity_trace_residual':worst,'ring_power_residual':spec,'group_speed_residual':speed,'derivative_residual':slope,'cases':cases,'packets':packets},indent=2))
if __name__=='__main__':main()
