import numpy as np,json
from itertools import product
I=np.eye(3); I9=np.eye(9); w=np.exp(2j*np.pi/3); phi=I.ravel()/np.sqrt(3); P=np.outer(phi,phi.conj())
def sw(d):return np.eye(d*d).reshape(d,d,d*d).transpose(1,0,2).reshape(d*d,d*d)
def exch(d,s):
    S=sw(d);return (np.eye(d*d)+S)/2+w**s*(np.eye(d*d)-S)/2
def apply(v,G,axes):
    sh=v.shape; rest=[i for i in range(len(sh)) if i not in axes];perm=list(axes)+rest
    return (G@v.transpose(perm).reshape(G.shape[1],-1)).reshape([sh[i] for i in perm]).transpose(np.argsort(perm))
def reduced(v,keep):
    D=int(np.prod([v.shape[i] for i in keep])); rest=[i for i in range(v.ndim) if i not in keep]
    a=v.transpose(list(keep)+rest).reshape(D,-1);return a@a.conj().T
def ctr(v,clock,axes,gates):
    out=np.zeros_like(v);x=np.moveaxis(v,clock,-1);y=np.moveaxis(out,clock,-1)
    ss=[a-(a>clock) for a in axes]
    for s,G in enumerate(gates):y[...,s]=apply(x[...,s],G,ss)
    return out
# SU3 invariant generators and the total quadratic Casimir on 3 x conjugate3.
gens=[]
for i,j in [(0,1),(0,2),(1,2)]:
    z=np.zeros((3,3),complex);z[i,j]=z[j,i]=.5;gens.append(z)
    z=np.zeros((3,3),complex);z[i,j]=-.5j;z[j,i]=.5j;gens.append(z)
gens += [np.diag([1,-1,0])/2,np.diag([1,1,-2])/(2*np.sqrt(3))]
charges=[np.kron(g,I)-np.kron(I,g.conj()) for g in gens]
Cas=sum(q@q for q in charges);assert np.max(abs(Cas-3*(I9-P)))<1e-12
# detector charge and non-Abelian covariance, all clock branches
N=np.diag([0,1,1,1]);I4=np.eye(4);Qnum=np.kron(N,I4)+np.kron(I4,N)
symres=0.
for s in range(3):
    V=exch(4,s);assert np.max(abs(V.conj().T@V-np.eye(16)))<1e-12
    assert np.max(abs(V@Qnum-Qnum@V))<1e-12
    for g in gens:
        gg=np.zeros((4,4),complex);gg[1:,1:]=g;J=np.kron(gg,I4)+np.kron(I4,gg)
        symres=max(symres,float(np.max(abs(V@J-J@V))))
    D=I9+(-w**s-1)*P
    for J in charges:symres=max(symres,float(np.max(abs(D@J-J@D))))
assert symres<1e-12
# closed pure amplitude state with R,A,M,Mpurifier,B,C,clock, D_j detector ports
# and neutral occupation records. Internally occupied rail A=colors 1,2,3.
# M is invariant I/3, purified into inaccessible spectator N.
def run(pclock,n):
    dims=[3,4,3,3,3,3,3]+[4]*n+[3]*n
    v=np.zeros(dims,complex)
    # R conjugate, A fundamental; M fundamental, purifier conjugate;
    # B fundamental, C conjugate. All invariant Bell products, no color frame.
    for r,m,b,s in product(range(3),repeat=4):
        v[(r,r+1,m,m,b,b,s)+tuple([0]*(2*n))]=np.sqrt(pclock[s])/np.sqrt(27)
    # capture A_M: identity on rail vacuum; native order3 on occupied block.
    gates=[]
    for s in range(3):
        G=np.eye(12,dtype=complex);G[3:,3:]=exch(3,s);gates.append(G)
    v=ctr(v,6,(1,2),gates)
    # Each fresh detector starts empty; same order3 exchange on rail/detector.
    # Neutral pointer records local detector occupancy, via conditional cyclic shift.
    for j in range(n):
        v=ctr(v,6,(1,7+j),[exch(4,s) for s in range(3)])
        ctrl=np.zeros((12,12))
        for d,k in product(range(4),range(3)):ctrl[3*d+(k+(d>0))%3,3*d+k]=1
        v=apply(v,ctrl,(7+j,7+n+j))
    assert abs(np.sum(abs(v)**2)-1)<1e-12
    # Occupation event: detector record has exactly one increment; no color selected.
    click=v.copy(); click[(slice(None),)*(7+n)+(0,)*n]=0
    pc=float(np.sum(abs(click)**2));assert abs(pc-(1-pclock[0])*(1-.25**n))<1e-12
    # On click A is vacuum, no detector color condition.
    assert np.sum(abs(click[:,1:])**2)<1e-12 and np.sum(abs(click[:,:,:,:,:,:,0])**2)<1e-12
    # All detector registers & records remain isolated. Fresh pair B,C interacts
    # after arbitrary idle time. Two identical fixed order3 contacts yield U^-s.
    for _ in range(2):click=ctr(click,6,(2,4),[exch(3,s) for s in range(3)])
    baseline=reduced(click,(0,4)); F0=float(np.vdot(phi,baseline@phi).real/pc)
    assert abs(F0-11/18)<1e-12
    # Exact invariant decoder singlet phase z_s=-omega^(-s) for retrieval.
    gates=[I9+(-w**(-s)-1)*P for s in range(3)]
    click=ctr(click,6,(4,5),gates)
    # End event is the relational SU3 singlet on R (conjugate), B (fundamental).
    RB=reduced(click,(0,4)); pb=float(np.vdot(phi,RB@phi).real)
    assert abs(pb-pc*13/18)<1e-12
    assert np.max(abs(RB/pc-(11/16*P+5/16*I9/9)))<1e-12
    # Actual neutral endpoint record: controlled shift on invariant singlet.
    rec=np.tensordot(click,np.eye(3)[0],axes=0)
    # P ⊗ X +(I−P)⊗I
    X=np.roll(I,1,axis=0);gate=np.kron(P,X)+np.kron(I9-P,I)
    rec=apply(rec,gate,(0,4,rec.ndim-1))
    assert abs(np.sum(abs(rec[...,1])**2)-pb)<1e-12
    return {'clock_populations':pclock,'detector_ports':n,'closed_dimension':int(np.prod(dims)),'click':pc,'bell_without_decoder':F0,'joint_bell':pb,'conditional_bell':pb/pc,'D2_joint_bound':2*pc/3,'margin':pb-2*pc/3}
cases=[]
for p in ([0,.5,.5],[1/3,1/3,1/3],[.6,.4,0],[.3,.1,.6]):
 for n in (1,2):cases.append(run(p,n))
# General retrieval optimum by explicit one-pair complementary state
# and, at n=1, actual invariant phase attaining Uhlmann bound.
retr=[]
for d in (2,3,5,7):
    q=np.eye(d).ravel()/np.sqrt(d); PP=np.outer(q,q.conj())
    for n in (1,2,3):
        if d**(2*n+2)>200000:continue
        v=np.tensordot(q.reshape(d,d),np.ones(1),axes=0).reshape(d,d)
        for k in range(n):v=np.tensordot(v,q.reshape(d,d),axes=0)
        for k in range(n):v=apply(v,exch(d,1),(1,2+2*k))
        residual=reduced(v,(0,1));lam=.25**n
        assert np.max(abs(residual-(lam*PP+(1-lam)*np.eye(d*d)/d**2)))<1e-12
        Fe=(np.sum(np.sqrt(np.maximum(0,np.linalg.eigvalsh(residual))))/d)**2
        fexact=(np.sqrt(1+(d*d-1)*lam)+(d*d-1)*np.sqrt(1-lam))**2/d**4
        assert abs(Fe-fexact)<1e-12
        if n==1:
            a=(1+w)/2;b=(1-w)/2
            z=np.exp(1j*(np.angle(b)-np.angle(a+b/d)))
            vv=apply(v,np.eye(d*d)+(z-1)*PP,(2,3));Rb=reduced(vv,(0,2))
            assert abs(np.vdot(q,Rb@q).real-Fe)<1e-12
        retr.append({'d':d,'pairs':n,'optimal_retrieval_fidelity':float(Fe),'capture_plus_retrieval':float(.75*Fe+.25/d**2)})
print(json.dumps({'casimir_eigenvalues':np.linalg.eigvalsh(Cas).tolist(),'symmetry_residual':symres,'closed_cases':cases,
'optimal_retrieval_controls':retr,'idle_noise_lambda_threshold_full_qutrit':10/11,'idle_noise_lambda_threshold_coherent':4/11},indent=2))
