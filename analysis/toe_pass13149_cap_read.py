"""Pass 13149a2: read the balls of toe_pass13149_cap: entropy per flat surface and per true surface of a round world of 5880 texts (volume held by
the texts of the ball gives its angle on the sphere).  Mean over centres.  usage: cap_read.py"""
import glob
import json

import numpy as np
from scipy.optimize import brentq
L=lambda w:[json.load(open(f))["rows"] for f in sorted(glob.glob(f"../data/toe_pass13149_cap_{w}_*.json"))]
fl,rr=L("flat"),L("round"); print(len(fl),len(rr))
R=(5880/2/np.pi**2)**(1/3); T=[]
for k in range(9):
    N=fl[0][k]["texts"]; chi=brentq(lambda c:(2*c-np.sin(2*c))/2/np.pi-N/5880,1e-3,3.1); A=4*np.pi*R**2*np.sin(chi)**2; Af=4*np.pi*(3*N/4/np.pi)**(2/3)
    S=np.array([q[k]["S"] for q in rr]); Sf=np.mean([q[k]["S"] for q in fl]); T.append((N,A,Af,S.mean(),S.std(ddof=1)/len(S)**.5,Sf))
    print(N,"A",round(A,1),"Af",round(Af,1),"flat/Af",round(Sf/Af,4),"round/A",round(S.mean()/A,4),"round/Af",round(S.mean()/Af,4),"+-",round(S.std(ddof=1)/len(S)**.5/Af,4),"cut",round(fl[0][k]["cut"]/Af,3),round(np.mean([q[k]["cut"] for q in rr])/A,3))
T=np.array(T); m=T[:,0]>=60
for nm,y,a in (("flat",T[:,5],T[:,2]),("round, true surface",T[:,3],T[:,1]),("round, flat surface",T[:,3],T[:,2])):
    X=np.stack([a,np.ones(9)],1)[m]; z=np.linalg.lstsq(X,y[m],rcond=None)[0]; print(nm,z,"misfit %",np.round(100*(X@z/y[m]-1),1))
json.dump([dict(zip(("texts","surface_round","surface_flat","S_round","S_round_error","S_flat"),map(float,x))) for x in T],open("../data/toe_pass13149_cap_read.json","w"),indent=1)
