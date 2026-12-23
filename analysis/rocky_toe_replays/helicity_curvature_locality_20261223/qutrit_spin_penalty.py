"""Two qutrit spin-1 alignment and finite helicity penalty obstruction."""
import numpy as np,json,math
from fractions import Fraction as F
m=np.array([-1,0,1]);Jz=np.diag(m);Jp=np.zeros((3,3))
for i,a in enumerate(m[:-1]):Jp[i+1,i]=math.sqrt(2-a*(a+1))
Jx=(Jp+Jp.T)/2;Jy=(Jp-Jp.T)/(2j)
D=sum(np.kron(J,J) for J in [Jx,Jy,Jz])
ev=np.linalg.eigvalsh(D)
assert np.max(abs(ev-np.array([-2,-1,-1,-1,1,1,1,1,1])))<1e-12
P=(D+2*np.eye(9))@(D+np.eye(9))/6
assert np.max(abs(P@P-P))<1e-12 and abs(np.trace(P)-5)<1e-12
rows=[]
for j in range(1,8):
 # Supplied local energetic constraint (j²p² - (J·p)²) at lowest p.
 # nearest lower helicity j-1 costs (j²-(j-1)²)p², vanishes as L→∞.
 rows.append({'spin':j,'lowest_unwanted_penalty_over_Delta':[{'N':n,'value':(2*j-1)*(2*math.sin(math.pi/n))**2} for n in [8,16,32,64,128,256]],'STF_dimension':2*j+1,'physical_nonzero_p_helicities':2,'constraint_rank':2*j-1,'zero_p_constraint_rank':0})
print(json.dumps({'qutrit_pair_SdotS_eigenvalues':ev.tolist(),'spin2_projector_rank':float(np.trace(P).real),'ferromagnetic_gap_over_J':2,'rows':rows},indent=2))
