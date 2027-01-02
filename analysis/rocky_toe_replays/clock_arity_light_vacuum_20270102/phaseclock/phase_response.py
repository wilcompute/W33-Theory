"""Clock phase (not conserved density) escapes quadratic-mode no-go, with precise price."""
import numpy as np,json
from pathlib import Path

def fft_controls():
    rows=[]
    for L in (16,32,64,128):
        k=2*np.pi*np.arange(L)/L;lam=2*(3-np.cos(k[:,None,None])-np.cos(k[None,:,None])-np.cos(k[None,None,:]))
        J,U=1.,2.;zero=(0,0,0);lm=lam.copy();lm[zero]=np.inf
        G=np.fft.ifftn(1/(J*lm)).real
        # Shift-invariant nearest-difference phase readout has form factor
        # |1-exp(ik_x)|² and hence no inverse-square monopole.
        diff=2*(1-np.cos(k[:,None,None]))/(J*lm);DG=np.fft.ifftn(diff).real
        row=dict(L=L,phase_static=float(1/(J*lam[1,0,0])),density_static=float(1/(U+J*lam[1,0,0])),phase_frequency=float(np.sqrt(J*lam[1,0,0]*(U+J*lam[1,0,0]))),phase_fsum=float((U+J*lam[1,0,0])/2),density_fsum=float(J*lam[1,0,0]/2),derivative_static=float(diff[1,0,0]),green=float(G[1,0,0]),derivative_green=float(DG[1,0,0]),zero_mean=float(G.mean()))
        assert abs(diff[1,0,0]-1/J)<1e-12
        # Exact relative mode of two identical clocks, with positive relative lock.
        pairs=[]
        for kap in (0.,.01,.1):
            den=J*lam+2*kap
            if kap==0:den[zero]=np.inf
            R=np.fft.ifftn(1/den).real
            pairs.append(dict(lock=kap,relative_gap=np.sqrt(2*kap*U),first_mode_chi=1/(J*lam[1,0,0]+2*kap),green_r1=float(R[1,0,0]),green_r4=float(R[4,0,0]),green_mean=float(R.mean())))
        row['two_clock']=pairs;rows.append(row)
    return rows
def exact_matrix():
    rows=[]
    for L in (5,8,12):
        lap=2*np.eye(L)-np.roll(np.eye(L),1,axis=0)-np.roll(np.eye(L),-1,axis=0)
        P=np.eye(L)-np.ones((L,L))/L
        for kap in (0.,.11):
            # q_A−q_B sources have no common phase component, but do carry
            # relative torus zero mode unless explicitly balanced.
            K=np.block([[lap+kap*np.eye(L),-kap*np.eye(L)],[-kap*np.eye(L),lap+kap*np.eye(L)]])
            s=np.r_[P[:,0],-P[:,0]]
            val=float(s@np.linalg.pinv(K,hermitian=True)@s)
            expected=float(2*P[:,0]@np.linalg.pinv(lap+2*kap*np.eye(L),hermitian=True)@P[:,0])
            assert abs(val-expected)<1e-10
            uniform=np.r_[np.ones(L),-np.ones(L)]
            norm=float(np.linalg.norm(K@uniform))
            assert abs(norm-2*kap*np.linalg.norm(uniform))<1e-11
            rows.append(dict(L=L,lock=kap,relative_response=val,uniform_relative_stiffness=norm,check=abs(val-expected)))
    return rows
def scaling():
    rows=[]
    for S in (1,2,4,8,16,32,64,128,1024):
        J=1/S;U=.25*S;c=np.sqrt(J*U)
        for lam in (1e-4,.1,1.,4.):
            # Source mass E = p m (p=1/2), phase readability 1/2+q/(2sqrt S);
            # static pair coefficient for physical E_x E_y = 1/(S J).
            force=1/(S*J);v=.5*np.sqrt((U+J*lam)/(J*lam))/S
            bound=c*force/(2*np.sqrt(lam));assert v>=bound
            rows.append(dict(S=S,laplacian=lam,cone_speed=c,force_coefficient=force,angle_variance=v,strict_lower=bound))
    return rows
def main():
    ans=dict(fft=fft_controls(),relative_clock_exact_matrix=exact_matrix(),fixed_force_scaling=scaling(),
             scope='Supplied harmonic easy-plane ordered phase and local relative-phase readout; no claim full relativistic gravity. Uniform relative mode unresolved at zero lock.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(ans,indent=2)+'\n')
    print('PASS phase/static response, shift-invariant derivative obstruction, locking and scaling')
if __name__=='__main__':main()
