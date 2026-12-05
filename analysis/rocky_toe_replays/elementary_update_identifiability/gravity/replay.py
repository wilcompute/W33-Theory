"""Exact nine-ray Lorentzian curvature reconstruction and affine cube test."""
from itertools import combinations, product
import json
import sympy as S
import numpy as np

dim = 4
pairs = list(combinations(range(dim), 2))
pos = {p:i for i,p in enumerate(pairs)}
basis = list(combinations(range(len(pairs)), 2))
basis += [(i,i) for i in range(len(pairs))]
bpos={b:k for k,b in enumerate(basis)}
eta=S.diag(-1,1,1,1)

def entry(a,b,c,d):
    row=S.zeros(1,21)
    if a==b or c==d:
        return row
    i=pos[tuple(sorted((a,b)))]; j=pos[tuple(sorted((c,d)))]
    row[bpos[tuple(sorted((i,j)))]]=(1 if a<b else -1)*(1 if c<d else -1)
    return row

alg = entry(0,1,2,3) + entry(0,2,3,1) + entry(0,3,1,2)
constant=S.Matrix([eta[pairs[i][0],pairs[j][0]]*eta[pairs[i][1],pairs[j][1]] -
                   eta[pairs[i][0],pairs[j][1]]*eta[pairs[i][1],pairs[j][0]] for i,j in basis])
ri = S.Rational
rays = [tuple(s if i==j else 0 for i in range(3)) for j in range(3) for s in (-1,1)]
rays += [(ri(3,5),ri(4,5),0),(ri(3,5),0,ri(4,5)),(0,ri(3,5),ri(4,5))]

def meas(x,y,z,w):
    return sum((x[a]*y[b]*z[c]*w[d]*entry(a,b,c,d)
                for a,b,c,d in product(range(4),repeat=4)
                if x[a] and y[b] and z[c] and w[d]),S.zeros(1,21))

def rayrows(n):
    n=S.Matrix(n)
    axis=next(S.eye(3)[:,i] for i in range(3) if n.cross(S.eye(3)[:,i])!=S.zeros(3,1))
    u=n.cross(axis); v=n.cross(u)
    U=S.Matrix([0,*u]); V=S.Matrix([0,*v]); k=S.Matrix([1,*n])
    assert (k.T*eta*k)[0]==(U.T*eta*k)[0]==(V.T*eta*k)[0]==(U.T*eta*V)[0]==0
    return S.Matrix.vstack(meas(U,k,U,k),meas(U,k,V,k),meas(V,k,V,k))

def tomography():
    M=alg
    ranks=[]
    for n in rays:
        M=S.Matrix.vstack(M,rayrows(n))
        ranks.append(M.rank()-1)
    assert ranks==[3,6,9,12,15,16,17,18,19]
    assert M*constant==S.zeros(M.rows,1)
    assert M.nullspace()[0] * constant[constant.rows-1]==constant*M.nullspace()[0][constant.rows-1]
    # A single timelike sectional measurement supplies a rank-20 inverse.
    tm=entry(0,1,0,1)
    N=S.Matrix.vstack(M,tm)
    piv=N.T.rref()[1]
    Q=N[list(piv),:]
    assert Q.shape==(21,21)
    test=S.Matrix([i*i-3*i for i in range(21)])
    test-=int((alg*test)[0])*S.Matrix([1 if i==list(alg).index(1) else 0 for i in range(21)])
    assert (alg*test)[0]==0
    assert Q.inv()*(Q*test)==test and (tm*constant)[0]==-1
    return dict(ray_ranks=ranks,survivor_dimension=21-M.rank(),
                full_rank_with_section=Q.rank()-1,determinant=str(Q.det()),
                independent_equations=list(piv))

def lattice():
    # Commuting forward shifts on a periodic 3^4 chart; integer data represent
    # twice the usual linearized Riemann convention (sign fixed below).
    from math import lcm
    size=3; shape=(size,)*4; zero=(0,)*4
    rng=np.random.default_rng(0xB1A)
    g=rng.integers(-4,5,size=(4,4,*shape),dtype=np.int64)
    g=g+g.swapaxes(0,1)
    D=lambda f, a:np.roll(f,-1,axis=a)-f
    DD=lambda f,a,b:D(D(f,a),b)
    curv=np.zeros((4,)*4+shape,dtype=np.int64)
    for a,b,c,d in product(range(4),repeat=4):
        curv[a,b,c,d]=DD(g[a,d],b,c)+DD(g[b,c],a,d)-DD(g[b,d],a,c)-DD(g[a,c],b,d)
    assert np.array_equal(curv,-curv.swapaxes(0,1))
    assert np.array_equal(curv,curv.transpose(2,3,0,1,4,5,6,7))
    for v,a,b,c,d in product(range(4),repeat=5):
        assert not np.any(D(curv[a,b,c,d],v)+D(curv[b,v,c,d],a)+D(curv[v,a,c,d],b))
    optical=[rayrows(n) for n in rays]
    M=S.Matrix.vstack(alg,*optical,entry(0,1,0,1))
    piv=M.T.rref()[1]; Q=M[list(piv),:]; inv=Q.inv()
    scale=lcm(*(int(q.q) for q in inv))*lcm(*(int(q.q) for q in Q))
    inputs=np.array([curv[*pairs[i],*pairs[j]] for i,j in basis])
    indexed=np.array(Q.tolist(),dtype=object)@inputs.reshape(21,-1)
    assert not np.any(indexed[0])
    assert piv[-1]==M.rows-1
    indexed[-1]=0  # remove the timelike readout rather than giving the true scalar
    candidate_scaled=np.array(np.array((inv*scale).tolist(),dtype=object)@indexed,
                              dtype=np.int64).reshape(21,*shape)
    constant_scaled=np.array(constant,dtype=np.int64).ravel()
    delta=scale*inputs-candidate_scaled
    anchor=bpos[(pos[(0,1)],pos[(0,1)])]
    rho=-delta[anchor]
    assert np.array_equal(delta,rho[None,...]*constant_scaled[:,None,None,None,None])
    eta_sign=(-1,1,1,1)
    def ricci(field):
        R=np.zeros((4,4,*shape),dtype=np.int64)
        for b,d in product(range(4),repeat=2):
            for a in range(4):
                row=np.array(entry(a,b,a,d),dtype=np.int64).ravel()
                R[b,d]+=eta_sign[a]*np.tensordot(row,field,axes=1)
        return R,sum(eta_sign[a]*R[a,a] for a in range(4))
    raw,raw_scalar=ricci(scale*inputs)
    bar,bar_scalar=ricci(candidate_scaled)
    trfree4=4*bar-np.asarray(eta,dtype=np.int64)[:,:,None,None,None,None]*bar_scalar
    fluxes=[sum(eta_sign[a]*D(trfree4[a,b],a) for a in range(4)) for b in range(4)]
    assert all(np.array_equal(fluxes[b],D(raw_scalar,b)) for b in range(4))
    recovered=np.zeros(shape,dtype=np.int64)
    for v in product(range(size),repeat=4):
        x=list(zero)
        for b in range(4):
            for _ in range(v[b]):
                recovered[v]+=fluxes[b][tuple(x)];x[b]+=1
    for b in range(4):
        assert np.array_equal(D(recovered,b),fluxes[b])
    assert np.array_equal(recovered,raw_scalar-raw_scalar[zero])
    # Periodic Hessians sum to zero so the *externally chosen* zero-mean anchor
    # restores the missing number, not local optical measurement.
    assert recovered.sum()%recovered.size==0
    recovered-=recovered.sum()//recovered.size
    assert np.array_equal(recovered,raw_scalar)
    assert np.all((recovered-bar_scalar)%12==0)
    restored=candidate_scaled+((recovered-bar_scalar)//12)[None,...]*constant_scaled[:,None,None,None,None]
    assert np.array_equal(restored,scale*inputs)
    return dict(sites=size**4,differential_bianchi_tests=4**5*size**4,
                scalar_mod_constant=True,anchored_curvature_exact=True,
                scale=scale,scalar_range=[int(raw_scalar.min()//scale),int(raw_scalar.max()//scale)])

def cx(a):
    r=S.zeros(3)
    for i,j in product(range(3),repeat=2):
        r[i,j]=sum(S.LeviCivita(i,k,j)*a[k] for k in range(3))
    return r

def affine(i,h):
    A=cx(S.eye(3)[:,i])
    R=(S.eye(3)-h*A/2).inv()*(S.eye(3)+h*A/2)
    return R.row_join(h*S.eye(3)[:,i]).col_join(S.Matrix([[0,0,0,1]]))

def cube():
    # Spatial subgroup of the Lorentz+translation frame transport, with inert time.
    # Non-uniform coframes on the 12 directed edges exercise transports.
    edges={(v,i):affine(i,ri(1+sum((k+1)*v[k] for k in range(3)),5+i))
           for v in product(range(2),repeat=3) for i in range(3) if not v[i]}
    def path(seq,start=(0,0,0)):
        U=S.eye(4); v=list(start)
        for i in seq:
            U=U*edges[(tuple(v),i)]
            v[i]=1
        return U
    perms=[(0,1,2),(1,0,2),(1,2,0),(2,1,0),(2,0,1),(0,2,1)]
    P=list(map(path,perms))
    transported=[a*b.inv() for a,b in zip(P,P[1:]+P[:1])]
    naive=[]; lifts=[]
    for seq,q in zip(perms,perms[1:]+perms[:1]):
        k=next(i for i in range(3) if seq[i]!=q[i])
        i,j=seq[k:k+2]; v=[int(r in seq[:k]) for r in range(3)]
        naive.append(path((i,j),v)*path((j,i),v).inv())
        L=path(seq[:k])
        lifts.append(L*naive[-1]*L.inv())
    assert lifts==transported
    prod=lambda mats:S.prod(mats,start=S.eye(4))
    assert prod(transported)==S.eye(4)
    assert prod(naive)!=S.eye(4)
    h=S.symbols('h')
    X,Y=affine(0,h),affine(1,h)
    C=(X*Y*X.inv()*Y.inv()).applyfunc(S.factor)
    lead=S.Matrix(4,4,lambda i,j:S.diff((C-S.eye(4))[i,j],h,2).subs(h,0)/2)
    target=cx([0,0,1]).row_join(S.Matrix([0,0,2])).col_join(S.zeros(1,4))
    assert lead==target
    C=C.subs(h,ri(1,2))
    assert C!=S.eye(4)
    return dict(cube_product_identity=True,naive_product_identity=False,
                leading_rotation_axis=[0,0,1],leading_translation=[0,0,2],
                rational_square_h_1_2=[[str(C[i,j]) for j in range(4)] for i in range(4)])

if __name__=='__main__':
    print(json.dumps(dict(tomography=tomography(),linear_lattice=lattice(),cartan=cube()),indent=2))
