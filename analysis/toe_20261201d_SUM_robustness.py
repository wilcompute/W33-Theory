"""Physical calibrated SUM sensitivity to static exchange amplitude/angle errors and Pauli-twirl audit."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201c_coherent_physical_SUM.py'
source=f.read_text();exec(compile(source.split('sw5=')[0],str(f),'exec'))
data=json.loads((root/'data/toe_20261201d_calibrated_SUM.json').read_text());theta=data['theta'];pulses=data['pulses']
# Actual full-dimensional exchange pulse maps, no projections.
from scipy.sparse import csr_matrix
Vs=V-2*np.eye(n)/3;sp=csr_matrix(Vs);g=.05;tr=30.;flat=theta/g**2-.75*tr
def local(Y,name,block,inverse,delta):
    q=pulses[name];seq=list(zip(q['sequence'],q['angles']))
    if inverse:seq=[(j,-t) for j,t in seq[::-1]]
    for j,t in seq:
        t*=1+delta;k=j+6*block;Y=np.cos(t)*Y-1j*np.sin(t)*(S.d[k,:,None]*Y+S.o[k,:,None]*Y[S.p[k]])
    return Y
def run(de,dl):
    E={sign:eigh(np.diag(H0)-sign*g*(1+de)*Vs) for sign in [1,-1]}
    def pulse(Y):
        for sign in [1,-1]:
            for up in [True,False]:
                def rhs(t,y):
                    a=np.sin(np.pi*t/(2*tr))**2 if up else np.cos(np.pi*t/(2*tr))**2
                    z=y.reshape(Y.shape);return (-1j*(H0[:,None]*z-sign*g*(1+de)*a*(sp@z))).ravel()
                sol=solve_ivp(rhs,(0,tr),Y.ravel(),method='DOP853',rtol=2e-9,atol=2e-11);assert sol.success;Y=sol.y[:,-1].reshape(Y.shape)
                if up:
                    e,u=E[sign];Y=u@(np.exp(-1j*e*flat)[:,None]*(u.T@Y))
        return Y
    Y=local(P9.astype(complex),'F',1,False,dl)
    for j,k in [(0,0),(1,2),(2,1)]:
        for a,b in [(j,0),(k,1)]:
            if a:Y=local(Y,'P'+str(a),b,False,dl)
        Y=pulse(Y);Y=local(local(Y,'CA',0,False,dl),'CB',1,False,dl)
        for a,b in [(j,0),(k,1)]:
            if a:Y=local(Y,'P'+str(a),b,True,dl)
    Y=om**2*local(local(Y,'L',0,False,dl),'L',1,False,dl);Y=local(Y,'F',1,True,dl)
    U=P9.T@Y;K=target.T@U
    pp=[]
    for x in range(3):
        for z in range(3):
            for a in range(3):
                for b in range(3):
                    M=np.kron(np.linalg.matrix_power(X,x)@np.linalg.matrix_power(Z,z),np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b))
                    pp.append([x,z,a,b,float(abs(np.vdot(M,K)/9)**2)])
    loss=float(1-np.trace(K.conj().T@K).real/9)
    assert abs(sum(p[-1] for p in pp)+loss-1)<1e-10
    return dict(entangling_amplitude_error=de,local_angle_error=dl,operator_error=float(np.linalg.norm(K-np.eye(9),2)),worst_leakage=float(np.linalg.norm(np.eye(9)-K.conj().T@K,2)),average_leakage=loss,twirled_nonidentity=float(sum(p[-1] for p in pp[1:])),paulis=pp)
X=np.roll(np.eye(3),1,axis=0);Z=np.diag(om**np.arange(3));target=np.zeros((9,9))
for i in range(3):
    for j in range(3):target[3*i+(i+j)%3,3*i+j]=1
rows=[]
for de,dl in [(0,0),(1e-5,0),(1e-4,0),(1e-3,0),(0,1e-5),(0,1e-4),(0,1e-3),(1e-4,1e-4)]:
    r=run(de,dl);rows.append(r);print(json.dumps({k:v for k,v in r.items() if k!='paulis'}),flush=True)
out=dict(rows=rows,scope='Full coherent 462D sensitivity at fixed nominal calibrated schedule. Systematic static common fractional exchange amplitude and local angle offsets, not physical hardware noise. Pauli weights are mathematical twirl of projected subchannel; leakage average is state-independent only after twirl; no implemented randomized compiling or erasure measurement.')
(root/'data/toe_20261201d_SUM_robustness.json').write_text(json.dumps(out,indent=2)+'\n')
