"""Autonomous real pair-lift shear using a finite oriented virtual controller."""
import numpy as np, itertools as it, math,json
from scipy.linalg import eigh,expm
I=np.eye(2); X=np.array([[0.,1.],[1.,0.]]); Z=np.diag([1.,-1.]);Y=np.array([[0,-1j],[1j,0]])
P1=np.diag([0.,1.])
def kn(*m):
    a=np.array([[1.]])
    for b in m:a=np.kron(a,b)
    return a
def native():
    A=np.array([[-1,0,1,1],[0,-1,1,-1],[1,1,1,0],[1,-1,0,1]])/np.sqrt(3)
    G4=1j*np.array([[0,1,-1,-2],[-1,0,-2,1],[1,2,0,1],[2,-1,-1,0]])/np.sqrt(6)
    G5=1j*np.array([[0,-1,-1,0],[1,0,0,1],[1,0,0,-1],[0,-1,1,0]])/np.sqrt(2)
    pts=list(it.product(range(3),repeat=2));st=list(it.combinations(range(9),3));idx={x:i for i,x in enumerate(st)}
    C=np.zeros((84,4),int)
    for j,v in enumerate([(1,k) for k in range(3)]+[(0,1)]):
        u=set(pts)
        while u:
            a=min(u);line=[((a[0]+t*v[0])%3,(a[1]+t*v[1])%3) for t in range(3)]
            z=[pts.index(x) for x in line];C[idx[tuple(sorted(z))],j]=(-1)**sum(x>y for x,y in it.combinations(z,2));u.difference_update(line)
    pairs=list(it.combinations(range(9),2));idx2={x:i for i,x in enumerate(pairs)}
    ann=[]
    for k in range(9):
        D=np.zeros((36,84),int)
        for j,a in enumerate(st):
            if k in a:D[idx2[tuple(x for x in a if x!=k)],j]=(-1)**a.index(k)
        ann.append(D)
    D=np.concatenate([a@C for a in ann],axis=1)
    assert np.array_equal(D.T@D,np.eye(36,dtype=int))
    def lift(h):
        P=D@kn(np.eye(9),h)@D.T/3
        return sum(a.T@P@a for a in ann)
    return A,G4,G5,C/np.sqrt(3),lift
def verify():
    A,G4,G5,C,lift=native(); assert np.allclose(A@A,np.eye(4))
    M=np.eye(8);P0=np.array([[1.],[0.]]);Pex=np.array([[0.],[1.]])
    cplus=np.array([[1.],[1j]])/np.sqrt(2);cminus=cplus.conj()
    native_embed=kn(I,C,I)
    maxid=maxdressed=maxgate=maxbranch=maxret=maxsym=0.;cases=0;rows=[]
    for angle in (0.,.3,1.1,math.pi/2,2.4):
        G=math.cos(angle)*G4+math.sin(angle)*G5
        B=1j*A@G;assert np.max(abs(B.imag))<1e-12; B=B.real
        S=kn(A,X)+kn(B,Z); K=kn(G,Y); P=(M+K)/2
        assert np.max(abs(K.imag))<1e-12;K=K.real;P=P.real
        maxid=max(maxid,np.max(abs(S@S-4*P)))
        Sp=kn(lift(A),X)+kn(lift(B),Z)
        for Delta,g in ((.5,.7),(3.,.4),(20.,.3)):
            Omega=math.hypot(Delta,4*g); chi=.5*math.atan2(4*g,Delta)
            h=Delta*kn(P1,M)+g*kn(X,S)
            Hp=Delta*kn(P1,np.eye(168))+g*kn(X,Sp)
            maxid=max(maxid,np.max(abs(Hp@native_embed-native_embed@h)))
            # Exact dressed low embedding: dark no excitation; active rotated by virtual hop.
            J=np.vstack([M-P+math.cos(chi)*P,-math.sin(chi)*S/2])
            Eminus=(Delta-Omega)/2; He=Eminus*P
            maxdressed=max(maxdressed,np.max(abs(J.T@J-M)),np.max(abs(h@J-J@He)),np.max(abs(Hp@native_embed@J-native_embed@J@He)))
            vals,vecs=eigh(Hp)
            def evolve(t,psi):return vecs@(np.exp(-1j*t*vals)[:,None]*(vecs.T@psi))
            # Dressed continuous time, full physical system.
            for t in (.13,.9,4.2):
                maxdressed=max(maxdressed,np.max(abs(evolve(t,native_embed@J)-native_embed@J@expm(-1j*t*He))))
            # Exact bare revival at 1 and 3 cycles; phase branch orientation reversible.
            T=2*math.pi/Omega
            for m in (1,3):
                t=m*T; phi=m*math.pi*(1-Delta/Omega)
                expected=M+(np.exp(1j*phi)-1)*P
                psi=kn(P0,C,I);out=evolve(t,psi)
                maxgate=max(maxgate,np.max(abs(out-psi@expected)))
                maxsym=max(maxsym,np.max(abs(evolve(-t,psi)-out.conj())))
                for sign,c in ((1,cplus),(-1,cminus)):
                    inp=kn(P0,C,c)
                    target=np.exp(1j*phi/2)*expm(1j*sign*phi*G/2)
                    maxbranch=max(maxbranch,np.max(abs(evolve(t,inp)-inp@target)))
                cases+=1
            # worst excitation at half revival; exact operator-norm bound.
            test=evolve(T/2,kn(P0,C,I))[168:]
            leakage=float(np.linalg.norm(test,ord=2)**2)
            maxret=max(maxret,abs(leakage-16*g*g/Omega**2))
            if angle==0.: rows.append(dict(Delta=Delta,g=g,revival_time=T,shear_angle=math.pi*(1-Delta/Omega)/2,peak_excitation=leakage,low_gap=-Eminus))
    assert max(maxid,maxdressed,maxgate,maxbranch,maxret,maxsym)<1e-10
    # Relative orientation: real Bell |Phi-> eigenstate YY=+1, both signs equiprobable.
    # For two independent local gadgets at one revival (nontrivial angle), compare
    # explicit tensor product action on deterministic real input and branch outputs.
    G=G4;theta=.37;Uplus=expm(1j*theta*G);Uminus=expm(-1j*theta*G)
    K=kn(G,Y);U=expm(1j*theta*K)
    phi=(kn(np.array([[1.],[0.]]),np.array([[1.],[0.]]))-kn(np.array([[0.],[1.]]),np.array([[0.],[1.]])))/np.sqrt(2)
    assert np.max(abs(kn(Y,Y)@phi-phi))<1e-12
    p=np.arange(1,17,dtype=float);p/=np.linalg.norm(p)
    inp=np.transpose(np.einsum('ab,cd->abcd',p.reshape(4,4),phi.reshape(2,2)),(0,2,1,3)).ravel()
    out=kn(U,U)@inp
    z=out.reshape(4,2,4,2).transpose(0,2,1,3).reshape(16,4)
    rho=z@z.conj().T
    pp=kn(Uplus,Uplus)@p;pm=kn(Uminus,Uminus)@p
    expected=(np.outer(pp,pp.conj())+np.outer(pm,pm.conj()))/2
    er=float(np.max(abs(rho-expected))); assert er<1e-12
    return dict(native_physical_dimension=336,directions=5,revival_cases=cases,max_algebra_residual=float(maxid),max_dressed_continuous_residual=float(maxdressed),max_full_revival_residual=float(maxgate),max_signed_controller_residual=float(maxbranch),max_peak_excitation_residual=float(maxret),max_reverse_residual=float(maxsym),rows=rows,relational_controller_residual=er)
if __name__=='__main__':print(json.dumps(verify(),indent=2,sort_keys=True))
