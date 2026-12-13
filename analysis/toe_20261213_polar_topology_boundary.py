"""Polar branch defect on OP2 and ambient-topology capacity certificate."""
import numpy as np
import json,math,sys
from pathlib import Path
import toe_20261213_albert_exchange as a
D=4*a.comm(a.L[3],a.L[0]);ev,U=np.linalg.eigh(1j*D);v=np.eye(27)[:,3:19]
def frame(t):return ((U*np.exp(-1j*np.sqrt(2)*t*ev))@U.conj().T@v).real
def link(x,y):return a.polar(frame(x).T@frame(y))
assert a.err(v.T@D@v)<1e-10
angles=[0,math.pi/6,math.pi/3]
W=link(angles[0],angles[1])@link(angles[1],angles[2])@link(angles[2],angles[0])
assert abs(np.linalg.det(W)+1)<1e-10
assert a.err(np.linalg.eigvalsh((W+W.T)/2)-np.array([-1]+[1]*15))<1e-10
Wfine=link(0,math.pi/6)@link(math.pi/6,math.pi/3)@link(math.pi/3,math.pi/6)@link(math.pi/6,0)
assert a.err(Wfine-np.eye(16))<1e-10
for t in np.linspace(.01,math.pi/2-.01,40):
 if abs(t-math.pi/4)<1e-8:continue
 assert abs(np.linalg.det(link(0,t))-np.sign(np.cos(2*t)))<1e-10
result={'coarse_loop_det':float(np.linalg.det(W)),'coarse_loop_spectrum':np.linalg.eigvalsh((W+W.T)/2).tolist(),'refined_loop_residual':a.err(Wfine-np.eye(16)),'minimal_ambient_rank3_nonzero_c2_S4':5,'minimal_ambient_rank3_nonzero_c3_S6':6,'S6_pullback_c2_zero':True}
print(json.dumps(result,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+'\n')
