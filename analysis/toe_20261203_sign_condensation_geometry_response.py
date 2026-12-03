"""Six independent tests of local condensation, geometry, Maxwell, E8, screening, and LR algebra."""
import itertools as it, json, math
import numpy as np
import sympy as sp
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh

def sign(p):
    return (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
def mul(a,b):return tuple(a[b[i]] for i in range(3))
def inv(a):return tuple(a.index(i) for i in range(3))

def ising(L,M,J,twist,parity):
    N=L*M; dim=2**N; mask=dim-1
    x=np.arange(dim,dtype=np.int64)
    # Representatives for global spin flip pairs, with first highest bit zero.
    if parity: x=x[:dim//2]
    en=np.zeros(len(x))
    for i,j in it.product(range(L),range(M)):
        a=i*M+j
        for b,s in [(((i+1)%L)*M+j,twist[0] if i==L-1 else 1),(i*M+(j+1)%M,twist[1] if j==M-1 else 1)]:
            en-=J*s*(1-2*(((x>>a)^(x>>b))&1))
    rows=[]; cols=[]; data=[]
    for i in range(N):
        y=x^(1<<i); w=np.full(len(x),-1.)
        if parity:
            flipped=y>=dim//2; y=np.where(flipped,y^mask,y); w[flipped]*=parity
        rows.extend(x); cols.extend(y); data.extend(w)
    H=diags(en)+coo_matrix((data,(rows,cols)),shape=(len(x),len(x))).tocsr()
    assert np.max(np.abs((H-H.T).data),initial=0)<1e-12
    if len(x)<=32:return np.linalg.eigvalsh(H.toarray())[:2].tolist()
    return sorted(eigsh(H,k=2,which='SA',tol=1e-10,v0=np.cos(np.arange(len(x))*.71)+.123,return_eigenvectors=False).tolist())

def condensation():
    G=list(it.permutations(range(3))); unseen={(a,b) for a,b in it.product(G,repeat=2) if mul(a,b)==mul(b,a)}
    sectors=[]
    while unseen:
        a,b=min(unseen); o={(mul(mul(g,a),inv(g)),mul(mul(g,b),inv(g))) for g in G}
        C=[g for g in G if mul(g,a)==mul(a,g) and mul(g,b)==mul(b,g)]
        sectors.append((sign(a),sign(b),any(sign(g)==-1 for g in C))); unseen-=o
    assert len(sectors)==8 and sectors.count((1,1,False))==4 and sectors.count((1,1,True))==1
    out=[]
    for L,M in [(2,2),(3,3),(4,3)]:
        for J in [0,.25,.5,1,2,4]:
            e=ising(L,M,J,(1,1),1); o=ising(L,M,J,(1,1),-1)
            twists={str(s):ising(L,M,J,s,1)[0] for s in [(-1,1),(1,-1),(-1,-1)]}
            # Identity and 4 C3 nontrivial conjugacy classes share even vacuum;
            # each nontrivial C3 sector also admits the odd Ising state.
            assert o[0]>=e[0]-1e-8
            if J==0: assert abs(o[0]-e[0]-2)<1e-7 and all(abs(v-e[0])<1e-7 for v in twists.values())
            out.append(dict(L=L,M=M,J=J,even_ground=e[0],odd_splitting=o[0]-e[0],even_excitation=e[1]-e[0],twisted_cost={k:v-e[0] for k,v in twists.items()}))
    return dict(holonomy_types=sectors,scan=out,scope='hard-flat, local C3 Gauss-invariant block; no full thermodynamic critical-point fit')

def edge_inc(fs):
    D={}
    for f in fs:
        for e in it.combinations(sorted(f),2):D.setdefault(e,[]).append(f)
    return D

def geom_check(fs,c):
    E=edge_inc(fs); assert all(len(f)==2 for f in E.values())
    assert all(c[a]!=c[b] for a,b in E)
    V=len(c); F=len(fs); assert 2*len(E)==3*F
    # Legal flips cannot already have a diagonal: opposite labels have the same color.
    for (a,b),(f,g) in E.items():
        p=next(v for v in f if v not in (a,b));q=next(v for v in g if v not in (a,b))
        assert p!=q and c[p]==c[q] and tuple(sorted((p,q))) not in E
    for f in fs:
        assert set(c[v] for v in f)=={0,1,2}
        for color in range(3):assert sum(c[v]==color for v in f)==1
    # One move channel per edge and one per face/color. All intermediate costs J.
    return dict(V=V,E=len(E),F=F,chi=V-len(E)+F,flip_channels=len(E),insertion_channels=3*F,second_order_per_F=-(len(E)+3*F)/F,coefficient=-(len(E)+3*F))

def geometry():
    fs=[tuple(x) for x in it.product((0,3),(1,4),(2,5))]; c={i:i%3 for i in range(6)}
    out=[geom_check(fs,c)]
    for n in range(4):
        f=fs.pop(0); a,b,d=sorted(f,key=c.get); z=len(c);c.update({z:0,z+1:1,z+2:2})
        fs.extend(tuple(x) for x in it.product((a,z),(b,z+1),(d,z+2)) if x!=(a,b,d))
        out.append(geom_check(fs,c))
    for L in [3,6,9]:
        v=lambda i,j:(i%L)*L+(j%L)
        f=[t for i,j in it.product(range(L),repeat=2) for t in [(v(i,j),v(i+1,j),v(i+1,j+1)),(v(i,j),v(i+1,j+1),v(i,j+1))]]
        out.append(geom_check(f,{v(i,j):(i+j)%3 for i,j in it.product(range(L),repeat=2)}))
    assert all(x['second_order_per_F']==-4.5 for x in out)
    return out

def maxwell():
    out=[]
    for label,U0,u,K in [('Maxwell',2,0,3),('irrelevant derivative',2,4,3),('RK comparator',0,2,3)]:
        for L in [8,16,32,64,128]:
            q=2*math.sin(math.pi/L); U=U0+u*q*q
            w=q*math.sqrt(U*K); S=w/(2*U); F=U0/2
            out.append(dict(model=label,L=L,omega_over_q=w/q,S_over_q=S/q,L_flux_energy=F,ratio_4FS_over_omega=4*F*S/w))
    assert all(abs(r['ratio_4FS_over_omega']-1)<1e-12 for r in out if r['model']=='Maxwell')
    assert all(r['ratio_4FS_over_omega']==0 for r in out if r['model']=='RK comparator')
    # SMA mean is fixed at 1 while the exact gap can be arbitrarily small.
    sma=[dict(low=eps,low_weight=.01,high=(1-.01*eps)/.99,mean=1) for eps in [1e-1,1e-3,1e-6]]
    return dict(gaussian=out,SMA_upper_bound_counterexample=sma)

def cartan(n,edges):
    A=2*sp.eye(n)
    for i,j in edges:A[i,j]=A[j,i]=-1
    return A

def exceptional():
    C=cartan(6,[(0,1),(1,2),(2,3),(3,4),(2,5)])
    A=cartan(2,[(0,1)]); K=sp.diag(C,A)
    w=K.inv()*sp.eye(8)[:,0]+K.inv()*sp.eye(8)[:,6]
    assert (w.T*K*w)[0]==2 and K.det()==9
    i=next(i for i in range(8) if abs(w[i])==sp.Rational(1,3))
    B=sp.eye(8);B[:,i]=w
    G=B.T*K*B; M=B.inv()
    assert abs(B.det())==sp.Rational(1,3) and G.det()==1
    assert all(x.is_Integer for x in G) and all(G[i,i]%2==0 for i in range(8))
    assert all(x.is_Integer for x in M) and M.T*G*M==K
    W=sp.eye(8).col_join(M); F=sp.diag(K,-G)
    assert W.T*F*W==sp.zeros(8)
    # Enumerate norm-two lattice vectors using exact coordinate bounds from G inverse.
    lim=[math.isqrt(int(2*G.inv()[j,j])) for j in range(8)]
    # Cholesky pruning is numerical with slack; accepted roots checked exactly.
    R=np.linalg.cholesky(np.array(G,dtype=float)).T
    roots=[]; a=np.zeros(8,dtype=int)
    def visit(j,rem):
        if j<0:
            x=sp.Matrix(a.tolist())
            if (x.T*G*x)[0]==2:roots.append(tuple(a.tolist()))
            return
        v=float(R[j,j+1:]@a[j+1:])
        for k in range(-lim[j],lim[j]+1):
            cost=(R[j,j]*k+v)**2
            if cost<=rem+1e-9:a[j]=k;visit(j-1,rem-cost)
    visit(7,2.)
    assert len(roots)==240
    return dict(parent_det=9,glue=[str(x) for x in w],glue_basis=[[str(x) for x in row] for row in B.tolist()],E8_Gram=[[int(x) for x in row] for row in G.tolist()],inclusion=[[int(x) for x in row] for row in M.tolist()],E8_det=1,root_count=len(roots),folded_null_rank=W.rank(),signature_parent=8,signature_double=0,signature_glue=8,thermal_hall_units=8)

def r(b):
    x=math.exp(-1.5*b);return (1-x)/(1+2*x)
def transfer(L,b,k,kind):
    rows=np.array(list(it.product(range(3),repeat=L)),dtype=np.int8)
    z=np.array([1,r(b),r(b)]); t=np.array([1,r(k),r(k)])
    # Dual boundary labels; n shift for Wilson loop, boundary current for open half.
    intra=t[(rows[:,1:]-rows[:,:-1])%3].prod(axis=1)*t[rows[:,0]]
    M=t[(rows[:,None,:]-rows[None,:,:])%3].prod(axis=2)
    v=t[(rows+(1 if kind=='half' else 0))%3].prod(axis=1)
    for y in range(L):
        v=v*intra*t[(rows[:,-1]+(1 if kind=='half' else 0))%3]*z[(rows-(1 if kind=='loop' else 0))%3].prod(axis=1)
        if y<L-1:v=v@M
    return float(v@t[rows].prod(axis=1))

def screening():
    out=[]
    for L in [2,3,4,5,6]:
        for b,k in [(0,.5),(.8,0),(.8,.3),(.8,1),(2,.3)]:
            Z=transfer(L,b,k,'none'); W=transfer(L,b,k,'loop')/Z; O=transfer(L,b,k,'half')/Z
            fm=O/math.sqrt(W) if W>0 else None
            if b==0:assert abs(fm-1)<1e-12
            if k==0:assert O==0 and abs(W-r(b)**(L*L))<1e-12
            # A finite per-link normalization cancels for half-length path.
            f=.71; ren=(O*f**(2*L))/math.sqrt(W*f**(4*L)) if W else None
            if fm is not None:assert abs(fm-ren)<1e-12
            out.append(dict(L=L,beta=b,kappa=k,W=W,open=O,FM=fm))
    # Independent direct unitary-gauge enumeration for 2x2.
    a=np.array([(np.arange(3**12)//3**i)%3 for i in range(12)],dtype=np.int8).T
    cos=np.array([1.,-.5,-.5]); h=lambda x,y:2*y+x; v=lambda x,y:6+3*y+x
    P=np.array([a[:,h(x,y)]+a[:,v(x+1,y)]-a[:,h(x,y+1)]-a[:,v(x,y)] for y in range(2) for x in range(2)]).T%3
    for row in out[:5]:
        w=np.exp(row['beta']*cos[P].sum(axis=1)+row['kappa']*cos[a].sum(axis=1)); Z=w.sum()
        half=(a[:,h(0,0)]+a[:,h(1,0)]+a[:,v(2,0)]+a[:,v(2,1)])%3
        assert abs(w@cos[half]/Z-row['open'])<1e-11
        assert abs(w@cos[P.sum(axis=1)%3]/Z-row['W'])<1e-11
    return out

def lr_algebra():
    X=sp.diag(1,-1)/2; T=sp.Matrix([[0,1],[0,0]])
    assert X*T-T*X==T
    I=sp.eye(2); Xb=sp.kronecker_product(X,I)+sp.kronecker_product(I,X)
    TL=sp.kronecker_product(T,I); TR=sp.kronecker_product(I,T)
    assert Xb*TL-TL*Xb==TL and Xb*TR-TR*Xb==TR
    # Redundant copies of a single Abelian charge with positive canonical kinetic terms.
    g=sp.Matrix([3,4]); mass=g*g.T; orth=sp.Matrix([-4,3]);assert mass*orth==sp.zeros(2,1) and mass.rank()==1
    return dict(doublet_commutator_rank=(X*T-T*X).rank(),bidoublet_commutator_ranks=[TL.rank(),TR.rank()],duplicate_abelian_mass_matrix=mass.tolist(),sterile_direction=list(orth),scope='direct product obstruction before LR breaking; duplicate coupling comparator after breaking')

def run():return dict(condensation=condensation(),geometry=geometry(),maxwell=maxwell(),exceptional=exceptional(),screening=screening(),lr=lr_algebra())
if __name__=='__main__': print(json.dumps(run(),indent=2,default=int))
