"""Exact spin-symmetric reciprocal error deficit and ADM superspace cone."""
import sympy as s
import numpy as np
import itertools as it, math, json
from fractions import Fraction as F
from pathlib import Path
I=s.I;rt=s.sqrt
sx=s.Matrix([[0,1],[1,0]]);sy=s.Matrix([[0,-I],[I,0]]);sz=s.diag(1,-1);sig=[sx,sy,sz];I2=s.eye(2);I4=s.eye(4);I8=s.eye(8)
def simp(M):return s.simplify(M) if not isinstance(M,s.MatrixBase) else M.applyfunc(s.simplify)
def eq(A,B):return simp(A-B)==s.zeros(*A.shape)
def kron(*l):return s.kronecker_product(*l)
def tr(M):return s.trace(M)
def ac(A,B):return A*B+B*A
def comm(A,B):return A*B-B*A
def rep(M):return [[str(x)for x in r]for r in M.tolist()]
def spin(j):
    j=s.Rational(j);m=[j-i for i in range(int(2*j)+1)];d=len(m);Jp=s.zeros(d)
    for i in range(1,d):Jp[i-1,i]=rt(j*(j+1)-m[i]*(m[i]+1))
    Jm=Jp.T
    return [(Jp+Jm)/2,(Jp-Jm)/(2*I),s.diag(*m)]
def tensor_basis():
    return [s.diag(1,-1,0)/rt(2),s.diag(1,1,-2)/rt(6),
            s.Matrix([[0,1,0],[1,0,0],[0,0,0]])/rt(2),
            s.Matrix([[0,0,1],[0,0,0],[1,0,0]])/rt(2),
            s.Matrix([[0,0,0],[0,0,1],[0,1,0]])/rt(2)]
E=tensor_basis()
assert all(tr(a)==0 for a in E)
assert all(simp(tr(a*b))==int(i==j)for i,a in enumerate(E)for j,b in enumerate(E))
def coupled(J,X):
    return simp(sum((X[i,j]*ac(J[i],J[j])/2 for i in range(3)for j in range(3)),s.zeros(J[0].rows)))
def main_exact():
    J=spin(s.Rational(3,2))
    assert all(eq(comm(J[i],J[j]),I*sum((s.LeviCivita(i,j,k)*J[k]for k in range(3)),s.zeros(4)))for i,j in it.product(range(3),repeat=2))
    assert eq(sum((a*a for a in J),s.zeros(4)),s.Rational(15,4)*I4)
    G=[simp(rt(s.Rational(2,3))*coupled(J,e))for e in E]
    for i,j in it.product(range(5),repeat=2):
        assert eq(ac(G[i],G[j]),2*int(i==j)*I4)
    assert all(eq(g,g.H) and tr(g)==0 for g in G)
    # symbolic full matrix determinant and dual inverse normalization
    t,*x=s.symbols('t x0:5',real=True)
    M=t*I4-rt(s.Rational(3,2))*sum((a*g for a,g in zip(x,G)),s.zeros(4))
    det=s.factor(M.det());target=(t*t-s.Rational(3,2)*sum(a*a for a in x))**2
    assert s.expand(det-target)==0
    # exact full three spin microscopic construction
    S=[[kron(*(sig[i] if b==a else I2 for b in range(3)))for i in range(3)]for a in range(3)]
    JT=[sum((S[a][i] for a in range(3)),s.zeros(8))/2 for i in range(3)]
    dicke=s.zeros(8,4)
    for q in range(8):
        k=q.bit_count();dicke[q,k]=1/rt(math.comb(3,k))
    assert eq(dicke.H*dicke,I4)
    assert all(eq(JT[i]*dicke,dicke*J[i])for i in range(3))
    Ps=dicke*dicke.H
    parent=sum(((I8-sum((S[a][i]*S[b][i]for i in range(3)),s.zeros(8)))/4 for a,b in it.combinations(range(3),2)),s.zeros(8))
    assert eq(parent,s.Rational(3,2)*(I8-Ps))
    pairs=0
    for X in [s.eye(3)]+E:
        D=s.Rational(9,4)*tr(X)*I8-coupled(JT,X)
        Dpair=sum(((tr(X)*I8-sum((X[i,j]*S[a][i]*S[b][j]for i in range(3)for j in range(3)),s.zeros(8)))/2
                   for a,b in it.combinations(range(3),2)),s.zeros(8))
        assert eq(D,Dpair) and eq(comm(D,parent),s.zeros(8))
        assert eq(D*(I8-Ps),2*tr(X)*(I8-Ps))
        assert eq(dicke.H*D*dicke,s.Rational(9,4)*tr(X)*I4-coupled(J,X))
        pairs+=1
    # Spatial SO3 action: infinitesimal covariance of the tensor quadrupoles.
    checks=0
    for k in range(3):
        A=s.Matrix([[s.LeviCivita(k,i,j)for j in range(3)]for i in range(3)])
        for e in E:
            # [J_k,J_i]=i epsilon(k,i,j)J_j, so index generator on coefficients = A^T e + e A.
            assert eq(comm(J[k],coupled(J,e)),I*coupled(J,A.T*e+e*A))
            checks+=1
    # Cl5 rotations and congruence boosts on the six-dimensional symbol.
    gens={(a,b):G[a]*G[b]/2 for a,b in it.combinations(range(5),2)}
    for (a,b),Sg in gens.items():
        for c in range(5):
            assert eq(comm(Sg,G[c]),int(b==c)*G[a]-int(a==c)*G[b])
    gg=list(gens.values())
    assert all(simp(-tr(a*b))==int(i==j)for i,a in enumerate(gg)for j,b in enumerate(gg))
    for a in range(5):
        assert eq(ac(G[a]/2,I4),G[a])
        for b in range(5):assert eq(ac(G[a]/2,G[b]),int(a==b)*I4)
    # Exact pure Hopf identity directly for our matrices, no guessed correspondence.
    zre=s.symbols('a0:4',real=True);zim=s.symbols('b0:4',real=True)
    z=s.Matrix([a+I*b for a,b in zip(zre,zim)]);norm=simp((z.H*z)[0])
    r=[simp((z.H*g*z)[0])for g in G]
    assert s.expand(sum(x*x for x in r)-norm**2)==0
    # Exact simple states and dual metric pairing.
    rh=I4/4;rho_axis=(I4+G[0])/4
    assert eq(rho_axis*rho_axis,rho_axis/2)
    assert rh.eigenvals()=={s.Rational(1,4):4}
    assert rho_axis.eigenvals()=={s.Rational(1,2):2,s.Integer(0):2}
    # exact examples of positive-definite frustration, rank-one and signed-null cone
    ex=[]
    for X in [s.diag(1,0,0),s.diag(1,1,0),s.eye(3),s.diag(1,1,-s.Rational(1,2)),s.diag(1,-1,0)]:
        D=s.Rational(9,4)*tr(X)*I4-coupled(J,X)
        q=simp(tr(X*X)-tr(X)**2)
        assert simp(D.det()-(s.Rational(9,4)*q*q))==0
        ex.append(dict(X=rep(X),D_eigenvalues={str(x):int(v)for x,v in D.eigenvals().items()},velocity_form=str(q),rank=D.rank()))
    return G,dict(gamma=[rep(g)for g in G],anticommutator_checks=25,determinant=str(det),microscopic_pair_basis_checks=pairs,
                  spatial_Lie_checks=checks,spin5_generators=10,spin5_action_checks=50,boost_action_checks=30,
                  sym_parent_spectrum={'0':4,'3/2':4},full_extra_sector='2 tr(X) I_4',hopf_polynomial_identity=True,
                  hopf_bilinears=[str(x)for x in r],examples=ex)

def unique_spins():
    rows=[]
    # Axial X=diag(1,1,b), compare exactly every m below |j|.
    for k in range(1,17):
        j=F(k,2);ms=[j-i for i in range(k+1)];branches=[]
        for m in ms:
            if abs(m)==j:continue
            b=-(j*j-j+m*m)/(j*j-m*m)
            f= -2-4*b # tr(X²)-(trX)² for axial
            branches.append(dict(m=str(m),b_null=str(b),ADM_velocity_form=str(f)))
        if k==1:classification='zero_operator'
        elif k==3:classification='exact_ADM'
        else:
            assert any(F(x['ADM_velocity_form'])!=0 for x in branches)
            classification='extra_non_ADM_zero'
        rows.append(dict(k=k,j=str(j),classification=classification,branches=branches))
    return rows

def random_covariance(G):
    import scipy.linalg as la
    gn=np.array([np.array(g,complex)for g in G]);en=np.array([np.array(e,float)for e in E])
    rng=np.random.default_rng(912);resid={'hopf':0.,'dual':0.,'matrix_cone':0.,'velocity':0.,'boost':0.,'rotation':0.,'momentum_PSD_min':1.,'pure_kernel':0.}
    # map any state to momentum. Pure normalized states are exactly on dual cone;
    # mixed states nonpositive kinetic form. Test random full mixtures.
    for j in range(200):
        zz=rng.normal(size=4)+1j*rng.normal(size=4);zz/=np.linalg.norm(zz)
        r=np.einsum('i,aij,j->a',zz.conj(),gn,zz).real
        resid['hopf']=max(resid['hopf'],abs(r@r-1))
        # rho pure maps a specific future-null primal X: t=1 and x=sqrt(2/3)r.
        x=np.sqrt(2/3)*r;D=np.eye(4)-np.sqrt(1.5)*np.einsum('a,aij->ij',x,gn)
        resid['pure_kernel']=max(resid['pure_kernel'],np.linalg.norm(D@zz))
        z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));rho=z@z.conj().T;rho/=np.trace(rho)
        rr=np.einsum('ij,aji->a',rho,gn).real
        Pi=np.eye(3)-np.sqrt(1.5)*np.einsum('a,aij->ij',rr,en)
        resid['momentum_PSD_min']=min(resid['momentum_PSD_min'],float(np.linalg.eigvalsh(Pi)[0]))
        form=np.trace(Pi@Pi)-.5*np.trace(Pi)**2
        resid['dual']=max(resid['dual'],abs(form+1.5*(1-rr@rr)))
        xx=rng.normal(size=5);t=rng.normal()
        X=t/3*np.eye(3)+np.einsum('a,aij->ij',xx,en)
        D=t*np.eye(4)-np.sqrt(1.5)*np.einsum('a,aij->ij',xx,gn)
        resid['matrix_cone']=max(resid['matrix_cone'],abs(np.trace(rho@D).real-np.trace(Pi@X)))
        resid['velocity']=max(resid['velocity'],abs(np.linalg.det(D).real-2.25*(np.trace(X@X)-np.trace(X)**2)**2))
        # Use coordinates (t,p) for M=t I + p·gamma
        pp=rng.normal(size=5);t=rng.normal();M=t*np.eye(4)+np.einsum('a,aij->ij',pp,gn)
        a,b=rng.choice(5,size=2,replace=False);eta=rng.normal()
        U=la.expm(eta*gn[a]/2);Mb=U@M@U.conj().T
        tt=t*np.cosh(eta)+pp[a]*np.sinh(eta);p1=pp.copy();p1[a]=pp[a]*np.cosh(eta)+t*np.sinh(eta)
        resid['boost']=max(resid['boost'],np.max(abs(Mb-tt*np.eye(4)-np.einsum('a,aij->ij',p1,gn))))
        U=la.expm(eta*gn[a]@gn[b]/2);Mr=U@M@U.conj().T;p2=pp.copy()
        p2[a]=np.cos(eta)*pp[a]+np.sin(eta)*pp[b];p2[b]=np.cos(eta)*pp[b]-np.sin(eta)*pp[a]
        resid['rotation']=max(resid['rotation'],np.max(abs(Mr-t*np.eye(4)-np.einsum('a,aij->ij',p2,gn))))
    assert resid['momentum_PSD_min']>=-1e-10 and max(v for k,v in resid.items()if k!='momentum_PSD_min')<1e-8
    return dict(samples=200,max_residuals=resid)

def constraint_control():
    # Ultralocal C_i = -p0_i² + p1_i² and naive nearest potential.
    x1,x2,p1,p2,P1,P2,g=s.symbols('x1 x2 p1 p2 P1 P2 g',real=True)
    H1=-P1**2+p1**2+g*(x1-x2)**2/2;H2=-P2**2+p2**2+g*(x1-x2)**2/2
    br=s.expand(sum(s.diff(H1,x)*s.diff(H2,p)-s.diff(H1,p)*s.diff(H2,x)for x,p in zip((x1,x2),(p1,p2))))
    vals={x1:1,x2:0,p1:1,p2:1,P1:s.sqrt(1+g/2),P2:s.sqrt(1+g/2)}
    assert s.simplify(H1.subs(vals))==s.simplify(H2.subs(vals))==0 and s.simplify(br.subs(vals))==-4*g
    return dict(naive_bracket=str(br),on_constraint=str(s.simplify(br.subs(vals))),ultralocal_between_cells='0',
                note='not full HDA; spatial connection and curvature not derived')

def oscillator_control():
    # Exact signed adiabatic inertia for supplied positive N³+lambda L² oscillator.
    rows=[]
    for v in (F(1,100),F(1),F(28,11),F(3)):
        radial=F(-11,168);shear=F(7,3)/(56+6*v)
        rows.append(dict(lambda_=str(v),radial_per_Frobenius=str(radial),shear_per_Frobenius=str(shear),
                         ratio=float(-radial/shear)))
    assert -F(-11,168)/(F(7,3)/(56+6*F(28,11)))==2
    return rows
if __name__=='__main__':
    G,r=main_exact();print('exact Clifford + Hopf passed',flush=True)
    z=dict(status='PASS',exact=r,unique_spin=unique_spins(),numeric=random_covariance(G),closure=constraint_control(),oscillator=oscillator_control())
    Path(__file__).with_suffix('.json').write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
