"""Count the mandatory scalar partner in a flat five-dimensional gauge tower."""
import json,numpy as np,itertools
def run():
    # real minimal scalar, real conformal, Weyl, gauge incl. ghosts
    W=np.array([[1,1,4,-22],[1,0,1,-4],[1,1,-2,2]])
    prior=np.array([[0,0,6,1],[0,30,2,2],[0,0,12,2]])
    assert np.array_equal(prior@W.T,np.outer([2,-6,4],[1,1,-5]))
    # Eliminate simultaneous total gauge, curvature and vacuum weights.
    assert np.array_equal(np.array([-1,6,1])@W,[6,0,0,0])
    # Single explicit vector with f=sech^4; four-vector on H2, A_y partner on H1.
    # Weyl components of a 5D Dirac with mass 2 tanh lie on H2,H1.
    # Find smallest 5D tower in this pairing ansatz with arbitrary scalar xi.
    # Full-line free spectators H0, allowed additional scalar profiles.
    # beta and vacuum imply W_i=(beta_i-vac_i+24 V_i)/6
    z=np.array([1,-3,2])
    solutions=[]
    for scale in range(1,9):
        for v2,v0 in itertools.product(range(13),repeat=2):
            vector=np.array([v2,0,v0])
            weyl=scale*z+4*vector
            if min(weyl)<0:continue
            solutions.append((scale,v2,v0))
    assert not solutions
    # Reciprocal kinetic factors put a second vector tower on H1.
    # A constant logarithmic derivative of 2 supplies H0 and its own partner.
    v=np.array([1,2,2])
    w=z+4*v
    mandatory=v[[1,0,2]]
    scalars=6*v-3*z
    extra=scalars-mandatory
    xi=scalars/(6*extra)
    assert w[0]==w[1] and w[2]%2==0
    M=np.stack([scalars+4*w-22*v,scalars-6*xi*extra+w-4*v,scalars-2*w+2*v],axis=1)
    assert np.allclose(M,np.outer(z,[1,1,-5]))
    y=np.linspace(-6,6,801)
    for a,b,l,r in [(-2*np.tanh(y),-2/np.cosh(y)**2,2,1),
                      (2*np.tanh(y),2/np.cosh(y)**2,1,2),(2,0,0,0)]:
        assert np.allclose(a*a+b,4-l*(l+1)/np.cosh(y)**2)
        assert np.allclose(a*a-b,4-r*(r+1)/np.cosh(y)**2)
    return dict(reciprocal=dict(vectors=v.tolist(),weyl=w.tolist(),mandatory=mandatory.tolist(),
                    extra=extra.tolist(),xi=xi.tolist(),moments=M.tolist()),unpaired=prior.tolist(),minimal_obstruction=[-1,6,1],paired_solutions=solutions,
                H1_weyl_required_per_scale=-3)
if __name__=='__main__':print(json.dumps(run(),indent=2))