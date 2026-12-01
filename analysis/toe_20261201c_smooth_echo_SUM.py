"""Full singlet-sector smooth sign echo and encoded SUM synthesis."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201_virtual_exchange_entangler.py'
exec(compile(f.read_text().split('e,U=eigh(eff);rows=[]')[0],str(f),'exec'))
from scipy.integrate import solve_ivp
from scipy.linalg import svd,eigh
# Exact invariant reachable space for H0,V, all 25 input states.
Q=P.copy();D0=np.diag(H0);Vs=V-2*np.eye(n)/3
while True:
    W=np.c_[D0@Q,Vs@Q];W-=Q@(Q.T@W);W-=Q@(Q.T@W)
    u,s,_=svd(W,full_matrices=False);u=u[:,s>1e-9]
    if not u.shape[1]:break
    Q=np.c_[Q,u]
    if Q.shape[1]==n:break
K=Q.T@D0@Q;L=Q.T@Vs@Q;B=Q.T@P
assert max(np.linalg.norm(D0@Q-Q@K),np.linalg.norm(Vs@Q-Q@L))<1e-7
print('reachable',Q.shape[1],flush=True)
ev,UU=eigh(eff);rows=[]
def echo(g,theta,tr):
    # conditional phase theta, total integral g(t)^2=2 theta.
    flat=theta/g**2-.75*tr
    assert flat>=0
    Y=B.astype(complex)
    for sign in [1,-1]:
        for up in [True,False]:
            def rhs(t,y):
                a=np.sin(np.pi*t/(2*tr))**2 if up else np.cos(np.pi*t/(2*tr))**2
                return (-1j*((K-sign*g*a*L)@y.reshape(Y.shape))).ravel()
            sol=solve_ivp(rhs,(0,tr),Y.ravel(),method='DOP853',rtol=2e-9,atol=2e-11)
            assert sol.success;Y=sol.y[:,-1].reshape(Y.shape)
            if up:
                e,u=eigh(K-sign*g*L);Y=u@(np.exp(-1j*e*flat)[:,None]*(u.T@Y))
    U=B.T@Y;target=(UU*np.exp(-1j*ev*2*theta))@UU.T
    return U,dict(g=g,theta=theta,ramp=tr,total_time=4*tr+2*flat,error=float(np.linalg.norm(U-target,2)),leakage=float(np.linalg.norm(np.eye(25)-U.conj().T@U,2)))
for g in [.1,.05]:
    for tr in [5.,15.,30.]:
        U,r=echo(g,np.pi,tr);rows.append(r);print(json.dumps(r),flush=True)
# choose one + and two - or vice versa on each block; align both swaps.
a,U0=eigh(A.reshape(5,5,5,5)[:,0,:,0]);plus=np.where(a>.5)[0];minus=np.where(a<-.5)[0]
one,many=(plus,minus) if len(minus)>=2 else (minus,plus)
C=U0[:,np.r_[one[:1],many[:2]]];P9=np.kron(C,C);s=np.array([a[one[0]],a[many[0]],a[many[1]]])
# actual internal second swap same matrix in product basis.
assert np.linalg.norm(D.reshape(5,5,5,5)[0,:,0,:]-A.reshape(5,5,5,5)[:,0,:,0])<1e-10
g=.05;tr=30.;G1,r1=echo(g,2*np.pi/3,tr);G2,r2=echo(g,4*np.pi/3,tr)
# Remove leading local phases exactly. Desired diagonal exp(i theta P0 tensor P0).
base=[]
for theta,G in [(2*np.pi/3,G1),(4*np.pi/3,G2)]:
    z=-(8/9+np.outer(s-1/3,s-1/3)/8)
    target=np.exp(-1j*2*theta*z)
    corr=np.ones((3,3),complex);corr[0,0]=np.exp(1j*theta)
    corr/=target
    assert np.max(abs(corr-corr[:,1,None]*corr[1,None,:]/corr[1,1]))<1e-10
    base.append(np.diag(corr.ravel())@(P9.T@G@P9))
CZ=np.eye(9,dtype=complex)
for j,k in [(1,1),(1,2),(2,1),(2,2)]:
    a=np.eye(3);a[[0,j]]=a[[j,0]];b=np.eye(3);b[[0,k]]=b[[k,0]];p=np.kron(a,b)
    CZ=p.T@base[(j*k)%3-1]@p@CZ
omega=np.exp(2j*np.pi/3);F=omega**np.outer(np.arange(3),np.arange(3))/np.sqrt(3)
SUM=np.kron(np.eye(3),F.conj().T)@CZ@np.kron(np.eye(3),F)
target=np.zeros((9,9)); 
for a in range(3):
    for b in range(3):target[3*a+(a+b)%3,3*a+b]=1
out=dict(reachable=int(Q.shape[1]),rows=rows,primitive=[r1,r2],SUM_error=float(np.linalg.norm(SUM-target,2)),SUM_projection_loss=float(np.linalg.norm(np.eye(9)-SUM.conj().T@SUM,2)),scope='Actual smooth ramp evolution with exact reachable sector reduction, leading local corrections and ideal intervening single-block gates. Composed projected primitives assume leakage removed between primitives; not complete coherent physical SUM nor circuit fault tolerance.')
print(json.dumps(out),flush=True)
(root/'data/toe_20261201c_smooth_echo_SUM.json').write_text(json.dumps(out,indent=2)+'\n')
