"""Exact tensor Ward, E8 wire null-lattice, A2 nilpotent mass deformation certificates."""
import json,itertools as it
import sympy as s
import numpy as np
from sympy.matrices.normalforms import smith_normal_form,hermite_normal_form
from sympy.polys.domains import ZZ

def tensor():
    a,b,c,d=s.symbols('a b c d');q=s.Matrix([1,2,3]);q2=(q.T*q)[0];I=s.eye(3)
    def L(h):
        v=h*q;tr=s.trace(h);w=(q.T*h*q)[0]
        return a*q2*h+b*(q*v.T+v*q.T)+c*(q*q.T*tr+I*w)+d*I*q2*tr
    eq=[]
    for z in [I[:,i] for i in range(3)]:eq+=list(L(q*z.T+z*q.T))
    sol=s.solve(eq,[b,c,d]);assert sol=={b:-a,c:a,d:-a}
    E=[]
    for i in range(3):
        for j in range(i,3):
            x=s.zeros(3);x[i,j]=x[j,i]=1
            if i!=j:x/=s.sqrt(2)
            E.append(x)
    M=s.Matrix(6,6,lambda i,j:s.trace(E[i]*L(E[j]).subs(sol).subs(a,1)))
    assert M.eigenvals()=={14:2,-14:1,0:3}
    lam=s.symbols('lambda');p=(I-q*q.T/q2)/2
    rate=s.trace((q2*I-q*q.T)*(p+lam*I*s.trace(p)))
    assert s.solve(rate,lam)==[-s.Rational(1,2)]
    C=s.Matrix([[0,-q[2],q[1]],[q[2],0,-q[0]],[-q[1],q[0],0]])
    D=s.Matrix(6,6,lambda i,j:s.trace(E[i]*C*E[j]*C.T))
    assert (D.T*D).eigenvals()=={196:3,0:3}
    return dict(ward_coefficients={str(k):str(v) for k,v in sol.items()},test_q=[1,2,3],spatial_eigenvalues={'TT':14,'scalar':-14,'gauge':0},kinetic_lambda='-1/2',unreduced_trace_kinetic_eigenvalue=-.5,double_curl_squared_eigenvalues={'physical':196,'gauge':0},rows=[dict(N=N,k=float(2*np.sin(np.pi/N)),omega_GR=float(2*np.sin(np.pi/N)),omega_double_curl=float(4*np.sin(np.pi/N)**2)) for N in [8,16,32,64]])

def wire():
    K6=2*s.eye(6)
    for i,j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:K6[i,j]=K6[j,i]=-1
    K2=s.Matrix([[2,-1],[-1,2]]);U=s.Matrix([[0,1],[1,0]]);K=s.diag(K6,K2,U)
    u=s.Matrix.vstack(3*K6.inv()[:,0],3*K2.inv()[:,0],s.Matrix([3,-3]));v=-s.Matrix.vstack(3*K6.inv()[:,0],3*K2.inv()[:,1],s.Matrix([3,-3]))
    P=s.eye(10)-(u*v.T+v*u.T)*K/3
    assert all(z.q==1 for z in P)
    C=hermite_normal_form(P.applyfunc(int));Q=s.Matrix.hstack(u,v,C);G=C.T*K*C
    assert Q.det()==1 and G.det()==1 and Q.T*K*Q==s.diag(3*U,G)
    Kwire=s.diag(G,-G);I=s.eye(8);Z=s.zeros(8);u=I.col_join(I);v=G.inv().col_join(Z);B=G.inv();T=s.zeros(8)
    for i in range(8):
        T[i,i]=B[i,i]/2
        for j in range(i+1,8):T[i,j]=B[i,j]
    assert all(x.q==1 for x in T) and T+T.T==B
    M=u.row_join(v-u*T);assert abs(M.det())==1 and M.T*Kwire*M==s.BlockMatrix([[Z,I],[I,Z]]).as_explicit()
    n=4;KW=s.diag(*([G,-G]*n));L=s.zeros(16*n,8*(n-1))
    for y in range(n-1):
        L[16*y:16*y+8,8*y:8*y+8]=G
        L[16*(y+1)+8:16*(y+2),8*y:8*y+8]=-G
    assert L.T*KW.inv()*L==s.zeros(8*(n-1)) and L.rank()==8*(n-1)
    sn=smith_normal_form(L,domain=ZZ);assert all(abs(sn[i,i])==1 for i in range(8*(n-1)))
    def rank3(A):
        A=np.array(A,dtype=int)%3;i=0
        for j in range(A.shape[1]):
            z=next((k for k in range(i,len(A)) if A[k,j]),None)
            if z is None:continue
            A[[i,z]]=A[[z,i]];A[i]=A[i]*int(A[i,j])%3
            for k in range(len(A)):
                if k!=i:A[k]=(A[k]-A[k,j]*A[i])%3
            i+=1
        return i
    tor=[]
    for N in [2,3,4]:
        v=list(it.product(range(N),repeat=2));idx={z:i for i,z in enumerate(v)};nv=len(v);B1=np.zeros((nv,2*nv),int);B2=np.zeros((2*nv,nv),int)
        for p,(x,y) in enumerate(v):
            a=idx[((x+1)%N,y)];b=idx[(x,(y+1)%N)]
            for j,q in [(0,a),(1,b)]:B1[p,2*p+j]-=1;B1[q,2*p+j]+=1
            B2[2*p,p]+=1;B2[2*a+1,p]+=1;B2[2*b,p]-=1;B2[2*p+1,p]-=1
        assert not np.any(B1@B2);r1,r2=rank3(B1),rank3(B2);assert 2*nv-r1-r2==2
        tor.append(dict(N=N,qutrits=2*nv,star_rank=r1,plaquette_rank=r2,ground_dimension=9))
    return dict(E8_gram=G.tolist(),wire_basis=M.tolist(),wire_basis_det=int(M.det()),wire_count=n,bulk_null_rank=L.rank(),primitive_null_lattice=True,edge_modes=16,edge_chiral_c=[8,-8],toric_code=tor)

def nilpotent():
    X=s.Matrix(3,3,s.symbols('x:9'));E=s.zeros(3);E[0,1]=1
    p,b,c,d=s.symbols('p b c d');Y=s.Matrix([[p,b,c],[0,p,0],[0,d,-2*p]])
    def centralizer(E):
        z=s.linsolve(list(E*X-X*E)+[s.trace(X)],list(X));return s.Matrix(3,3,list(z)[0])
    Y0=centralizer(E);assert Y0[0,0]==Y0[1,1] and Y0[2,2]==-2*Y0[0,0] and Y0[1,0]==Y0[1,2]==Y0[2,0]==0
    def minors(Y):return [Y.extract(i,j).det() for i in it.combinations(range(3),2) for j in it.combinations(range(3),2)]
    gb=s.groebner(minors(Y),p,b,c,d)
    assert gb.reduce(p*p)[1]==0 and s.groebner(minors(Y)+[p],p,b,c,d).reduce(c*d)[1]==0
    E2=E.copy();E2[1,2]=1;Y2=centralizer(E2);assert Y2[0,1]==Y2[1,2] and Y2[0,0]==0
    q,r=s.symbols('q r');Y2=q*E2+r*E2**2;assert s.groebner(minors(Y2),q,r).reduce(q*q)[1]==0
    t=s.symbols('t',real=True);rows=[]
    for idx,mults,dim in [(1,{'0':133,'1/2':56,'1':1},2),(4,{'0':78,'1':55,'2':1},1)]:
        assert sum((2*s.Rational(j)+1)*n for j,n in mults.items())==248
        tr=-29*t;tr3=-58*(t/2)**3+3*(t/2)*(2-t)**2*s.Rational(11,2)-3*(t/2)*t*t*6*idx
        aa=s.Rational(3,32)*(3*tr3-tr);cc=(9*tr3-5*tr)/32
        crit=[z for z in s.solve(s.diff(aa,t),t) if z.is_real and z>0 and s.diff(aa,t,2).subs(t,z)<0];assert len(crit)==1
        T=crit[0];charges={j:float(2-(s.Rational(j)+1)*T) for j in mults};assert min(charges.values())>2/3
        rows.append(dict(embedding_index=idx,multiplets=mults,neutral_critical_dimension=dim,t=float(T),t_exact=str(T),a=float(aa.subs(t,T)),c=float(cc.subs(t,T)),coulomb_R=float(6*T),highest_weight_moment_map_R=charges,gauged_adj_mass_t1_R={j:float(1-s.Rational(j)) for j in mults},a_trial=str(s.expand(aa))))
    # A regular semisimple A2 source has diagonal centralizer, no nonzero nilpotent element.
    assert centralizer(s.diag(1,2,-3)).is_diagonal()
    return dict(rows=rows,minimal_reduced_variety='union of two planes X=b E12+c E13 or b E12+d E32',principal_reduced_variety='line X=r E13',regular_semisimple_neutral_critical_dimension=0)
if __name__=='__main__':
    out=dict(tensor=tensor(),wire=wire(),nilpotent=nilpotent())
    print('RESULT '+json.dumps(out,default=lambda z:int(z) if isinstance(z,s.Integer) else str(z)),flush=True)
