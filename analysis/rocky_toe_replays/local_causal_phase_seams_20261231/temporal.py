import numpy as np, json
from itertools import product
I=np.eye(3); I9=np.eye(9); S=I9.reshape(3,3,9).transpose(1,0,2).reshape(9,9); w=np.exp(2j*np.pi/3)
U=(I9+S)/2+w*(I9-S)/2; t=abs((1-w)/2)**2
bell=I.ravel()/np.sqrt(3)
def apply(v,G,axes):
    sh=v.shape; rest=[i for i in range(len(sh)) if i not in axes]; perm=list(axes)+rest
    return (G@v.transpose(perm).reshape(G.shape[1],-1)).reshape([sh[i] for i in perm]).transpose(np.argsort(perm))
def rho(v,keep):
    ds=int(np.prod([v.shape[i] for i in keep])); rest=[i for i in range(v.ndim) if i not in keep]
    a=v.transpose(list(keep)+rest).reshape(ds,-1);return a@a.conj().T
def routing(L):
    R=lambda x:x%L; A=lambda x:L+x%L; Q=2*L
    # explicit register movement original slot -> destination
    onsite=np.arange(2*L+1);edge=onsite.copy();delay=onsite.copy()
    for x in range(L):onsite[R(x)],onsite[A(x)]=onsite[A(x)],onsite[R(x)]
    for x in range(L):edge[R(x)],edge[A(x-1)]=edge[A(x-1)],edge[R(x)]
    delay[A(-1)],delay[Q]=delay[Q],delay[A(-1)]
    perm=delay[edge[onsite]]
    target=[R(x+1) for x in range(L)]+[Q if x==0 else A(x-1) for x in range(L)]+[A(-1)]
    assert np.array_equal(perm,target)
    return perm
# Entire occupation/color register permutation, not just one-packet sector.
L=3; p=routing(L); n=2*L+1
words=np.array(list(product(range(4),repeat=n)),dtype=np.int8)
out=words[:,np.argsort(p)]
assert len(np.unique(out,axis=0))==4**n
assert np.array_equal(words,out[:,p])
assert np.array_equal(np.sum(words!=0,axis=1),np.sum(out!=0,axis=1))
# Station collision matrix on 3 ports (4 each), memory and clock (3 each).
# Vacuum=0; occupied color=1,2,3. For each clock branch use fixed U or Udag.
C=np.array([np.eye(12,dtype=complex) for _ in range(3)])
for s,G in [(1,U),(2,U.conj().T)]:C[s,3:,3:]=G
def station(v):
    # axes R0,L0,Q,M,clock. All three gates identical, fixed order.
    out=v.copy()
    for s in range(3):
        block=out[...,s]
        for port in range(3):block=apply(block,C[s],(port,3))
        out[...,s]=block
    return out
D=4**3*3**2;mat=np.empty((D,D),complex)
for j in range(D):
    x=np.zeros(D,complex);x[j]=1;mat[:,j]=station(x.reshape(4,4,4,3,3)).ravel()
unitarity=np.max(abs(mat.conj().T@mat-np.eye(D)))
occ=np.array([sum(i!=0 for i in x[:3]) for x in product(range(4),range(4),range(4),range(3),range(3))])
assert unitarity<1e-12 and np.max(abs(mat[occ[:,None]!=occ[None,:]]))<1e-12

def travel(L,v,steps):
    # axes position,color,R,M,clock. Single packet exactly, all other ports vacuum.
    p=routing(L); ports=(0,L,2*L);hist=[]
    for _ in range(steps):
        norm0=np.sum(abs(v)**2)
        for x in ports:
            for s,G in [(1,U),(2,U.conj().T)]:
                v[x,:,:,:,s]=apply(v[x,:,:,:,s],G,(0,2))
        v=v[np.argsort(p)]
        hist.append(np.sum(abs(v)**2,axis=(1,2,3,4)).tolist())
        assert abs(np.sum(abs(v)**2)-norm0)<1e-12
    return v,hist
# Run all geometry choices, same collision at same static ports; first A destroyed.
def capture(L,k,signs):
    v=np.zeros((2*L+1,3,3,3,3),complex)
    for j in range(3):
        for s in signs:v[(-k)%L,j,j,0,s]=1/np.sqrt(3*len(signs))
    v,h=travel(L,v,k+1)
    assert np.sum(np.array(h[-1])>1e-14)==1 and h[-1][1]>1-1e-12
    # Local detector absorbs A and records color=0; all travelling ports now vacuum.
    mem=v[1,0,:,:,:]
    return mem,h
def retrieve(L,k,mem):
    v=np.zeros((2*L+1,3,3,3,3),complex)
    v[L+(k%L),0,:,:,:]=mem
    v,h=travel(L,v,k+2)
    assert np.sum(np.array(h[-1])>1e-14)==1
    return rho(v[2*L-1],(1,0)),h
geom=[];mem0=None
for L in (7,11,19):
 for kA,kB in ((1,1),(2,3),(3,2)):
    for ss in ((1,),(2,),(1,2)):
        m,hA=capture(L,kA,ss);R,hB=retrieve(L,kB,m)
        pa=np.sum(abs(m)**2);pb=np.vdot(bell,R@bell).real
        assert abs(pa-5/6)<1e-12 and abs(pb-25/36)<1e-12
        geom.append({'ring':L,'capture_distance':kA,'release_distance':kB,'signs':ss,'acceptance':float(pa),'joint_bell':float(pb),'fidelity':float(pb/pa)})
        if ss==(1,2) and L==11 and kA==2 and kB==3:mem0=m;paths=[hA,hB]
assert mem0 is not None
X=np.roll(I,1,axis=0);Z=np.diag(w**np.arange(3));pa=np.sum(abs(mem0)**2)
# Exact depolarizing memory noise at vacuum gap via Pauli twirling.
clean,_=retrieve(11,3,mem0)
twirl=np.zeros((9,9),complex)
for x,z in product(range(3),repeat=2):
    m=apply(mem0,np.linalg.matrix_power(X,x)@np.linalg.matrix_power(Z,z),(1,))
    R,_=retrieve(11,3,m);twirl+=R/9
decay=[]
for contraction in (1,.99,.95,.9,.75,.5,0):
 for gap in (0,1,2,4,8,16,32):
    lam=contraction**gap;R=lam*clean+(1-lam)*twirl
    pb=np.vdot(bell,R@bell).real;f=pb/pa;target=(7+43*lam)/60
    assert abs(f-target)<1e-12
    decay.append({'contraction':contraction,'vacuum_ticks':gap,'lambda':lam,'conditional_bell':float(f),'joint_bell':float(pb),'3level_violation':float(pb-2*pa/3),'coherence_violation':float(pb-pa/3)})
# Loss on B can be state-dependent local filter; record actual herald normalization.
loss=[];rng=np.random.default_rng(541)
for i in range(20):
    # random positive local B-success effect K†K<=I
    H=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));Q,_=np.linalg.qr(H);K=Q@np.diag(np.sqrt(rng.random(3)))@Q.conj().T
    Lf=np.kron(I,K);RR=Lf@clean@Lf.conj().T;ph=np.trace(RR).real;pb=np.vdot(bell,RR@bell).real
    # Any random pure rank<=2 state passed through same B filter obeys event bound.
    for j in range(20):
        a=rng.normal(size=(3,2))+1j*rng.normal(size=(3,2));b=rng.normal(size=(2,3))+1j*rng.normal(size=(2,3))
        v=(a@b).ravel();v/=np.linalg.norm(v);v=Lf@v
        assert abs(np.vdot(bell,v))**2<=2*np.vdot(v,v).real/3+1e-12
    loss.append({'herald_joint':float(ph),'bell_joint':float(pb),'dimension3_witness':float(pb-2*ph/3)})
# Independently resolve hidden clock sign retention from coherent data loss.
# Three contacts: first fixed capture sign, then two possibly changed signs.
# Retain actual R,M data and insert independent B in |0>.
sign_tables={}
for s,u,v in product((1,2),repeat=3):
    m,_=capture(11,2,(s,));m=m[:,:,s]/np.sqrt(pa)
    def extract(m,u,v):
        z=np.tensordot(m,I[:,0],axes=0) # R,M,B
        gs=[None,U,U.conj().T]
        z=apply(z,gs[u],(2,1));z=apply(z,gs[v],(2,1))
        return rho(z,(0,2))
    r=extract(m,u,v); rt=np.zeros((9,9),complex)
    for x,z in product(range(3),repeat=2):
        mm=apply(m,np.linalg.matrix_power(X,x)@np.linalg.matrix_power(Z,z),(1,))
        rt+=extract(mm,u,v)/9
    sign_tables[s,u,v]=(r,rt)
    expected=(2/15 if u!=v else 5/6 if u==s else 19/30)
    assert abs(np.vdot(bell,r@bell).real-expected)<1e-12
    expected0=2/15 if u!=v else 7/60
    assert abs(np.vdot(bell,rt@bell).real-expected0)<1e-12
clock=[]
for lam,p,q in product((0,.3,.7,1),(.1,.4,.75,1),(0,.25,.6,1)):
    R=np.zeros((9,9),complex)
    for s,u,v in sign_tables:
        prob=(p*(q if u==s else 1-q)/2) if u==v else (1-p)/4
        r,rt=sign_tables[s,u,v];R+=prob*(lam*r+(1-lam)*rt)
    f=np.vdot(bell,R@bell).real
    # diagonal entries with B nonzero
    bn=sum(R[3*r+b,3*r+b].real for r in range(3) for b in (1,2))
    c=R[4,8].real;cp=R[0,4].real
    target=(p*(7+lam*(31+12*q))+8*(1-p))/60
    assert abs(f-target)<1e-12
    assert abs(bn-p*(.5-lam/20))<1e-12
    assert abs(c-9*lam*p/40)<1e-12 and abs(cp-3*lam*p*(1+q)/20)<1e-12
    pr=2*bn+4*c/9;lr=40*c/(9*pr);qr=None if lam==0 else 20*cp/(3*lr*pr)-1
    assert abs(pr-p)<1e-12 and abs(lr-lam)<1e-12 and (qr is None or abs(qr-q)<1e-12)
    clock.append({'lambda':lam,'p':p,'q':q,'fidelity':float(f),'reconstructed':[float(pr),float(lr),None if qr is None else float(qr)]})
print(json.dumps({'station_dimension':D,'unitarity_residual':float(unitarity),'full_occupation_permutations':4**n,'routing_cases':geom,
 'example_position_distributions':paths,'memory_decay':decay,'coherence_lambda_threshold':13/43,'qutrit_dimension_lambda_threshold':33/43,
 'state_dependent_local_filters':loss,'rank_two_filter_checks':400,'clock_sign_memory_separation':clock},indent=2))
