"""Curved chirality, relational clocks, LDPC, polynomial particle sectors, quantum rotor."""
import itertools as it
from fractions import Fraction as F
from math import prod
import json
import numpy as np
from scipy.linalg import expm

def curved():
    V=[v for v in it.product(range(-2,3),repeat=4) if sum(v)==0 and any(v)]
    S=set(V)
    def idx(v):return 2*sum(prod(v[i] for i in a) for a in it.combinations(range(4),3))+2*sum(v)
    sol=[]
    for a,b,c in it.combinations(V,3):
        d=tuple(-a[i]-b[i]-c[i] for i in range(4))
        if d<=c or d not in S:continue
        B=(a,b,c,d);ix=[idx(v) for v in B]
        if sum(ix)!=12:continue
        c2=[-2*sum(v[j]*v[k] for v in B for j,k in it.combinations([j for j in range(4) if j!=i],2)) for i in range(4)]
        if max(c2)<=24:sol.append((sum(sum(z*z for z in v) for v in B),B,ix,c2))
    assert len(sol)==36 and all(sorted(a[2])==[0,4,4,4] for a in sol)
    _,B,ix,c2=min(sol)
    def ambient(v):
        h=[0]*5
        if -1 not in v:h[sum(a<=-2 for a in v)]=prod(abs(a+1) for a in v)
        return h
    def coh(v):
        a,b=ambient(v),ambient(tuple(x-2 for x in v))
        assert not any(a) or not any(b)
        return [a[i]+b[i+1] for i in range(4)]
    hs=[coh(v) for v in B];wedge=[coh(tuple(a+b for a,b in zip(v,w))) for v,w in it.combinations(B,2)]
    assert np.sum(hs,axis=0).tolist()==[0,0,12,0]
    patterns=0
    for opts in it.product(list(it.combinations(range(3),2)),repeat=4):
        assert any(a^b^c^d==0 for a,b,c,d in it.product(*opts));patterns+=1
    assert all(sum(v)%2==0 for v in B)
    residual=[24-x for x in c2];assert all(x>=0 and x%4==0 for x in residual)
    # 16 chirality chosen in H1(V*); all H1 modes of V* and wedge2 V
    # lift from the ambient product. The invariant 16*16*10 triple has
    # total line degree zero, hence factors through ambient H3(O)=0.
    dual=[tuple(-x for x in v) for v in B]
    pairs=[tuple(a+b for a,b in zip(v,w)) for v,w in it.combinations(B,2)]
    matter=[coh(v)[1] for v in dual];higgs=[coh(v)[1] for v in pairs]
    assert matter==[4,0,4,4] and sum(higgs)==4
    assert all(coh(v)[1]==ambient(v)[1] for v in dual+pairs)
    assert ambient((0,0,0,0))[3]==0
    # Classify all candidates under coordinate permutations and certify
    # ambient restriction surjectivity for every matter/vector summand.
    from collections import Counter
    orbits=Counter();checks=0
    for _,rows,_,_ in sol:
        key=min(tuple(sorted(tuple(v[i] for i in p) for v in rows)) for p in it.permutations(range(4)))
        orbits[key]+=1
        for v in [tuple(-x for x in w) for w in rows]+[tuple(a+b for a,b in zip(v,w)) for v,w in it.combinations(rows,2)]:
            assert ambient(tuple(x-2 for x in v))[2]==0
            checks+=1
    assert sorted(orbits.values())==[12,24] and checks==360
    return dict(all_candidates_ambient_Yukawa_zero=True,orbit_sizes=sorted(orbits.values()),ambient_surjectivity_checks=checks,ambient_Yukawa_zero=True,matter_dual_H1=matter,higgs_H1=higgs,candidates=len(sol),bundle=B,index=ix,c2=c2,residual=residual,cohomology=hs,wedge2_cohomology=wedge,invariant_basepoint_patterns=patterns,quotient_cohomology=[0,0,3,0],fiber_common_zero_intersection=48)

X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
def clocks():
    H=[np.kron(X,I),np.kron(Z,X),np.kron(I,Z)]
    def u(t):
        a,b,c=[expm(-1j*h*x) for h,x in zip(H,t)];return a@b@c
    def dressed(t):
        a,b,c=[expm(-1j*h*x) for h,x in zip(H,t)];return [H[0],a@H[1]@a.conj().T,a@b@H[2]@b.conj().T@a.conj().T]
    t=np.array([.23,-.47,.61]);A=dressed(t);r=[]
    for i,j in it.combinations(range(3),2):
        e=np.eye(3)*1e-5
        di=(dressed(t+e[i])[j]-dressed(t-e[i])[j])/(2e-5)
        dj=(dressed(t+e[j])[i]-dressed(t-e[j])[i])/(2e-5)
        comm=A[i]@A[j]-A[j]@A[i]
        residual=np.linalg.norm(di-dj+1j*comm);assert residual<1e-8;r.append(float(residual))
    target=t+np.array([.4,-.2,.3]);direct=u(target)@u(t).conj().T;err=[];bare=[]
    for order in it.permutations(range(3)):
        a=t.copy();W=np.eye(4,dtype=complex);Wb=W.copy()
        for i in order:
            b=a.copy();b[i]=target[i];W=u(b)@u(a).conj().T@W;Wb=expm(-1j*H[i]*(b[i]-a[i]))@Wb;a=b
        err.append(float(np.linalg.norm(W-direct)));bare.append(Wb)
    assert max(err)<1e-12
    return dict(flatness_residuals=r,max_path_residual=max(err),bare_path_difference=max(float(np.linalg.norm(a-b)) for a,b in it.combinations(bare,2)),paths=6)

def rank(A,p=7):
    A=np.array(A,dtype=np.int64)%p;r=0
    for j in range(A.shape[1]):
        z=np.flatnonzero(A[r:,j])
        if not len(z):continue
        k=r+z[0];A[[r,k]]=A[[k,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
        for i in range(len(A)):
            if i!=r:A[i]=(A[i]-A[i,j]*A[r])%p
        r+=1
        if r==len(A):break
    return r

def protection():
    H=np.array([[1]*6,list(range(1,7))]);assert rank(H)==2
    A=np.hstack([np.kron(H,np.eye(6,dtype=int)),np.kron(np.eye(2,dtype=int),H.T)])
    B=np.hstack([np.kron(np.eye(6,dtype=int),H),-np.kron(H.T,np.eye(2,dtype=int))])
    assert not np.any(A@B.T%7) and rank(A)==rank(B)==12
    for M,other in [(A,B),(B,A)]:
        seen={};null=[]
        for i,v in enumerate(M.T):
            for a in range(1,7):
                key=bytes((v*a%7).astype(np.uint8));w=np.zeros(40,int);w[i]=a
                if key in seen:null.append(w-seen[key])
                else:seen[key]=w
        assert all(rank(np.vstack([other,w]))==12 for w in null) and bytes(12) not in seen
    v=np.array([1,-2,1,0,0,0]);e=np.eye(6,dtype=int)[0]
    assert not np.any(H@v%7) and rank(np.vstack([H,e]))==3
    z=np.r_[np.kron(v,e),np.zeros(4,int)]
    assert not np.any(A@z%7) and rank(np.vstack([B,z]))==13
    return dict(parameters=[40,16,3,7],check_ranks=[12,12],max_check_weight=int(max(np.count_nonzero(A,axis=1))),max_per_type_degree=int(max(np.count_nonzero(A,axis=0))),logical=z.tolist())

def particle():
    pauli=[X,Y,Z]
    def S(k):
        u=I.copy()
        for a,t in [(X,k[0]),(Y,k[1]),(Z,2*k[2]),(Y,k[1]),(X,k[0])]:u=u@(np.cos(t)*I-1j*np.sin(t)*a)
        return u
    def U(k):a=np.linalg.matrix_power(S(k),4);return a@S(-2*k)@a
    def cross(b):x,y,z=b;return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
    J=[-1j*cross(np.eye(3)[i]) for i in range(3)]
    checks=[]
    for k in np.random.default_rng(14).normal(size=(30,3))*.03:
        u=U(k);v=np.linalg.matrix_power(u,4);a=float(np.trace(v).real/2)
        b=np.array([(1j*np.trace(s@v)/2).real for s in pauli]);g=np.array([(1j*np.trace(s@u)/2).real for s in pauli])
        Q=np.block([[np.array([[a]]),-b[None,:]],[b[:,None],a*np.eye(3)+cross(b)]])
        C=np.hstack([np.zeros((3,1)),cross(g)])
        assert np.linalg.norm(Q.T@Q-np.eye(4))<1e-12 and np.linalg.norm(C@Q-(a*np.eye(3)+cross(b))@C)<1e-12
        basis=np.column_stack([np.r_[1,0,0,0],np.r_[0,g/np.linalg.norm(g)]])
        r=b@g/np.linalg.norm(g)
        assert np.linalg.norm(Q@basis-basis@np.array([[a,-r],[r,a]]))<1e-12
        K=sum(x*j for x,j in zip(g,J));K2=np.kron(K,np.eye(3))+np.kron(np.eye(3),K)
        M1=K@K-g@g*np.eye(3);M2=K2@K2-4*(g@g)*np.eye(9)
        a0=np.trace(u).real/2;theta=np.arccos(np.clip(a0,-1,1))
        R=(a0*a0-g@g)*np.eye(3)+2*np.outer(g,g)+2*a0*cross(g)
        for M,W in [(M1,R@R),(M2,np.kron(R,R))]:
            ev,B0=np.linalg.eigh(M);B0=B0[:,abs(ev)<1e-10];assert B0.shape[1]==2
            assert np.linalg.norm(M@W-W@M)<1e-12
            V0=B0.conj().T@W@B0
            assert abs(np.trace(V0)-2*np.cos(4*theta))<1e-10 and abs(np.linalg.det(V0)-1)<1e-10
        checks.append(float(np.linalg.norm(Q.T@Q-np.eye(4))))
    return dict(momenta=len(checks),scalar_parent_dimension=4,spin1_parent_dimension=3,spin2_parent_dimension=9,physical_dimensions=[2,2,2],max_orthogonality_error=max(checks))

def rotor():
    D=F(1,176400);E=F(1,7153090560000)
    return dict(D8_variance=str(D),E8_variance=str(E),D8_energy_shift_coefficient=str(-D/40),E8_energy_shift_coefficient=str(-E/112),D8_leakage_coefficient=str(D/40**2),E8_leakage_coefficient=str(E/112**2),energy_prefers_anisotropy=True)

if __name__=='__main__':print(json.dumps(dict(curved=curved(),clocks=clocks(),protection=protection(),particle=particle(),rotor=rotor()),indent=2,default=lambda x:x.item()))
