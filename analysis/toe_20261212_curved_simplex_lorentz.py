"""Curved simplex Ward restoration and induced Lorentz representations."""
import itertools as it
import numpy as np
from scipy.linalg import sqrtm
from scipy.integrate import quad
from collections import Counter
import json
def curved():
    c=.5;B=(1-c)*np.eye(5)+c*np.ones((5,5));V=np.linalg.cholesky(B)
    p=V.sum(0);p/=np.linalg.norm(p)
    pairs=list(it.combinations(range(5),2))
    def geo(r):
        deficits=np.full(10,2*np.pi)
        for ids in it.combinations(range(5),4):
            C=np.eye(5);C[1:,1:]=B[np.ix_(ids,ids)];C[0,1:]=C[1:,0]=np.cos(r[list(ids)])
            Q=np.linalg.inv(C)
            assert np.linalg.eigvalsh(C)[0]>0
            for a,b in it.combinations(range(4),2):
                i,j=[ids[k] for k in range(4) if k not in (a,b)]
                deficits[pairs.index((i,j))]-=np.arccos(np.clip(-Q[a+1,b+1]/np.sqrt(Q[a+1,a+1]*Q[b+1,b+1]),-1,1))
        areas=[]
        for i,j in pairs:
            G=np.array([[1,np.cos(r[i]),np.cos(r[j])],[np.cos(r[i]),1,c],[np.cos(r[j]),c,1]])
            Q=np.linalg.inv(G);areas.append(sum(np.arccos(np.clip(-Q[a,b]/np.sqrt(Q[a,a]*Q[b,b]),-1,1)) for a,b in it.combinations(range(3),2))-np.pi)
        return np.array(areas),deficits
    r=np.arccos(V@p);A,delta=geo(r);assert max(abs(delta))<1e-12
    h=1e-5
    J=np.column_stack([(geo(r+h*e)[0]-geo(r-h*e)[0])/(2*h) for e in np.eye(5)])
    D=np.column_stack([(geo(r+h*e)[1]-geo(r-h*e)[1])/(2*h) for e in np.eye(5)])
    H=J.T@D;vals=np.linalg.eigvalsh((H+H.T)/2)
    exact=200*np.sqrt(3)-120*np.sqrt(5)
    assert max(abs(vals[:4]))<1e-7 and abs(vals[-1]-exact)<1e-5
    rng=np.random.default_rng(22);errs=[]
    for _ in range(20):
        w=rng.uniform(.6,1.4,5);x=w@V;x/=np.linalg.norm(x)
        rr=np.arccos(V@x);errs.append(float(max(abs(geo(rr)[1]))))
    assert max(errs)<1e-12
    # Spherical tetra/4-simplex with K=1; S=sum A deficit+3V incl boundary.
    # Schlaefli dS=sum deficit dA; at geometric subdivision deficits zero,
    # total volume additive and exterior angle at each boundary hinge additive.
    return dict(boundary_cosine=c,radial_cosine=float(np.cos(r[0])),deficit_residual=max(errs),Hessian_eigenvalues=vals.tolist(),Hessian_symmetry_error=float(np.linalg.norm(H-H.T)),constant_curvature=1,vertex_displacement_zero_modes=4,scope='constant sectional curvature and fixed boundary; not general perfect action')
def lorentz():
    # Spinless massive positive energy representation on rapidity L2(R,dtheta).
    f=lambda x:np.exp(-x*x/(4*.7**2))*np.exp(.4j*x)/(2*np.pi*.7**2)**.25
    a=.8;u=lambda x:f(x-a)
    def norm(v):return quad(lambda x:abs(v(x))**2,-15,15,epsabs=1e-12)[0]
    def expect(v,h):return quad(lambda x:abs(v(x))**2*h(x),-15,15,epsabs=1e-12)[0]
    E,P=expect(f,np.cosh),expect(f,np.sinh);Eb,Pb=expect(u,np.cosh),expect(u,np.sinh)
    assert abs(norm(f)-1)<1e-12 and abs(norm(u)-1)<1e-12
    assert max(abs(Eb-(np.cosh(a)*E+np.sinh(a)*P)),abs(Pb-(np.sinh(a)*E+np.cosh(a)*P)))<1e-12
    # SL(2,C) massive spin Wigner rotations from canonical boosts B(p)=sqrt(p.sigma).
    I=np.eye(2,dtype=complex);S=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    def boost(p):
        E=np.sqrt(1+np.dot(p,p));return ((E+1)*I+sum(x*s for x,s in zip(p,S)))/np.sqrt(2*(E+1))
    def action(A,p):
        E=np.sqrt(1+np.dot(p,p));X=A@(E*I+sum(x*s for x,s in zip(p,S)))@A.conj().T
        return np.array([np.trace(X@s).real/2 for s in S])
    def W(A,p):
        q=action(A,p);return np.linalg.solve(boost(q),A@boost(p))
    A=boost(np.array([.8,.2,-.1]));B=boost(np.array([-.3,.6,.5]));p=np.array([.2,-.7,.4])
    U=W(A@B,p);U1=W(A,action(B,p));U2=W(B,p)
    err=max(np.linalg.norm(U.conj().T@U-I),abs(np.linalg.det(U)-1),np.linalg.norm(U-U1@U2));assert err<1e-12
    # Spin content of Sym^3 of 8-vector under two embeddings of SU2.
    def reps(weights):
        hist=Counter(sum(weights[i] for i in t) for t in it.combinations_with_replacement(range(8),3))
        mult={n:hist[n]-hist[n+2] for n in range(7) if hist[n]-hist[n+2]}
        assert sum((n+1)*v for n,v in mult.items())==120
        return mult
    r1=reps([0]*6+[-2,2]);r2=reps([0]*4+[-1,-1,1,1])
    assert r1=={0:40,2:16,4:5,6:1}
    # Positive finite-dimensional representation of full translations and boosts impossible by trace commutator.
    return dict(rapidity_norms=[norm(f),norm(u)],momentum_before=[E,P],momentum_after=[Eb,Pb],Wigner_cocycle_residual=float(err),
                diagonal_SU2_spin_twice_multiplicities=r1,left_SU2_spin_twice_multiplicities=r2,
                scope='supplied massive orbit and Lorentz group; no emergent spacetime or physical spin-statistics derivation')
def selection_and_gauge():
    from fractions import Fraction as F
    # SO8 Dynkin index in T(vector)=1 convention.
    T=[F(n*l*(l+6),56) for n,l in [(8,1),(112,3)]]
    assert T==[1,54]
    b0=F(11,3)*6-sum(T)/6
    assert b0==F(77,6)
    # 20 extra Weyl 8s or 8c (index1 each) are the first number reversing the sign.
    assert b0-F(2,3)*19>0 and b0-F(2,3)*20<0
    # Split locus charges for three chiral matter families L2*,L3*,L4*
    # and vector H1(L2 L3). Count only reverse-arrow dependent monomials
    # because the integrable acyclic filtered branch has vanishing Yukawa.
    arrows=[(0,1),(0,2),(1,3),(2,3),(3,0)]
    def charge(a):
        q=[0]*4
        for n,(i,j) in zip(a,arrows):q[i]-=n;q[j]+=n
        return tuple(q)
    mons=list(it.product(range(6),repeat=5))
    Y=np.zeros((3,3),int)
    for i,j in it.combinations_with_replacement([1,2,3],2):
        target=[0]*4;target[i]+=1;target[j]+=1;target[1]-=1;target[2]-=1
        n=min(sum(a) for a in mons if a[-1] and charge(a)==tuple(target));Y[i-1,j-1]=Y[j-1,i-1]=n
    assert Y.tolist()==[[3,3,4],[3,3,4],[4,4,5]]
    detmin=min(sum(Y[i,j] for i,j in enumerate(p)) for p in it.permutations(range(3)))
    lift=min(sum(a) for a in mons if charge(a)==(1,-1,-1,1))
    assert detmin==11 and lift==3
    return dict(SO8_scalar_indices=list(map(str,T)),one_loop_b0=str(b0),Weyl_8_screening_count=20,
                lowest_reverse_dependent_Yukawa_degrees=Y.tolist(),determinant_minimum_degree=int(detmin),
                vector_pair_possible_lifting_degree=lift,scope='charge-allowed monomials only; acyclic terms known zero on integrable branch, actual coefficients and cohomology not computed')
if __name__=='__main__':print(json.dumps(dict(curved=curved(),lorentz=lorentz(),selection_and_gauge=selection_and_gauge()),indent=2))
