"""Uninterrupted physical encoded SUM: compile all local gates and evolve complete 462D singlet."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201_virtual_exchange_entangler.py'
exec(compile(f.read_text().split('e,U=eigh(eff);rows=[]')[0],str(f),'exec'))
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from scipy.sparse import csr_matrix
from scipy.linalg import eigh
a,U0=eigh(A.reshape(5,5,5,5)[:,0,:,0]);plus=np.where(a>.5)[0];minus=np.where(a<-.5)[0]
one,many=(plus,minus) if len(minus)>=2 else (minus,plus)
C=U0[:,np.r_[one[:1],many[:2]]];P9=P@np.kron(C,C);s=np.array([a[one[0]],a[many[0]],a[many[1]]]);I5=np.eye(5)
om=np.exp(2j*np.pi/3);F=om**np.outer(np.arange(3),np.arange(3))/np.sqrt(3)
P1=np.eye(3);P1[[0,1]]=P1[[1,0]];P2=np.eye(3);P2[[0,2]]=P2[[2,0]]
targets={'F':F,'P1':P1,'P2':P2}
for k,theta in [(1,2*np.pi/3),(2,4*np.pi/3)]:
    z=-(8/9+np.outer(s-1/3,s-1/3)/8);target=np.exp(-1j*2*theta*z)
    corr=np.ones((3,3),complex);corr[0,0]=np.exp(1j*theta);corr/=target
    c=corr[:,1]/np.sqrt(corr[1,1]);assert np.max(abs(np.outer(c,c)-corr))<1e-10
    targets['C'+str(k)]=np.diag(c)
sw5=[sw[j][np.ix_(ix,ix)].reshape(5,5,5,5)[:,0,:,0] for j in range(5)]
rng=np.random.default_rng(12779);pulses={}
for name,target in targets.items():
    target=C@target@C.T+I5-C@C.T
    for L in [30,45,60]:
        seq=[j for k in range(L//5) for j in ([0,2,4,1,3] if k%2==0 else [3,1,4,2,0])]
        def comp(t,jac=False):
            G=[np.cos(v)*I5-1j*np.sin(v)*sw5[j] for j,v in zip(seq,t)];pre=[I5]
            for a in G:pre.append(a@pre[-1])
            e=pre[-1]-target
            if not jac:return np.r_[e.real.ravel(),e.imag.ravel()]
            post=I5;cols=[]
            for k in reversed(range(L)):
                a=post@(-1j*sw5[seq[k]])@pre[k+1];cols.append(np.r_[a.real.ravel(),a.imag.ravel()]);post=post@G[k]
            return np.array(cols[::-1]).T
        for trial in range(3):
            z=least_squares(comp,rng.uniform(-1,1,L),jac=lambda t:comp(t,True),max_nfev=500,ftol=1e-12,gtol=1e-12,xtol=1e-12)
            err=float(np.max(abs(comp(z.x))))
            if err<1e-8:break
        if err<1e-8:break
    assert err<1e-8
    pulses[name]=dict(sequence=seq,angles=z.x.tolist(),error=err)
    print(name,L,err,flush=True)
def local(Y,name,block,inverse=False):
    q=pulses[name];seq=list(zip(q['sequence'],q['angles']))
    if inverse:seq=[(j,-v) for j,v in seq[::-1]]
    for j,t in seq:
        k=j+6*block;Y=np.cos(t)*Y-1j*np.sin(t)*(S.d[k,:,None]*Y+S.o[k,:,None]*Y[S.p[k]])
    return Y
Vs=V-2*np.eye(n)/3;sp=csr_matrix(Vs);g=.05;tr=30.;E={}
for sign in [1,-1]:E[sign]=eigh(np.diag(H0)-sign*g*Vs)
def pulse(Y,theta):
    flat=theta/g**2-.75*tr
    for sign in [1,-1]:
        for up in [True,False]:
            def rhs(t,y):
                a=np.sin(np.pi*t/(2*tr))**2 if up else np.cos(np.pi*t/(2*tr))**2
                z=y.reshape(Y.shape);return (-1j*(H0[:,None]*z-sign*g*a*(sp@z))).ravel()
            sol=solve_ivp(rhs,(0,tr),Y.ravel(),method='DOP853',rtol=2e-9,atol=2e-11);assert sol.success;Y=sol.y[:,-1].reshape(Y.shape)
            if up:
                e,u=E[sign];Y=u@(np.exp(-1j*e*flat)[:,None]*(u.T@Y))
    return Y
Y=local(P9.astype(complex),'F',1);steps=[];time=0;count=len(pulses['F']['sequence'])
for j,k in [(1,1),(1,2),(2,1),(2,2)]:
    Y=local(local(Y,'P'+str(j),0),'P'+str(k),1)
    theta=2*np.pi*((j*k)%3)/3;Y=pulse(Y,theta);time+=2*theta/g**2+2.5*tr
    name='C'+str((j*k)%3);Y=local(local(Y,name,0),name,1)
    Y=local(local(Y,'P'+str(j),0,True),'P'+str(k),1,True)
    count+=2*(len(pulses['P'+str(j)]['sequence'])+len(pulses['P'+str(k)]['sequence'])+len(pulses[name]['sequence']))
    steps.append(dict(j=j,k=k,loss=float(np.linalg.norm(np.eye(9)-(P9.T@Y).conj().T@(P9.T@Y),2))))
    print(json.dumps(steps[-1]),flush=True)
Y=local(Y,'F',1,True);count+=len(pulses['F']['sequence'])
U=P9.T@Y;target=np.zeros((9,9))
for i in range(3):
    for j in range(3):target[3*i+(i+j)%3,3*i+j]=1
out=dict(pulses=pulses,local_exchange_pulse_count=count,entangling_time=time,steps=steps,error=float(np.linalg.norm(U-target,2)),leakage=float(np.linalg.norm(np.eye(9)-U.conj().T@U,2)),norm_error=float(np.linalg.norm(Y.conj().T@Y-np.eye(9),2)),scope='All local U5 controls compiled to nearest-neighbor physical exchanges; full 462D smooth entangling dynamics with no intermediate projections or reset. Local pulses ideal, no duration counted for local controls, no noise or fault tolerance of physical preparation and measurement. Numerical synthesis, not optimized gate count.')
print(json.dumps({k:v for k,v in out.items() if k!='pulses'}),flush=True)
(root/'data/toe_20261201c_coherent_physical_SUM.json').write_text(json.dumps(out,indent=2)+'\n')
