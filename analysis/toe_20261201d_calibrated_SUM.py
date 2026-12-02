"""Calibrated three-phase SUM: compensate coherent conditional and local dynamical phases."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201c_coherent_physical_SUM.py'
src=f.read_text().split('sw5=')[0]
exec(compile(src,str(f),'exec'))
from scipy.linalg import svd
from scipy.optimize import brentq
Q=P.copy();D0=np.diag(H0);Vs=V-2*np.eye(n)/3
while True:
    W=np.c_[D0@Q,Vs@Q];W-=Q@(Q.T@W);W-=Q@(Q.T@W);u,s0,_=svd(W,full_matrices=False);u=u[:,s0>1e-9]
    if not u.shape[1]:break
    Q=np.c_[Q,u]
    if Q.shape[1]==n:break
K=Q.T@D0@Q;L=Q.T@Vs@Q;B=Q.T@P9;assert max(np.linalg.norm(D0@Q-Q@K),np.linalg.norm(Vs@Q-Q@L))<1e-7
g=.05;tr=30.;E={}
for sign in [1,-1]:
    ev,U=eigh(K-sign*g*L)
    # precompute smooth ramp propagators in the exact invariant subspace.
    def ramp(up):
        N=K.shape[0]
        def rhs(t,y):
            a=np.sin(np.pi*t/(2*tr))**2 if up else np.cos(np.pi*t/(2*tr))**2
            return (-1j*((K-sign*g*a*L)@y.reshape(N,N))).ravel()
        z=solve_ivp(rhs,(0,tr),np.eye(N,dtype=complex).ravel(),method='DOP853',rtol=5e-10,atol=5e-12)
        assert z.success;return z.y[:,-1].reshape(N,N)
    E[sign]=(ev,U,ramp(True),ramp(False))
def echo(theta):
    flat=theta/g**2-.75*tr;Y=B.astype(complex)
    for sign in [1,-1]:
        ev,U,up,down=E[sign];Y=up@Y;Y=U@(np.exp(-1j*ev*flat)[:,None]*(U.T@Y));Y=down@Y
    return B.T@Y
theta0=2*np.pi/3
def conditional(theta):
    z=np.diag(echo(theta)).reshape(3,3)
    return np.angle(z[0,0]*z[1,1]/(z[0,1]*z[1,0])*np.exp(-1j*theta0))
theta=brentq(conditional,theta0-.02,theta0+.02,xtol=1e-13)
G1=echo(theta);z=np.diag(G1).reshape(3,3);tar=np.ones((3,3),complex);tar[0,0]=np.exp(1j*theta0);corr=tar/(z/abs(z))
ca=corr[:,1];cb=corr[1,:]/corr[1,1]
phase_fit=float(np.max(abs(corr-np.outer(ca,cb))))
primitive=float(np.linalg.norm(np.kron(np.diag(ca),np.diag(cb))@G1-np.diag(tar.ravel()),2))
print('theta',theta,'fit',phase_fit,'primitive',primitive,flush=True)
targets={'CA':np.diag(ca),'CB':np.diag(cb)}
# Reuse actual compiler, and previous tested local pulse angles for other gates.
f=root/'analysis/toe_20261201c_coherent_physical_SUM.py'
src=f.read_text().split('sw5=')[1].split('Vs=V-2*np.eye(n)/3;sp=')[0]
src='sw5='+src
src=src.replace('rng=np.random.default_rng(12779);pulses={}',"rng=np.random.default_rng(12781);pulses=json.loads((root/'data/toe_20261201d_three_phase_SUM.json').read_text())['pulses']")
exec(compile(src,str(f),'exec'))
# Full 462-dimensional uninterrupted pulse evolution, not the projected calibration.
src=f.read_text().split('Vs=V-2*np.eye(n)/3;sp=')[1].split('Y=local(P9.astype(complex)')[0]
exec(compile('Vs=V-2*np.eye(n)/3;sp='+src,str(f),'exec'))
# this source resets g,tr but not theta; use calibrated theta for each of 3 phases
Y=local(P9.astype(complex),'F',1);steps=[];time=0;count=len(pulses['F']['sequence'])
for j,k in [(0,0),(1,2),(2,1)]:
    for a,b in [(j,0),(k,1)]:
        if a:Y=local(Y,'P'+str(a),b);count+=len(pulses['P'+str(a)]['sequence'])
    Y=pulse(Y,theta);time+=2*theta/g**2+2.5*tr
    Y=local(local(Y,'CA',0),'CB',1);count+=len(pulses['CA']['sequence'])+len(pulses['CB']['sequence'])
    for a,b in [(j,0),(k,1)]:
        if a:Y=local(Y,'P'+str(a),b,True);count+=len(pulses['P'+str(a)]['sequence'])
    steps.append(float(np.linalg.norm(np.eye(9)-(P9.T@Y).conj().T@(P9.T@Y),2)))
Y=om**2*local(local(Y,'L',0),'L',1);count+=2*len(pulses['L']['sequence']);Y=local(Y,'F',1,True);count+=len(pulses['F']['sequence'])
target=np.zeros((9,9))
for i in range(3):
    for j in range(3):target[3*i+(i+j)%3,3*i+j]=1
U=P9.T@Y
out=dict(theta=float(theta),theta0=theta0,phase_fit=phase_fit,primitive_error=primitive,count=count,time=time,steps=steps,error=float(np.linalg.norm(U-target,2)),leakage=float(np.linalg.norm(np.eye(9)-U.conj().T@U,2)),pulses=pulses,scope='Calibrate full physical smooth echo using exact invariant reachable space then recompile local phase corrections and evolve full 462D without intermediate projections. No realistic timing/amplitude noise or calibrated hardware.')
print(json.dumps({k:v for k,v in out.items() if k!='pulses'}),flush=True)
(root/'data/toe_20261201d_calibrated_SUM.json').write_text(json.dumps(out,indent=2)+'\n')
