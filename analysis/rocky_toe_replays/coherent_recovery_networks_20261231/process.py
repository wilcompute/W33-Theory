import numpy as np,json
from scipy.linalg import polar,eigh
I4=np.eye(4);J=I4[:,:3];e=I4[:,3];d=3
def Q(b):return np.outer(b,b.conj())
def direct(b,c):
    q=Q(b);r=Q(c);T,_=polar((I4-r)@(I4-q)+r@q);assert np.max(abs(T@q@T.conj().T-r))<1e-12
    return T
def F(b,n,D):
    p=I4-Q(b);q=Q(b)
    return np.kron(p,np.eye(D)[:,n:n+1])+np.kron(q,np.eye(D)[:,n-1:n])
def lift(b,c,V,D,bound):
    # Map one geometry fiber to another, with specified interior physical unitary.
    W=np.zeros((4*D,4*D),complex)
    for n in range(1,D):W+=F(c,n,D)@V@F(b,n,D).conj().T
    # on edge-of-ladder shells use boundary-specific map preserving energy
    W+=np.kron((I4-Q(c))@bound@(I4-Q(b)),np.diag([1]+[0]*(D-1)))
    W+=np.kron(Q(c)@bound@Q(b),np.diag([0]*(D-1)+[1]))
    Hb=np.kron(Q(b),np.eye(D))+np.kron(I4,np.diag(np.arange(D)))
    Hc=np.kron(Q(c),np.eye(D))+np.kron(I4,np.diag(np.arange(D)))
    assert np.max(abs(W.conj().T@W-np.eye(4*D)))<1e-12
    assert np.max(abs(Hc@W-W@Hb))<1e-12
    return W
# single raw quench followed by energy-conserving recovery; input battery number state
edge=[]
for D in (2,3,5):
 for theta in (.2,.5,np.pi/4,1.):
    b=np.cos(theta)*e+np.sin(theta)*J[:,0];T=direct(e,b)
    R=lift(e,b,I4,D,T);C=lift(b,b,T,D,I4)
    for n in range(1,D):
        inp=np.kron(J,np.eye(D)[:,n:n+1]);raw=R@inp;out=C@raw;target=np.kron(T@J,np.eye(D)[:,n:n+1])
        assert np.max(abs(out-target))<1e-12
        # dephase work ledger after raw step, then recovery
        bell=0;Er=0
        for k in range(D):
            proj=np.kron(I4,np.diag(np.eye(D)[k]));o=C@proj@raw
            z=o.reshape(4,D,3);amp=np.einsum('si,sbi->b',(T@J).conj(),z)/3
            bell+=np.vdot(amp,amp).real
            Er+=np.trace(o.conj().T@np.kron(Q(b),np.eye(D))@o).real/3
        c=np.cos(theta);s=np.sin(theta)
        assert abs(bell-((2+c*c)**2+s**4)/9)<1e-12
        assert abs(Er-2*c*c*s*s/3)<1e-12
        work=np.trace(raw.conj().T@np.kron(Q(b),np.eye(D))@raw).real/3
        assert abs(work-s*s/3)<1e-12
        edge.append({'D':D,'shell':n,'theta':theta,'raw_battery_debit':float(work),'coherent_fidelity':1.,'dephased_fidelity':float(bell),'unrecovered_energy':float(Er)})
# figure-eight graph: two real geometric triangles sharing root. Each comparison
# uses one raw edge then one recovery edge via a physical intermediate flag.
def graph(v2,D):
    rays=[e];frames=[J];completed=[True];edges=[];hol=[]
    for v in (J[:,0],J@v2):
        loop=[e,(e+v)/np.sqrt(2),(e+1j*v)/np.sqrt(2),e]
        node=0;prod=I4.astype(complex)
        for k,(b,c) in enumerate(zip(loop,loop[1:])):
            T=direct(b,c);prod=T@prod
            mid=len(rays);rays.append(c);frames.append(frames[node]);completed.append(False)
            if k==2:dest=0
            else:
                dest=len(rays);rays.append(c);frames.append(T@frames[node]);completed.append(True)
            edges.append((node,mid,lift(b,c,I4,D,T)));edges.append((mid,dest,lift(c,c,T,D,I4)))
            node=dest
        hol.append(J.conj().T@prod@J)
    N=len(rays);size=N*4*D;H0=np.zeros((size,size),complex);K=H0.copy()
    for i,b in enumerate(rays):
        sl=slice(i*4*D,(i+1)*4*D);H0[sl,sl]=np.kron(Q(b),np.eye(D))+np.kron(I4,np.diag(np.arange(D)))
    for a,b,V in edges:
        aa=slice(a*4*D,(a+1)*4*D);bb=slice(b*4*D,(b+1)*4*D)
        K[bb,aa]+=V;K[aa,bb]+=V.conj().T
    assert np.max(abs(H0@K-K@H0))<1e-12
    # physical invariant dark bundle on interior shell n=1, at intermediate
    # keep the SOURCE logical dark frame in the physical identity raw transfer.
    W=np.zeros((size,3*N),complex)
    for i,(b,Fr) in enumerate(zip(rays,frames)):W[i*4*D:(i+1)*4*D,3*i:3*i+3]=F(b,1,D)@Fr
    assert np.max(abs(W.conj().T@W-np.eye(3*N)))<1e-12
    Kr=W.conj().T@K@W;assert np.max(abs(K@W-W@Kr))<1e-12
    assert np.max(abs(H0@W-W))<1e-12
    # exact autonomous evolution; battery always n=1 and dark at completed nodes.
    ev,evc=eigh(H0+K);init=W[:,:3];times=[]
    for t in (.1,.5,1,2,3,5,9):
        psi=evc@(np.exp(-1j*ev*t)[:,None]*(evc.conj().T@init))
        err=np.max(abs(psi-W@W.conj().T@psi));assert err<1e-11
        inter=0.;restore=0.;root=0.;spent=0.
        for i,b in enumerate(rays):
            z=psi[i*4*D:(i+1)*4*D];pr=np.linalg.norm(z)**2/3
            if completed[i]:
                restore+=pr;assert np.max(abs((np.eye(4*D)-np.kron(I4-Q(b),np.diag(np.eye(D)[1])))@z))<1e-11
            else:
                inter+=pr;spent+=np.trace(z.conj().T@np.kron(Q(b),np.eye(D))@z).real/3
            if i==0:root=pr
        times.append({'t':t,'completed_probability':float(restore),'raw_probability':float(inter),'root_return':float(root),'transient_battery_debit':float(spent),'bundle_residual':float(err)})
    return {'vertices':N,'dimension':size,'holonomy_commutator_norm':float(np.linalg.norm(hol[0]@hol[1]-hol[1]@hol[0])),'holonomy_traces':[[float(np.trace(a).real),float(np.trace(a).imag)] for a in hol],
    'effective_spectrum':np.linalg.eigvalsh(Kr).tolist(),'trace_moments':[float(np.trace(np.linalg.matrix_power(Kr,k)).real) for k in range(1,17)],'times':times}
a=graph(np.array([1,1,0])/np.sqrt(2),3);b=graph(np.array([1,0,0]),3)
assert a['holonomy_commutator_norm']>0.1 and b['holonomy_commutator_norm']<1e-12
assert np.max(abs(np.array(a['effective_spectrum'])-b['effective_spectrum']))>1e-3
assert np.max(abs(np.array(a['trace_moments'][:11])-b['trace_moments'][:11]))<1e-8
assert abs(a['trace_moments'][11]-b['trace_moments'][11]+24*(1-np.cos(np.pi/4))**2)<1e-7
print(json.dumps({'single_edges':edge,'noncommuting_graph':a,'commuting_graph':b},indent=2))
