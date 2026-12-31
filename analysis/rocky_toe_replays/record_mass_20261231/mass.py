"""Reconstruct mass from canonical records without feeding back the solved spacetime."""
from star import solve,simpson,np,json
from scipy.integrate import cumulative_simpson
from numpy.polynomial.legendre import leggauss

def records(r,theta,v,q):
    V=np.sin(theta)**2
    A=(np.divide(q*q,V,out=np.zeros_like(q),where=V>0)/r**2+r*r*v*v)/2
    B=r*r*V/2
    log=cumulative_simpson(2*A/r,x=r,initial=0)
    sigma=np.exp(log-log[-1])
    m=cumulative_simpson(sigma*(A+B),x=r,initial=0)/sigma
    return m,sigma,A+B

def boost(M,beta):
    # ADM surface integral of the boosted leading isotropic field at lab time zero.
    z,w=leggauss(80)
    g2=1/(1-beta*beta)
    # h_ij = 2 M diag(1,1,2 gamma^2-1) / sqrt(x^2+y^2+gamma^2 z^2)
    a=2*g2-1
    f=((1+a)*(1-z*z)+2*g2*z*z)/(1+(g2-1)*z*z)**1.5
    return M*(w@f)/4

def check(a):
    r,t,v,q,ref=solve(a,profile=True)
    m,sigma,bare=records(r,t,v,q)
    M=m[-1]
    N=1-2*m/r
    mask=(t>1e-4)
    drift=max(abs((sigma*N*q/r**2)[mask]/np.sin(t[mask])**2-ref['omega']))
    # reconstruct spatial record kinetic term from neighbor projective overlaps
    increments=2*np.sin(np.diff(t)/2)/np.diff(r)
    grad=np.r_[increments[0],(increments[:-1]+increments[1:])/2,increments[-1]]
    coarse=records(r,t,grad,q)[0][-1]
    # Unconstrained charge variation. No preloaded lapse.
    def perturb(s):return records(r,t,v,q*(1+s))[0][-1]
    chemical=(perturb(1e-5)-perturb(-1e-5))/(2e-5*ref['charge'])
    energies=[boost(M,b) for b in [0,.001,.2,.6,.9]]
    inertial=2*(energies[1]-energies[0])/1e-6
    # Weak external shell interaction coefficient in areal radius R.
    def shell(R):return 2*M/(1+np.sqrt(1-2*M/R))
    passive=2*shell(2e5)-shell(1e5)
    assert abs(M-ref['ADM'])<1e-7 and abs(chemical-ref['omega'])<1e-6
    assert max(abs(inertial/M-1),abs(passive/M-1))<1e-6
    return dict(a=a,record=M,active=ref['Komar'],inertia=inertial,shell=passive,
                neighbor_mass=coarse,unweighted=simpson(bare,x=r),frequency=chemical,
                max_clock_error=drift,boosts=energies)
if __name__=='__main__':print(json.dumps([check(a) for a in (.05,.2,.3,.5)],indent=2))
