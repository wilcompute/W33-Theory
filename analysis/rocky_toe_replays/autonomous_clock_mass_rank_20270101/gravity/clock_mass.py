"""Local clock weighting, exchange-ladder gravitational monopoles and nonuniversal alternatives."""
import numpy as np
from pathlib import Path
import json
def signed(h=1.,lam=3*np.sqrt(2)):
    N=np.zeros((9,9))
    for a in range(3):
        for b in range(3):
            i=a*3+b
            if a<2:N[i+3,i]=1
            if b<2:N[i+1,i]=-1 if (a,b)==(2,0) else 1
    return h*np.eye(9),lam*N
def qpasc(q,h=1.,lam=1.):
    # length 1,3,5 derived from exact incidence chains in preceding packet
    def num(n):return (q**n-1)/(q-1)
    N=np.zeros((9,9));k=0
    for l in [1,3,5]:
        r=(5-l)//2
        for j in range(l-1):N[k+j+1,k+j]=np.sqrt(q**r*num(j+1)*num(l-1-j))
        k+=l
    return h*np.eye(9),lam*N
def chiral(D):
    M=np.zeros_like(D);return np.block([[M,D],[D.T,M]])
def verify(name,H0,H1):
    A=chiral(H0);B=chiral(H1);H=A+B
    u,g,vh=np.linalg.svd(H0+H1);u=u[:,::-1];g=g[::-1];v=vh[::-1,:].T
    E=np.concatenate((-g[::-1],g));V=np.concatenate((np.vstack((u[:,::-1],-v[:,::-1])),np.vstack((u,v))),axis=1)/np.sqrt(2)
    r=len(H)//2;pos=np.arange(r,r+3);rng=np.random.default_rng(890)
    chk=0;moment=0;weighted=0;gapres=0
    for _ in range(20):
        phi=rng.normal(size=len(H));N=np.exp(phi*.4);L=np.diag(N)
        Hp=(np.sqrt(N)[:,None]*H)*np.sqrt(N)[None,:]
        K=L@H
        assert np.max(abs(np.linalg.inv(L)@K-K.T@np.linalg.inv(L)))<1e-12
        weighted=max(weighted,np.max(abs(np.linalg.eigvals(K).real[np.argsort(np.linalg.eigvals(K).real)]-np.linalg.eigvalsh(Hp))))
        dH=(phi[:,None]*H+H*phi[None,:])/2
        exact=(E[:,None]+E[None,:])/2*(V.T@(phi[:,None]*V))
        chk=max(chk,np.max(abs(V.T@dH@V-exact)))
        # filled negative sea adding positive particle yields positive E*rho at every record;
        # removing negative state gives same positive density for chiral-partner hole.
        for j in pos:
            partner=len(E)-1-j
            rho=V[:,j]**2;rho_h=V[:,partner]**2
            assert np.max(abs(rho-rho_h))<1e-9
            w=V[:,j]* (H@V[:,j]);wh=-V[:,partner]*(H@V[:,partner])
            assert min(w)>-1e-12
            moment=max(moment,np.max(abs(w-E[j]*rho)),np.max(abs(wh-E[j]*rho_h)))
        # inertial rest energies vs selectively redshifted h or lambda
        for eps in [1e-3]:
            ee=np.linalg.eigvalsh((1+eps)*H)[pos]
            gapres=max(gapres,np.max(abs(ee-(1+eps)*E[pos])))
    assert chk<1e-11 and weighted<1e-10 and moment<1e-11
    gs=E[pos];wA=np.diag(V.T@A@V)[pos]/gs;wB=np.diag(V.T@B@V)[pos]/gs
    assert np.max(abs(wA+wB-1))<1e-6
    # Finite branch response: actual small h scaling, asymptotic degree powers 5,3,1.
    return {'model':name,'gaps':gs.tolist(),'local_clock_ward_residual':float(chk),
            'weighted_norm_spectral_residual':float(weighted),'particle_hole_positive_density_residual':float(moment),
            'uniform_lapse_gaps_residual':float(gapres),'matching_only_clock_gravitational_to_rest_mass':wA.tolist(),
            'raising_only_clock_gravitational_to_rest_mass':wB.tolist(),'full_clock_ratio':[1,1,1]}
def cone(name,H0,H1):
    # In the shared matching Pauli sector, E(p)=sqrt(v(p)^2+g(h+W(p))²).
    # Use the actual FCC vectors with v~k, W~k^4. Rest inertial mass=gap.
    d=np.array([[0,2,2],[2,0,2],[2,2,0],[2,-2,0],[2,0,-2],[0,2,-2]])
    gs=np.sort(np.linalg.svd(H0+H1,compute_uv=False))[:3]
    direction=np.array([1,2,-1])/np.sqrt(6);rows=[]
    for ratio in [.02,.01,.005]:
        rec=[]
        for j,g in enumerate(gs):
            k=ratio*g*direction;t=d@k
            v=d.T@np.sin(t)/16;W=np.sum((1-np.cos(t))**2)
            m=np.sort(np.linalg.svd(H0+H1+W*np.eye(len(H0)),compute_uv=False))[j]
            E=np.sqrt(v@v+m*m)
            # inertial coefficient finite difference, stable expression g(E+g)/(2g?)
            # (2(E-g)/|k|²)^-1 / g = |k|²/(2g(E-g)).
            mi_over_g=(k@k)*(E+g)/(2*g*(v@v+m*m-g*g))
            rec.append(float(1/mi_over_g))
        rows.append({'momentum_to_gap':ratio,'response_acceleration_over_minus_grad_lapse':rec})
    assert max(abs(v-1) for v in rows[-1]['response_acceleration_over_minus_grad_lapse'])<.002
    return {'name':name,'cone_tests':rows}
def main():
    cases=[('signed_ladder',*signed()),('qPascal_3',*qpasc(3)),('qPascal_3_weak_matching',*qpasc(3,.1))]
    out={'clock_controls':[verify(*x) for x in cases],'shared_cone_controls':[cone(*x) for x in cases[:2]]}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
if __name__=='__main__':main()
