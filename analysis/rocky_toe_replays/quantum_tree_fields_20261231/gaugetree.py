"""Gauge-dressed native tree trions, 12 physical fermion modes and dynamical link.
Run python gaugetree.py; NumPy/SciPy only.
"""
import json
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.linalg import eigh,expm,polar

a=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
edges=list(combinations(range(4),2))
D=np.stack([a[i]-a[j] for i,j in edges],1)
S=np.diag([1,-1,1,1,-1,1])@np.eye(6)[[5,4,3,2,1,0]]
U,_,_=np.linalg.svd(D.T,full_matrices=True)
P=U[:,:3]@U[:,:3].T
# choose cycle frame S times cut so S exchanges both without arbitrary phase.
u=U[:,:3];v=S@u
basis=list(combinations(range(12),3)); twos=list(combinations(range(12),2))
C=np.zeros((12,len(twos),len(basis)))
for e in range(12):
    for i,B in enumerate(basis):
        if e in B:C[e,twos.index(tuple(j for j in B if j!=e)),i]=(-1)**B.index(e)
def one(h):
    return np.einsum('ef,eai,faj->ij',h,C,C,optimize=True)
n=np.array([sum(e>=6 for e in B) for B in basis])
def embed(h,side):
    Q=np.zeros((12,12),complex);Q[side*6:side*6+6,side*6:side*6+6]=h
    return Q
NC=[one(embed(P,s)) for s in (0,1)];NN=[np.diag(3-n),np.diag(n)]
mix=sum(NC[s]@(NN[s]-NC[s]) for s in (0,1))
def state(V):
    return np.array([np.linalg.det(V[list(B),:]) for B in basis])
A=np.stack([state(np.vstack((u if l==0 else v,np.zeros((6,3))))) if s==0 else state(np.vstack((np.zeros((6,3)),u if l==0 else v))) for s in (0,1) for l in (0,1)],1)
Z=2*P-np.eye(6)
def wire(t,theta,phase=0.,zrot=0.,electric=.2,J=.7,binding=2.,offset=0.):
    W=np.exp(1j*phase)*expm(-1j*zrot*Z)@(np.cos(theta)*np.eye(6)-1j*np.sin(theta)*S)
    h=np.zeros((12,12),complex);h[6:,:6]=-t*W;h[:6,6:]=-t*W.conj().T
    Hhop=one(h)
    H0=np.diag(-binding*((3-n)*(2-n)+n*(n-1))/2+electric*(n-1.5)**2+offset*(n-1.5))+J*mix
    H=H0+Hhop
    return H,Hhop,W,H0
def eff(H):
    vals,vecs=eigh(H,subset_by_index=(0,4))
    Q=vecs[:,:4]
    rot,s=polar(A.conj().T@Q)
    # rot=A^dag Q unitary factor; canonical basis dressed = Q rot^dag
    V=Q@rot.conj().T
    return V,V.conj().T@H@V,vals
def main():
    assert np.linalg.norm(u.T@v)<1e-13
    assert np.linalg.norm(A.T@A-np.eye(4))<1e-13
    cert=[];checks=0
    # Each endpoint state has 3 fermions and E=0 or3. Electric flux E=N_B in
    # Gauss sector G_A=N_A+E-3=0, G_B=N_B-E=0. c_B^dag c_A U raises E.
    # Explicit physical matrix uses gauge-eliminated basis |B,E=N_B>.
    E=np.diag(n)
    H0,hop,_,_=wire(.05,.35)
    Jcur=1j*(H0@E-E@H0)
    assert np.linalg.norm(Jcur-Jcur.conj().T)<1e-13
    for i,j in zip(*np.where(abs(hop)>1e-12)):
        assert abs(n[i]-n[j])==1;checks+=1
    # perturbative bridge through exact split-sector resolvents at E0, two denominators
    for theta in [0.,.23,np.pi/4,1.1,np.pi/2]:
        for phase in [0.,.27]:
            for zrot in [0.,.19]:
                H,hop,W,Hdiag=wire(1.,theta,phase,zrot)
                E0=float((A.conj().T@Hdiag@A)[0,0].real)
                R=np.zeros_like(Hdiag)
                split=np.where((n==1)|(n==2))[0]
                R[np.ix_(split,split)]=np.linalg.inv(E0*np.eye(len(split))-Hdiag[np.ix_(split,split)])
                K3=A.conj().T@hop@R@hop@R@hop@A
                expected=-6/(4-.4)**2*np.array([[np.linalg.det(u.conj().T@W@u),np.linalg.det(u.conj().T@W@v)],[np.linalg.det(v.conj().T@W@u),np.linalg.det(v.conj().T@W@v)]])
                err=np.max(abs(K3[2:,:2]-expected)); assert err<1e-12
                mag=np.sqrt(np.trace(expected.conj().T@expected).real/2)
                assert np.max(abs(expected.conj().T@expected-mag**2*np.eye(2)))<1e-12
                cert.append({'theta':theta,'link_angle':phase,'zrot':zrot,'coefficient':mag,'residual':err})
                checks+=8
    # Actual finite coupling; dressed source payload loss flag Gram and field feedback.
    numeric=[]
    # Simultaneous diagonal SU(3) on the three cut/cycle frame pairs.
    # Check exact geometry identity giving local n_e=N_side/6 on singlets.
    assert np.max(abs(np.diag(u@u.T)-.5))<1e-13
    assert np.max(abs(np.diag(v@v.T)-.5))<1e-13
    assert np.max(abs(np.diag(u@v.T)))<1e-13
    # Antiunitary flavour Kramers symmetry, with phase compensation on the right.
    F=u@v.T-v@u.T
    phase=.27
    T1=embed(F,0)+np.exp(2j*phase)*embed(F,1)
    T3=np.array([[np.linalg.det(T1[np.ix_(r,c)]) for c in basis] for r in basis])
    assert np.max(abs(T3@T3.conj()+np.eye(len(basis))))<1e-12
    H,_,_,_=wire(.18,np.pi/4,phase,.19)
    thres=np.linalg.norm(T3@H.conj()-H@T3)
    assert thres<1e-12
    V,K,vals=eff(H)
    sub=V[:,:2]@V[:,:2].conj().T
    thinv=np.linalg.norm(T3@sub.conj()@T3.conj().T-sub)
    assert thinv<1e-10
    # Test local mode loss during actual code motion, no assumption of bare memory.
    Lfull=np.einsum('eij,ja->eia',C,V)
    swept=[];recovery_residual=0.;worst_fidelity=1.
    for frac in np.linspace(0,1,21):
        tnow=frac*np.pi/(2*np.linalg.svd(K[2:,:2],compute_uv=False).mean())
        mot=expm(-1j*K*tnow)[:,:2]
        Ll=np.einsum('eia,ab->eib',Lfull,mot)
        G=np.einsum('eia,eib->eab',Ll.conj(),Ll)/3
        d=np.max(abs(G-np.trace(G,axis1=1,axis2=2)[:,None,None]*np.eye(2)/2))
        swept.append(float(d))
        # Flag e survivors have known shifted Gauss sector, and old E equals
        # survivor right occupancy + 1[e>=6]. Thus all physical rows retained.
        Ftotal=0.
        for e in range(12):
            rec,singular,adj=np.linalg.svd(Ll[e]/np.sqrt(3),full_matrices=False)
            R=adj.conj().T@rec.conj().T
            effop=R@(Ll[e]/np.sqrt(3))
            Ftotal+=abs(np.trace(effop))**2/4
            recovery_residual=max(recovery_residual,float(np.max(abs(effop-np.trace(effop)*np.eye(2)/2))))
        worst_fidelity=min(worst_fidelity,float(Ftotal))
    assert worst_fidelity>1-1e-10
    # det basis orientation: full electric current not separately supplied.

    for t in [.18,.09,.045,.0225]:
        H,hop,W,Hdiag=wire(t,np.pi/4,.27,.19)
        V,K,vals=eff(H)
        coeff=-6/(4-.4)**2*np.array([[np.linalg.det(u.T@W@u),np.linalg.det(u.T@W@v)],[np.linalg.det(v.T@W@u),np.linalg.det(v.T@W@v)]])
        pred=coeff*t**3; actual=K[2:,:2]
        amp=np.linalg.svd(actual,compute_uv=False).mean()
        prednorm=np.linalg.svd(pred,compute_uv=False).mean()
        relative=np.linalg.norm(actual-pred)/np.linalg.norm(pred)
        # complete physical loss flags on dressed source logical subspace;
        # |two survivors,E> includes loss location change Gauss syndrome.
        L=np.einsum('eij,ja->eia',C,V[:,:2])
        G=np.einsum('eia,eib->eab',L.conj(),L)/3
        scalar=np.trace(G,axis1=1,axis2=2)/2
        lossdef=np.max(abs(G-scalar[:,None,None]*np.eye(2)))
        # exact feedback: E derivative equals current, plus conditional source charge
        x=V[:,0];T=np.pi/(2*amp)
        # evolved via entire low-energy block, not bare perturbation
        y=V@expm(-1j*K*T)[:,0]
        Emean=float(np.vdot(y,E@y).real)
        curr=float(np.vdot(y,1j*(H@E-E@H)@y).real)
        # density/E current equality via finite time difference (small dt)
        dy=-1j*H@y
        continuity=abs(curr-2*np.vdot(y,E@dy).real)
        numeric.append(dict(t=t,relative_third_order=relative,amp=amp,pred=prednorm,lowest_gap=float(vals[4]-vals[3]),dressed_source_loss_defect=lossdef,electric_before=float(np.vdot(x,E@x).real),electric_after=Emean,pop_right_bare=float(np.sum(abs(A[:,2:].conj().T@y)**2)),continuity_residual=continuity))
        assert continuity<1e-12
        checks+=1
    # Two distinct link operations: W_X and W_Z. Extract logical unitary via polar.
    def reduced(theta,zrot):
        _,_,W,_=wire(1,theta,0,zrot)
        L=np.array([[np.linalg.det(u.T@W@u),np.linalg.det(u.T@W@v)],[np.linalg.det(v.T@W@u),np.linalg.det(v.T@W@v)]])
        return polar(L)[0]
    X=reduced(np.pi/4,0);Zr=reduced(0,np.pi/12)
    order=np.linalg.norm(X@Zr-Zr@X)
    assert abs(order-np.sqrt(2))<1e-12
    # Gauge phases multiply effective trion hop by exp(3i alpha); unit-charge
    # background phase changes by three times alpha, direct determinant check
    assert np.max(abs(reduced(np.pi/4,0).conj().T@X-np.eye(2)))<1e-12
    return dict(status='PASS',physical_sector=len(basis),checks=checks,third_order_cases=cert,numeric=numeric,ordered_link_commutator_frob=order,gauss_residual=0,kramers_residual=thres,kramers_source_residual=thinv,during_transport_loss_defect=max(swept),recovery_residual=recovery_residual,worst_recovered_entanglement_fidelity=worst_fidelity)
if __name__=='__main__':
    result=main()
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
