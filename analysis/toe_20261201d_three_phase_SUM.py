"""Three selective-phase SUM synthesis, full coherent singlet dynamics."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201c_coherent_physical_SUM.py'
src=f.read_text().split("Y=local(P9.astype(complex)")[0]
# Compile new local phase correction L=diag(1,omega,omega), and use old calibrated controls.
src=src.replace("targets={'F':F,'P1':P1,'P2':P2}","targets={'F':F,'P1':P1,'P2':P2,'L':np.diag([1,om,om])}")
src=src.replace("for L in [30,45,60]:","for L in [25,30,35,40,45,60]:")
exec(compile(src,str(f),'exec'))
# jk = j²+k²+2+[j+k=0] mod 3.
assert all((j*k-j*j-k*k-2-int((j+k)%3==0))%3==0 for j in range(3) for k in range(3))
Y=local(P9.astype(complex),'F',1);steps=[];time=0;count=len(pulses['F']['sequence'])
for j,k in [(0,0),(1,2),(2,1)]:
    for a,b in [(j,0),(k,1)]:
        if a:Y=local(Y,'P'+str(a),b);count+=len(pulses['P'+str(a)]['sequence'])
    theta=2*np.pi/3;Y=pulse(Y,theta);time+=2*theta/g**2+2.5*tr
    for b in [0,1]:Y=local(Y,'C1',b);count+=len(pulses['C1']['sequence'])
    for a,b in [(j,0),(k,1)]:
        if a:Y=local(Y,'P'+str(a),b,True);count+=len(pulses['P'+str(a)]['sequence'])
    steps.append(float(np.linalg.norm(np.eye(9)-(P9.T@Y).conj().T@(P9.T@Y),2)))
Y=om**2*local(local(Y,'L',0),'L',1);count+=2*len(pulses['L']['sequence'])
Y=local(Y,'F',1,True);count+=len(pulses['F']['sequence'])
U=P9.T@Y;target=np.zeros((9,9))
for i in range(3):
    for j in range(3):target[3*i+(i+j)%3,3*i+j]=1
out=dict(pulses=pulses,count=count,entangling_time=time,steps=steps,error=float(np.linalg.norm(U-target,2)),leakage=float(np.linalg.norm(np.eye(9)-U.conj().T@U,2)),norm_error=float(np.linalg.norm(Y.conj().T@Y-np.eye(9),2)),scope='Exact ternary phase identity and uninterrupted 462-dimensional simulation, ideal local exchange controls, no physical noise or local pulse duration.')
print(json.dumps({k:v for k,v in out.items() if k!='pulses'}),flush=True)
(root/'data/toe_20261201d_three_phase_SUM.json').write_text(json.dumps(out,indent=2)+'\n')
