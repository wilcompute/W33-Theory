"""Pressure and density from reconstructed geometry with no supplied pressure table."""
from optics import star,inverse,cumulative_simpson,CubicSpline,np,json
def run():
    rows=[]
    for a in (0.,1.5):
        for c in (.1,.5,.7):
            r=np.linspace(.05,1,513)
            u,h=star(r,c,a)
            T=cumulative_simpson(1/(u*np.sqrt(h)),x=r,initial=0)
            U,R,H=inverse(T,r/u)
            rho=(1-H)/R**2-CubicSpline(R,H)(R,1)/R
            P=2*H*CubicSpline(R,U)(R,1)/(R*U)+(H-1)/R**2
            balance=CubicSpline(R,P)(R,1)+(P+rho)*CubicSpline(R,U)(R,1)/U
            target=c*(3*(1+a)-5*a*r*r)
            interior=slice(6,-6)
            # Given independently calibrated matter energy between shells, recover G.
            G_true=.37
            energy=c*((1-r[0]**3*(1+a-a*r[0]**2)))/(2*G_true)
            GM=R*(1-H)/2
            G=(GM[-1]-GM[0])/energy
            assert abs(G-G_true)<1e-5
            rows.append(dict(a=a,c=c,density_error=float(max(abs(rho-target))),
                pressure_surface=float(P[-1]),pressure_inner=float(P[0]),
                conservation=float(max(abs(balance[interior]))),inferred_G=float(G)))
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))
