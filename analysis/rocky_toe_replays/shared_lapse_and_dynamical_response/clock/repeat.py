import numpy as np,json
from scipy.linalg import eigh
from pathlib import Path
import sys
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/'lapse_flux_and_reversible_exchange'/'clock'

data=json.loads((base/'results.json').read_text())[-1]
N=data['N']; t=data['JT']; f=np.zeros(N,complex)
f[16:64]=np.asarray(data['integer_envelope'])*(+1j)**np.arange(16,64)
f/=np.linalg.norm(f)
rows=[]
for defect in (0,.01,.05):
    allq=[]
    for q in range(3):
        w=np.exp(2j*np.pi*q/3); T=np.roll(np.eye(N,dtype=complex),1,axis=0)
        T[0,-1]=w; T[97,96]*=1+defect
        E,V=eigh(-(T+T.conj().T))
        p=abs(V.conj().T@f)**2
        result=[]
        for r in (1,2,4,8,16):
            a=np.dot(p,np.exp(-1j*E*t*r))/w**r
            # Independent global timing fluctuations ±0.5/J per winding
            # coherently tracked clock state is averaged, no reset or postselection.
            pa=np.dot(p,np.exp(-1j*E*t*r)*np.cos(E*.5)**r)/w**r
            result.append([abs(a)**2,2-2*a.real,2-2*pa.real])
        allq.append(result)
    a=np.asarray(allq)
    rows.append(dict(static_link_error=defect,rounds=[1,2,4,8,16],min_packet_success=a[:,:,0].min(0).tolist(),worst_squared_joint_error=a[:,:,1].max(0).tolist(),worst_mean_squared_joint_error_with_jitter=a[:,:,2].max(0).tolist()))
assert rows[0]['min_packet_success'][0]>.999
print(json.dumps(rows,indent=2))
