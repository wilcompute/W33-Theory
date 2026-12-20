"""Phase on H, with theta23 held out. Fit three quantities per archived branch."""
from locked_neutrino import *
def run():
    H=np.array(json.load(open('shell_selector.json'))['polar'])/20
    out=[]
    for f in inputs():
        S,R=charged(f)
        def values(p):
            u,s,phi=p
            B=(u*np.eye(3)+s*(S+np.exp(1j*phi)*H))*.001
            N=R.T@(.5*np.linalg.inv(B)+np.linalg.inv(4*S/3+2*B))@R
            _,m,V=np.linalg.svd(N)
            U=V.conj().T[:,::-1];m=m[::-1]
            P=abs(U)**2;a=P[0,2]
            J=(U[0,0]*U[1,1]*U[0,1].conj()*U[1,0].conj()).imag
            O=np.array([P[0,1]/(1-a),a,P[1,2]/(1-a),np.sqrt((m[1]**2-m[0]**2)/(m[2]**2-m[0]**2))])
            return O,J,m*np.sqrt(.002513/(m[2]**2-m[0]**2))
        def res(p):return ((values(p)[0]-target)/errors)[[0,1,3]]
        hits=[]
        for s,a,phi in itertools.product([-4.,4.,-.4,-40.],[-.075,.15,-.4],[.1,1.5,3.]):
            fit=least_squares(res,[a*s,s,phi],max_nfev=220)
            O,J,m=values(fit.x)
            hits.append(dict(train=2*fit.cost,params=fit.x.tolist(),obs=O.tolist(),J=J,sum_eV=m.sum(),hold_sigma=(O[2]-target[2])/errors[2]))
        hits.sort(key=lambda r:r['train'])
        out.append(dict(best=hits[0],all_starts=hits))
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))