"""Independent six-front TOE comparator; NumPy/SciPy/SymPy."""
import itertools as it, collections as co, json, math
from fractions import Fraction as Q
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from scipy.linalg import eigh_tridiagonal

def locking():
    # Canonical kinetic terms; B=(B-L)/2. Arbitrary rational test couplings.
    g=list(map(sp.Rational,[2,3,5,7,11]))
    l,lx,r,rx,b=g
    C=sp.Matrix([[l,-lx,0,0,0],[0,0,r,-rx,0],[0,0,-r,0,b],[l,0,-r,0,0]])
    masses=sp.diag(13,17,19,23)
    M=C.T*masses*C; p=sp.Matrix([1/x for x in g])
    assert C.rank()==4 and M*p==sp.zeros(5,1)
    inv_e2=(p.T*p)[0]
    # LEFT-handed Weyl reps QL, QC_R, LL, LC_R; charges 6B=3(B-L).
    reps=[(3,2,1,1),(3,1,2,-1),(1,2,1,-3),(1,1,2,3)]
    gravity=sum(c*a*d*q for c,a,d,q in reps)
    cubic=sum(c*a*d*q**3 for c,a,d,q in reps)
    su3=sum(a*d*q for c,a,d,q in reps if c==3)
    su2L=sum(c*d*q for c,a,d,q in reps if a==2)
    su2R=sum(c*a*q for c,a,d,q in reps if d==2)
    assert [gravity,cubic,su3,su2L,su2R]==[0]*5
    assert sum(c*d for c,a,d,q in reps if a==2)==4 and sum(c*a for c,a,d,q in reps if d==2)==4
    # Photon Q on left and conjugated right multiplets (same set of T3 weights).
    charges=[]
    for c,a,d,q in reps:
        for tl,tr in it.product([Q(-1,2),Q(1,2)] if a==2 else [Q(0)],[Q(-1,2),Q(1,2)] if d==2 else [Q(0)]):
            charges.extend([tl+tr+Q(q,6)]*c)
    assert sum(charges)==sum(x**3 for x in charges)==0
    return dict(neutral_mass_rank=M.rank(),neutral_mass_matrix=M.tolist(),photon_vector=[str(x) for x in p],inverse_e_squared=str(inv_e2),e=float(1/sp.sqrt(inv_e2)),positive_mass_squared=np.linalg.eigvalsh(np.array(M,float))[1:].tolist(),anomalies=[gravity,cubic,su3,su2L,su2R],SU2_doublet_counts=[4,4,0,0],electric_charges=[str(q) for q in sorted(charges)],scope='bifundamental locking of SU2 pairs plus LR Higgs weights; assumed scalars, no RGE or potential stability')

def edges(fs):
    d=co.defaultdict(list)
    for f in fs:
        for e in it.combinations(f,2):d[e].append(f)
    return d
def flip(fs):
    e=edges(fs)
    for (a,b),ls in e.items():
        if len(ls)!=2:continue
        p,q=[next(x for x in f if x not in (a,b)) for f in ls]
        if p==q or tuple(sorted((p,q))) in e:continue
        yield frozenset((fs-set(ls))|{tuple(sorted((a,p,q))),tuple(sorted((b,p,q)))})
def coeff(fs,c):
    def cost(s):return sum(c[a]==c[b] for a,b in edges(s))
    ns=set(flip(fs)); n=len(ns)
    assert n==len(edges(fs)) and all(cost(s)==1 for s in ns)
    m=co.Counter(t for s in ns for t in flip(s) if t!=fs)
    assert all(cost(t)>0 for t in m)
    v=n*n-sum(Q(k*k,cost(t)) for t,k in m.items())
    hist=co.Counter((cost(t),k) for t,k in m.items())
    deg=co.Counter(x for e in edges(fs) for x in e)
    return dict(V=len(c),F=len(fs),E=n,valences=dict(sorted(co.Counter(deg.values()).items())),coefficient=str(v),two_step_histogram={str(k):v for k,v in sorted(hist.items())})
def insert(fs,c,f):
    a,b,d=sorted(f,key=c.get); z=len(c);c=dict(c);c.update({z:0,z+1:1,z+2:2})
    fs=frozenset((fs-{f})|{tuple(sorted(x)) for x in it.product((a,z),(b,z+1),(d,z+2)) if x!=(a,b,d)})
    return fs,c
def geometry():
    base=frozenset(tuple(sorted(x)) for x in it.product((0,3),(1,4),(2,5))); c={i:i%3 for i in range(6)}
    out=[coeff(base,c)]; s,c=insert(base,c,min(base));out.append(coeff(s,c))
    results={}
    for f in sorted(s):
        t,cc=insert(s,c,f); k=coeff(t,cc);results.setdefault((str(k['valences']),k['coefficient']),k)
    out+=list(results.values())
    for L in (3,6,9):
        v=lambda i,j:(i%L)*L+j%L
        t=frozenset(tuple(sorted(f)) for i,j in it.product(range(L),repeat=2) for f in [(v(i,j),v(i+1,j),v(i+1,j+1)),(v(i,j),v(i+1,j+1),v(i,j+1))])
        out.append(coeff(t,{v(i,j):(i+j)%3 for i,j in it.product(range(L),repeat=2)}))
    assert {x['coefficient'] for x in out if x['F']==20}=={'144','148','156'}
    assert out[0]['coefficient']=='96'
    return out

def cartan(n,es):
    A=2*sp.eye(n)
    for i,j in es:A[i,j]=A[j,i]=-1
    return A
def interface():
    K=sp.diag(cartan(6,[(0,1),(1,2),(2,3),(3,4),(2,5)]),cartan(2,[(0,1)]))
    E=cartan(8,[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(2,7)])
    assert E.det()==1
    D=sp.Matrix([[0,3],[3,0]])
    F=sp.diag(K,-D,-E)
    def glue(a,b):
        u,v=(a+b)%3,2*(a-b)%3
        w=K.inv()*(a*sp.eye(8)[:,0]+b*sp.eye(8)[:,6])
        return w.col_join(D.inv()*sp.Matrix([u,v])).col_join(sp.zeros(8,1))
    W=glue(1,0).row_join(glue(0,1))
    assert all(x.is_Integer for x in F*W) and all(x.is_Integer for x in W.T*F*W)
    assert all((W.T*F*W)[i,i]%2==0 for i in range(2))
    integral=(3*sp.eye(18)).row_join(3*W)
    assert all(x.is_Integer for x in integral)
    B=hermite_normal_form(integral.applyfunc(int))/3
    G=B.T*F*B
    assert abs(B.det())==sp.Rational(1,9) and abs(G.det())==1
    assert all(x.is_Integer for x in G) and all(G[i,i]%2==0 for i in range(18))
    # Graph of metric-group isomorphism is exactly self-annihilating.
    L=[(a,b,(a+b)%3,2*(a-b)%3) for a,b in it.product(range(3),repeat=2)]
    q=lambda x:(2*x[0]**2+x[1]**2-x[2]*x[3])%3
    add=lambda x,y:tuple((a+b)%3 for a,b in zip(x,y))
    perp=[x for x in it.product(range(3),repeat=4) if all((q(add(x,y))-q(x)-q(y))%3==0 for y in L)]
    assert all(q(x)==0 for x in L) and set(perp)==set(L)
    return dict(graph=L,graph_size=len(L),folded_rank=18,signature=[9,9],folded_det=str(F.det()),glue_index=9,extended_det=str(G.det()),even_unimodular_Gram=G.tolist(),uncompensated_signature=[9,1],uncompensated_max_null_rank=1,scope='topological graph-condensation certificate, no microscopic edge interaction gap')

def flux():
    G=list(it.permutations(range(3))); ix={p:i for i,p in enumerate(G)}
    mul=lambda a,b:tuple(a[b[i]] for i in range(3))
    inv=lambda a:tuple(a.index(i) for i in range(3))
    sg=lambda a:(-1)**sum(a[i]>a[j] for i in range(3) for j in range(i+1,3))
    states=list(it.product(G,repeat=3)); n=len(states); ind={x:i for i,x in enumerate(states)}
    # Theta graph on sphere: two vertices joined by three oriented edges, three digon faces.
    A=[]; A3=[]
    for side in (0,1):
        M=np.zeros((n,n)); N=np.zeros_like(M)
        for i,x in enumerate(states):
            for g in G:
                y=tuple(mul(g,a) if side==0 else mul(a,inv(g)) for a in x)
                M[ind[y],i]+=1/6
                if sg(g)==1:N[ind[y],i]+=1/3
        assert np.allclose(M@M,M) and np.allclose(N@N,N)
        A.append(M);A3.append(N)
    P=np.array([[int(x[i]!=x[(i+1)%3]) for i in range(3)] for x in states])
    signs=np.array([[sg(a) for a in x] for x in states])
    odd_flux=np.array([any(s[i]!=s[(i+1)%3] for i in range(3)) for s in signs])
    base=4*np.eye(n)-2*(A[0]+A[1])+np.diag(3*P.sum(axis=1))
    assert np.allclose(base,base.T) and np.allclose(base[odd_flux][:,~odd_flux],0)
    evenlinks=np.all(signs==1,axis=1)
    target=base[evenlinks][:,evenlinks]
    c3=4*np.eye(27)-sum(N[evenlinks][:,evenlinks] for N in A3)+np.diag(3*P[evenlinks].sum(axis=1))
    assert np.allclose(target,c3)
    target_e=np.linalg.eigvalsh(target); out=[]
    for J in (0,.5,1,2,4,8,16,32,128):
        H=base+np.diag(J*(1-signs).sum(axis=1))
        e=np.linalg.eigvalsh(H); eodd=np.linalg.eigvalsh(H[odd_flux][:,odd_flux])[0]
        out.append(dict(J=J,ground=float(e[0]),gap=float(e[1]-e[0]),odd_flux_gap=float(eodd-e[0]),lowest_27_vs_projected_max_error=float(np.max(abs(e[:27]-target_e)))))
    assert out[-1]['lowest_27_vs_projected_max_error']<out[-2]['lowest_27_vs_projected_max_error']
    return dict(Hilbert_dimension=n,all_even_dimension=int(evenlinks.sum()),odd_flux_basis_count=int(odd_flux.sum()),spectrum=out,scope='finite theta graph; no magnetic-flux hopping and no thermodynamic topological gap claim')

def rotor():
    out=[]
    for J in (.1,1,10,100,1000):
        def calc(S,spin):
            m=np.arange(-S,S+1,dtype=float)
            a=(1-m[:-1]*(m[:-1]+1)/(S*(S+1)))**2 if spin else np.ones(2*S)
            e,v=eigh_tridiagonal(2*m*m,-J*a,select='i',select_range=(0,2))
            var=float(np.sum(m*m*v[:,0]**2))
            mag=float(2*np.sum(a*v[:-1,0]*v[1:,0]))
            return e,var,mag
        E,V,M=calc(100,False)
        for S in (1,2,4,8,16,32,64):
            e,v,mag=calc(S,True)
            out.append(dict(J=J,S=S,rotor_gap=float(E[1]-E[0]),gap=float(e[1]-e[0]),relative_gap_error=float(abs((e[1]-e[0])/(E[1]-E[0])-1)),variance=v,rotor_variance=V,magnetic=mag,rotor_magnetic=M))
    # Exact operator identities; normalized spin links have no wrap.
    for S in range(1,9):
        m=np.arange(-S,S+1,dtype=float)
        E=np.diag(m); U=np.diag(np.sqrt(1-m[:-1]*(m[:-1]+1)/(S*(S+1))),-1)
        assert np.allclose(E@U-U@E,U)
        assert np.allclose(U@U.T-U.T@U,2*E/(S*(S+1)))
        assert np.allclose(U.T@U,np.eye(2*S+1)-E@(E+np.eye(2*S+1))/(S*(S+1)))
    return dict(plaquette_scan=out,scope='one isolated plaquette, Gauss invariant loop flux; not a photon or bulk RG limit')

def line_sectors():
    out=[]
    for N,qs in [(3,[1]),(9,[3]),(9,[1,3]),(9,[0]),(27,[9]),(12,[4,6])]:
        screen={sum(a*q for a,q in zip(x,qs))%N for x in it.product(range(N),repeat=len(qs))}
        symmetry=[k for k in range(N) if all(k*q%N==0 for q in qs)]
        d=math.gcd(N,*qs)
        assert len(screen)==N//d and len(symmetry)==d
        out.append(dict(N=N,matter_charges=qs,screenable=sorted(screen),one_form_generators=symmetry,unscreened_line_classes=d))
    return out
def run():return dict(locking=locking(),geometry=geometry(),interface=interface(),flux=flux(),rotor=rotor(),line_sectors=line_sectors())
if __name__=='__main__':print(json.dumps(run(),indent=2,default=int))
