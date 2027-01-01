"""Second-order gauge-invariant particle relay with an intermediate fermion reservoir."""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh
from cg import corner,singlets
P=Path(__file__).parent

def test():
 # One mobile particle, one fixed fundamental color source at left, no other matter.
 # Vertex tensors: (edge half, fixed color source, mobile) on left,
 # (edge half,mobile) on right. State A mobile left,matches j=0;
 # State B mobile right,matches j=1/2; intermediate R occupied, left half j=1/2 right 0.
 A=((0,1,1),(0,0),0)
 R=((1,1,0),(0,0),1)
 B=((1,1,0),(1,1),0)
 for st in (A,R,B):
  assert singlets(st[0]).shape[1]==singlets(st[1]).shape[1]==1
 # Local annihilator into reservoir = gauge singlet scalar CG on half-edge/mobile.
 # Normalize mobile factor to unit ladder, just as prior native CAR simulation.
 a=corner(A[0],R[0],0,2)[0][0,0]*2**.25
 b=corner(B[1],R[1],0,1)[0][0,0]*2**.25
 # Direct Wilson hopping A -> B = annihilate left, create right, by same gauge covariance.
 direct=(corner(A[0],B[0],0,2)[0][0,0]*corner(B[1],A[1],0,1)[0][0,0])*2**.5
 assert abs(a*b-direct)<1e-12
 Delta=2.3;kappa=.8
 H0=np.diag([0.,Delta,0.])
 V=-kappa*np.array([[0.,a,0.],[a,0.,b],[0.,b,0.]])
 d2=np.diag([kappa*kappa*a*a/Delta,0.,kappa*kappa*b*b/Delta])
 target=-kappa*kappa*np.array([[0.,a*b],[a*b,0.]])/Delta
 Q=[0,2];eff=d2[np.ix_(Q,Q)]-V[Q,1,None]@V[None,1,Q]/Delta
 assert np.max(abs(eff-target))<1e-12
 controls=[]
 for h in (.3,.2,.12,.08,.04):
  H=H0+h*h*V+h**4*d2
  w,U=np.linalg.eigh(H);err=float(np.max(abs(w[:2]/h**4-eigvalsh(target))))
  controls.append(dict(h=h,scaled_low_error=err,max_reservoir_occupation=float(np.max(abs(U[1,:2])**2))))
 return dict(ambient_dim=3,physical_dim=2,left_annihilation=a,right_annihilation=b,direct_gauge_hopping=direct,relay_coefficient_matrix=target.tolist(),second_order_error=float(np.max(abs(eff-target))),controls=controls,center_parity=[st[2]==((st[0][0]+st[1][0])%2) for st in (A,R,B)])
if __name__=='__main__':
 d=test();print(json.dumps(d,indent=2));(P/'matter_relay.json').write_text(json.dumps(d,indent=2)+'\n')
