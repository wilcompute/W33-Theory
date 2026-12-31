import numpy as np,json
rng=np.random.default_rng(447)
d=3;I4=np.eye(4);J=I4[:,:3];e=I4[:,3];v=I4[:,0];I=np.eye(d);phi=I.ravel()/np.sqrt(d)
def bell_fidelity(W,Jtarget):
    # isometry shape system, bath, input; Jtarget maps logical into target system
    z=np.einsum('si,sbi->b',Jtarget.conj(),W)/d
    return float(np.vdot(z,z).real)
def create(theta,L,profile):
    c=np.cos(theta);s=np.sin(theta);b=c*e+s*v;q=c*v-s*e
    T=np.column_stack([q,I4[:,1],I4[:,2],b]);target=T[:,:3]
    H=np.outer(b,b);D=L+2;HB=np.diag(np.arange(D));tot=np.kron(H,np.eye(D))+np.kron(I4,HB)
    U=np.eye(4*D,dtype=complex)
    # Eigenbasis rotation blocks |q,n+1>, |b,n> (exact energy conservation)
    for n in range(D-1):
        a=n+1;bb=3*D+n;U[np.ix_([a,bb],[a,bb])]=[[c,s],[-s,c]]
    V=np.kron(T,np.eye(D))@U@np.kron(T.T,np.eye(D))
    assert np.max(abs(V.conj().T@V-np.eye(4*D)))<1e-12
    assert np.max(abs(V@tot-tot@V))<1e-10
    if profile=='sine':f=np.sqrt(2/(L+1))*np.sin(np.pi*np.arange(1,L+1)/(L+1))
    elif profile=='uniform':f=np.ones(L)/np.sqrt(L)
    else:f=np.eye(L)[L//2]
    B=np.r_[0,f,0];initial=np.einsum('si,b->sbi',J,B).reshape(4*D,d)
    out=(V@initial).reshape(4,D,d)
    F=bell_fidelity(out,target);over=float(np.dot(B[1:],B[:-1]))
    Eafter=float(np.trace(out.reshape(4,-1).conj().T@H@out.reshape(4,-1)).real/d)
    # initial total system expectation, final storage shift
    pB=np.sum(abs(out)**2,axis=(0,2))/d;EB=float(np.arange(D)@pB-np.arange(D)@(B*B))
    W=s*s/d
    assert abs(Eafter-2*c*c*s*s*(1-over)/d)<1e-12
    assert abs(F-(1-2*s*s*(d-s*s)/d**2*(1-over)))<1e-12
    assert abs(EB+Eafter-W)<1e-10
    assert 1-np.sqrt(F)+1e-12>=s**4/(4*d*(L+2)**2)
    if profile=='sine':assert abs(over-np.cos(np.pi/(L+1)))<1e-12
    return {'theta':theta,'L':L,'profile':profile,'overlap':over,'force':float(-np.sin(2*theta)/d),'quench_work':float(W),'residual_energy':Eafter,'battery_gain':EB,'Bell_fidelity':F,'general_infidelity_root_bound':float(s**4/(4*d*(L+2)**2))}
cases=[create(theta,L,p) for theta in (.2,.5,np.pi/4,1.) for L in (1,2,4,8,16,32) for p in ('sine','uniform','number')]
# Actual active cooling swap and quantum erasure measurement of energy record.
active=[]
for theta in (.2,.5,np.pi/4,1.):
    c,s=np.cos(theta),np.sin(theta);b=c*e+s*v;q=c*v-s*e;T=np.column_stack([q,I4[:,1],I4[:,2],b]);target=T[:,:3];H=np.outer(b,b)
    U=np.eye(8);U[:,[1,6]]=U[:,[6,1]];V=np.kron(T,np.eye(2))@U@np.kron(T.T,np.eye(2))
    tot=np.kron(H,np.eye(2))+np.kron(I4,np.diag([0,1]))
    assert np.max(abs(V@tot-tot@V))<1e-12
    out=(V@np.einsum('si,b->sbi',J,np.array([1.,0.])).reshape(8,d)).reshape(4,2,d)
    F=bell_fidelity(out,target);assert abs(F-(1-2*(d-1)*(1-c)/d**2))<1e-12
    assert np.max(abs(np.einsum('si,sbi->bi',b[:,None].repeat(3,1),out)))<1e-12
    bathenergy=np.sum(abs(out[:,1,:])**2)/d;assert abs(bathenergy-s*s/d)<1e-12
    beta=np.array([c,s]);zero=np.array([1.,0.]);fplus=(zero+beta)/np.sqrt(2*(1+c));fminus=(zero-beta)/np.sqrt(2*(1-c))
    meas=[np.einsum('b,sbi->si',f,out) for f in (fplus,fminus)]
    R=np.diag([-1,1,1]);corrected=[target.T@meas[0],R@target.T@meas[1]]
    exactF=sum(abs(np.trace(K))**2 for K in corrected)/d**2;assert abs(exactF-1)<1e-12
    assert abs(np.linalg.norm(np.outer(fplus,fplus)@np.diag([0,1])-np.diag([0,1])@np.outer(fplus,fplus)) - abs(s)/np.sqrt(2))<1e-12
    active.append({'theta':theta,'Bell_fidelity_no_coherent_bath_readout':F,'bath_energy_gain':float(bathenergy),'coherent_erasure_feedback_F':float(exactF),'plus_probability':float((1+c)/2)})
# random state mixed susceptibility, finite difference actual bright Hamiltonian
sus=[]
for j in range(25):
    A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));rho=A@A.conj().T;rho/=np.trace(rho)
    B=rng.normal(size=(d,3))+1j*rng.normal(size=(d,3));full=J@rho@J.T;C=J@B;analytic=2*np.real(C.conj().T@full@C)
    def energy(x):
        y=e+C@x;y/=np.linalg.norm(y);return np.vdot(y,full@y).real
    h=1e-4;fd=np.zeros((3,3))
    for a in range(3):
      for b in range(3):
        x=np.eye(3)[a]*h;y=np.eye(3)[b]*h
        fd[a,b]=(energy(x+y)-energy(x-y)-energy(-x+y)+energy(-x-y))/(4*h*h)
    err=np.max(abs(fd-analytic));assert err<1e-4
    sus.append(float(err))
print(json.dumps({'battery_cases':cases,'active_reset':active,'susceptibility_fd_max':max(sus)},indent=2))
