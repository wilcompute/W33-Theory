"""Exact coupled Klein Hermitian frame from actual 8-torsion automorphisms."""
from itertools import product,combinations
from collections import Counter
import numpy as np,json
GG=np.array([[[0,0,0,1,0,0],[0,0,1,7,1,6],[0,1,0,0,0,1],[7,4,7,0,7,7],[0,4,7,0,7,7],[0,0,4,0,5,0]],[[7,4,7,2,7,1],[6,6,3,7,7,4],[0,2,5,1,4,4],[4,2,0,1,2,0],[2,5,7,4,2,6],[0,7,7,1,5,3]],[[7,7,3,1,0,5],[2,4,7,0,7,4],[0,6,7,5,4,4],[4,6,4,1,6,0],[6,5,7,1,4,2],[4,7,5,5,1,1]]],int)
F=np.array([[7,6,2,4,2,2],[6,7,6,2,2,4],[0,0,5,2,4,2],[4,2,0,1,2,0],[2,4,6,2,1,0],[0,6,4,6,2,3]],int)
I=np.eye(6,dtype=int)
J=np.block([[np.zeros((3,3),int),np.eye(3,dtype=int)],[-np.eye(3,dtype=int),np.zeros((3,3),int)]])
def solve2(M,b):
    U=np.c_[M,b]%2;rk=0;piv=[]
    for i in range(M.shape[1]):
        x=np.flatnonzero(U[rk:,i])
        if not len(x):continue
        k=x[0]+rk;U[[rk,k]]=U[[k,rk]]
        U[np.flatnonzero(U[:,i] & (np.arange(len(U))!=rk))]^=U[rk]
        piv.append(i);rk+=1
    if np.any(U[rk:,-1]):return None,rk,[]
    z=np.zeros(M.shape[1],int);z[piv]=U[:rk,-1]
    null=[]
    for i in range(len(z)):
        if i in piv:continue
        v=np.zeros_like(z);v[i]=1;v[piv]=U[:rk,i];null.append(v)
    return z,rk,null
def liftalpha():
    A0=((F+I)%8)//2
    def res(A):
        rr=[A@A-A+2*I,A.T@J-J@(I-A)]
        for g,d in zip(GG,[0,1,1]):rr.append(g@A-((I-A)if d else A)@g)
        return np.array(rr).ravel()%8
    b=res(A0);assert not np.any(b%4)
    E=np.eye(36,dtype=int).reshape(36,6,6)
    M=np.array([(res(A0+4*e)-b)%8//4 for e in E]).T
    x,rk,_=solve2(M,b//4);assert rk==36
    A=A0+4*x.reshape(6,6);assert not np.any(res(A))
    T=np.array([[0,7,0,7,0,0],[0,6,0,1,1,2],[0,7,0,0,0,0],[0,0,1,4,5,3],[0,0,0,7,4,1],[1,3,7,6,3,3]])
    B=np.array([[1,2],[-1,0]],int);j=np.array([[0,1],[-1,0]],int)
    assert np.array_equal(A@T%8,T@np.kron(np.eye(3,dtype=int),B)%8)
    assert np.array_equal(T.T@J@T%8,np.kron(np.eye(3,dtype=int),j)%8)
    return A,T
def key(g):return tuple(g.ravel())
def group(gen):
    I0=np.eye(len(gen[0]),dtype=int);seen={key(I0):I0};todo=[I0]
    while todo:
        a=todo.pop()
        for g in gen:
            b=a@g%8;k=key(b)
            if k not in seen:seen[k]=b;todo.append(b)
    return seen
def order(g):
    z=np.eye(len(g),dtype=int)
    for k in range(1,100):
        z=z@g%8
        if np.array_equal(z,np.eye(len(g),dtype=int)):return k
    raise ValueError("order")
def inverse(g):
    z=np.eye(len(g),dtype=int)
    for _ in range(order(g)-1):z=z@g%8
    return z
# Ring O = Z[a]/(a²−a+2). Exact integer coordinate arrays, final axis 2.
one=np.array([1,0],int);zero=np.array([0,0],int)
def mul(a,b):
    x,y=np.moveaxis(a,-1,0);u,v=np.moveaxis(b,-1,0)
    return np.stack((x*u-2*y*v,x*v+y*u+y*v),axis=-1)
def conj(a):
    x,y=np.moveaxis(a,-1,0);return np.stack((x+y,-y),axis=-1)
def mdot(A,B):
    return sum(mul(A[:,i,None,:],B[None,i,:,:])for i in range(A.shape[1]))
def det3(A):
    return sum((1 if sum(p[i]>p[j]for i in range(3)for j in range(i+1,3))%2==0 else -1)*mul(mul(A[0,p[0]],A[1,p[1]]),A[2,p[2]]) for p in __import__('itertools').permutations(range(3)))
def det2(A):return mul(A[0,0],A[1,1])-mul(A[0,1],A[1,0])
def inv_unimod(A):
    assert np.array_equal(det3(A),one)
    return np.array([[(-1)**(i+j)*det2(np.delete(np.delete(A,j,axis=0),i,axis=1))for j in range(3)]for i in range(3)])
def mod8eval(A):return (A[...,0]+3*A[...,1])%8
def inv3mod(M):
    d=round(np.linalg.det(M))%8
    assert d%2
    return np.array([[(-1)**(i+j)*round(np.linalg.det(np.delete(np.delete(M,j,axis=0),i,axis=1)))for j in range(3)]for i in range(3)])*pow(int(d),-1,8)%8
def main():
    A,T=liftalpha()
    D=group(GG);assert len(D)==672
    inv={k:inverse(g)for k,g in D.items()}
    orb={key(g@GG[0]@inv[k]%8):g@GG[0]@inv[k]%8 for k,g in D.items()}
    G=group(list(orb.values()));assert len(orb)==48 and len(G)==168
    orders={k:order(g)for k,g in G.items()}
    assert Counter(orders.values())=={1:1,2:21,3:56,4:42,7:48}
    E3=5*(A-6*I)%8
    assert np.array_equal(E3@E3%8,E3)and np.array_equal(A@E3%8,3*E3%8)
    # Actual 3-adic-lift component of rank three: eigenvalue 3 (mod8).
    for cols in combinations(range(6),3):
        V=E3[:,cols]
        good=False
        for rows in combinations(range(6),3):
            if round(np.linalg.det(V[list(rows)]))%2:
                L=inv3mod(V[list(rows)]);good=True;break
        if good:break
    rho8={}
    for k,g in G.items():
        M=L@(g@V%8)[list(rows)]%8
        assert np.array_equal(g@V%8,V@M%8)
        rho8[k]=M
    # Exact ordinary character recovered from actual mod8 trace and order.
    ch={}
    for k,o in orders.items():
        c={1:(3,0),2:(-1,0),3:(0,0),4:(1,0)}
        if o==7:
            tr=int(np.trace(rho8[k])%8)
            assert tr in (2,5)
            ch[k]=np.array((-1,1)if tr==2 else(0,-1),int)
        else:ch[k]=np.array(c[o],int)
        assert mod8eval(ch[k])==np.trace(rho8[k])%8
    assert Counter(tuple(c)for c in ch.values())=={(3,0):1,(-1,0):21,(0,0):56,(1,0):42,(-1,1):24,(0,-1):24}
    # Build an actual unitary frame from 21 involutions. For fixed t,
    # line P_t=(I+rho(t))/2. Gram numerator equals chi(h)+chi(th).
    ts=[k for k,o in orders.items()if o==2];t=G[ts[0]]
    reps={}
    for k,g in G.items():reps.setdefault(key(g@t@inv[k]%8),g)
    reps=[reps[k]for k in ts]
    gram=np.zeros((21,21,2),int)
    for i,g in enumerate(reps):
        for j,h in enumerate(reps):
            k=inv[key(g)]@h%8
            gram[i,j]=ch[key(k)]+ch[key(t@k%8)]
    assert np.array_equal(gram,conj(gram.transpose(1,0,2))) and np.all(gram[np.arange(21),np.arange(21)]==[2,0])
    # A unimodular triple of the actual minimal vectors gives an integral
    # O-basis, and all 21 vectors have integral coordinates in it.
    basis=next(ix for ix in combinations(range(21),3)if np.array_equal(det3(gram[np.ix_(ix,ix)]),one))
    H=gram[np.ix_(basis,basis)]
    C=mdot(inv_unimod(H),gram[list(basis)])
    assert np.array_equal(mdot(conj(C.transpose(1,0,2)),mdot(H,C)),gram)

    # Exact action: g*g_i = g_j * h, where h centralizes t. On its
    # rank-one vacuum line h acts by (chi(h)+chi(th))/2 = ±1.
    rep_index={k:i for i,k in enumerate(ts)};rho={}
    for kg,g in G.items():
        cols=[]
        for i,r in enumerate(reps):
            j=rep_index[key(g@G[ts[i]]@inv[kg]%8)]
            h=inv[key(reps[j])]@g@r%8
            assert np.array_equal(h@t%8,t@h%8)
            c=ch[key(h)]+ch[key(t@h%8)]
            assert c[1]==0 and abs(c[0])==2
            cols.append((c[0]//2)*C[:,j])
        cols=np.array(cols).transpose(1,0,2)
        M=cols[:,list(basis)]
        assert np.array_equal(mdot(M,C),cols)
        assert np.array_equal(mdot(conj(M.transpose(1,0,2)),mdot(H,M)),H)
        assert np.array_equal(det3(M),one)
        rho[kg]=M

    # Find a unit mod8 intertwiner C8 between this coupled O-lattice
    # and actual alpha eigenspace. Solve over F2 then lift to mod4,8.
    def res(X):
        return np.array([X@mod8eval(rho[k])-rho8[k]@X for k in G]).ravel()
    B=np.eye(9,dtype=int).reshape(9,3,3)
    M=np.array([res(e)for e in B]).T
    _,rank,null=solve2(M,np.zeros(M.shape[0],int))
    assert rank==8 and len(null)==1
    X=null[0].reshape(3,3)
    assert round(np.linalg.det(X))%2
    for mod in (2,4):
        y,r,n=solve2(M,(-res(X)//mod)%2);assert y is not None
        X=X+mod*y.reshape(3,3)
    assert not np.any(res(X)%8)
    assert round(np.linalg.det(X))%2

    # Pair and oriented triple overlaps: normalized Gram = gram/2.
    pair=Counter();triple=Counter()
    for i,j in combinations(range(21),2):
        n=mul(gram[i,j],conj(gram[i,j]));assert n[1]==0
        pair[int(n[0])]+=1
    for i,j,k in combinations(range(21),3):
        z=mul(mul(gram[i,j],gram[j,k]),gram[k,i]);triple[tuple(map(int,z))]+=1


    # Check complete 21-line projective frame and its informational channel.
    N=mul(gram,conj(gram));assert not np.any(N[...,1])
    W=N[...,0]
    assert np.array_equal(W@W-7*W,28*np.ones((21,21),int))
    assert np.array_equal(mdot(C,mdot(conj(C.transpose(1,0,2)),H)),14*np.eye(3,dtype=int)[...,None]*one)
    assert np.trace(W)==84 and np.array_equal(W.sum(axis=1),28*np.ones(21,int))
    assert pair=={0:42,1:84,2:84}
    chirality=Counter()
    for (a,b),n in triple.items():chirality[b]+=n
    assert chirality[0]==938 and chirality[-1]+chirality[1]==392 and set(chirality)=={-1,0,1}
    # Exact integral real rank-six norm lattice, certify its minimum by
    # coordinate bounds via diagonal inverse Gram entries (Cauchy-Schwarz).
    def norm(c):
        c=c.reshape(3,1,2)
        n=mdot(conj(c.transpose(1,0,2)),mdot(H,c))[0,0]
        assert n[1]==0
        return int(n[0])
    eye=np.eye(6,dtype=int);Q2=np.array([[norm(eye[i]+eye[j])-norm(eye[i])-norm(eye[j])for j in range(6)]for i in range(6)])
    def det(A):
        if not len(A):return 1
        return sum((-1)**j*int(x)*det(np.delete(np.delete(A,0,axis=0),j,axis=1)) for j,x in enumerate(A[0]))
    d=det(Q2);assert d==343
    assert all(det(Q2[:k,:k])>0 for k in range(1,7))
    import math
    bounds=[math.isqrt(4*det(np.delete(np.delete(Q2,i,axis=0),i,axis=1))//d)for i in range(6)]
    vecs=np.array(list(product(*[range(-b,b+1)for b in bounds])),int)
    vals=np.sum((vecs@Q2)*vecs,axis=1)//2
    assert np.count_nonzero(vals==1)==0 and np.count_nonzero(vals==2)==42 and np.count_nonzero(vals==0)==1
    minimal=set(tuple(v) for v in vecs[vals==2])
    assert minimal==set(tuple((sg*C[:,i]).ravel())for i in range(21)for sg in [-1,1])

    # The same 21 frame labels are actual Fano incident flags at alpha=3
    # modulo two, and one complete anisotropic orbit at alpha=4 mod seven.
    flags=[]
    for k in ts:
        M2=(rho8[k]-np.eye(3,dtype=int))%2
        vv=next(M2[:,j] for j in range(3)if np.any(M2[:,j]))
        row=next(M2[i] for i in range(3)if np.any(M2[i]))
        assert np.array_equal(M2,vv[:,None]*row[None,:]) and vv@row%2==0
        flags.append(tuple(np.r_[vv,row]))
    assert len(set(flags))==21
    def mod7eval(X):return (X[...,0]+4*X[...,1])%7
    def project(v):
        j=next(i for i,a in enumerate(v)if a%7)
        return tuple(map(int,v*pow(int(v[j]),-1,7)%7))
    H7=mod7eval(H);C7=mod7eval(C)
    lines=[project(C7[:,i])for i in range(21)]
    assert len(set(lines))==21 and all(int(C7[:,i]@H7@C7[:,i]%7)==2 for i in range(21))
    pts7={project(np.array(v,int)) for v in product(range(7),repeat=3)if any(v)}
    types=Counter()
    for v in pts7:
        n=int(np.array(v)@H7@np.array(v)%7)
        types['isotropic' if n==0 else 'square' if n in (1,2,4) else 'nonsquare']+=1
    assert types=={'isotropic':8,'square':21,'nonsquare':28}
    eq=0;mod7images=set()
    for k,g in G.items():
        R7=mod7eval(rho[k])
        assert np.array_equal(R7.T@H7@R7%7,H7)
        mod7images.add(key(R7))
        for i,t0 in enumerate(ts):
            j=rep_index[key(g@G[t0]@inv[k]%8)]
            assert project(R7@C7[:,i]%7)==lines[j]
            # Fano flag transformation verified on actual transvection.
            R=rho8[k]%2;v=np.array(flags[i][:3],int);l=np.array(flags[j][3:],int)
            assert np.array_equal(R@v%2,flags[j][:3])
            assert np.array_equal(l@R%2,flags[i][3:])
            eq+=1
    assert len(mod7images)==168 and eq==168*21
    # Full lifted nonsquare antiunitary obstruction in odd dimension:
    # both determinant-changing actual G lifts square to central -I.
    assert all(np.array_equal(g@g%8,-I%8)for g in GG[1:])
    # Actual arithmetic action on alpha complementary modules, exchanged
    # by nonsquare determinant transformations.
    E6=I-E3
    assert np.array_equal(A@E6%8,6*E6%8) and np.array_equal(E6@E6%8,E6%8)
    assert not np.any(E3.T@J@E3%8) and not np.any(E6.T@J@E6%8)
    for g,d in zip(GG,[0,1,1]):assert np.array_equal(g@E3%8,(E6 if d else E3)@g%8)

    # Complete 6D O-lattice / actual Jacobian intertwiner, not merely one
    # split rank-three component. The coefficient of alpha in the
    # Hermitian form is a canonical unimodular alternating form.
    V3=V@X%8
    for cols6 in combinations(range(6),3):
        W0=E6[:,cols6]%8
        if round(np.linalg.det(V3.T@J@W0))%2:break
    Cpair=V3.T@J@W0%8
    H6=(H[...,0]+6*H[...,1])%8
    V6=W0@inv3mod(Cpair)@(3*H6)%8
    assert np.array_equal(V3.T@J@V6%8,3*H6%8)
    Phi=np.zeros((6,6),int)
    for j in range(3):
        Phi[:,2*j]=(V3[:,j]+V6[:,j])%8
        Phi[:,2*j+1]=(3*V3[:,j]+6*V6[:,j])%8
    JH=np.zeros((6,6),int)
    eye6=np.eye(6,dtype=int)
    for i,j in product(range(6),repeat=2):
        xx=eye6[i].reshape(3,1,2);yy=eye6[j].reshape(3,1,2)
        JH[i,j]=mdot(conj(xx.transpose(1,0,2)),mdot(H,yy))[0,0,1]
    assert np.array_equal(Phi.T@J@Phi%8,JH%8) and abs(det(JH))==1
    for k,g in G.items():
        G6=np.zeros((6,6),int)
        for j in range(6):
            v=eye6[j].reshape(3,1,2)
            G6[:,j]=mdot(rho[k],v).ravel()
        assert np.array_equal(g@Phi%8,Phi@G6%8)
    Amul=np.kron(np.eye(3,dtype=int),np.array([[0,-2],[1,1]],int))
    assert np.array_equal(A@Phi%8,Phi@Amul%8)

    # Repair the odd-dimensional antiunitary obstruction via ordinary
    # induced unitary representation on two complex rank-three sectors.
    # H subgroup = PSL x centre; coset reps I,n; n²=-I.
    Hrep=dict(rho)
    Hrep.update({key(-G[k]%8):-m for k,m in rho.items()})
    assert len(Hrep)==336
    n=GG[1];cosets=[I,n];cosinv=[I,inv[key(n)]]
    ind={}
    for k,g in D.items():
        M=np.zeros((6,6,2),int)
        for j,c in enumerate(cosets):
            for i,ci in enumerate(cosinv):
                h=key(ci@g@c%8)
                if h in Hrep:M[3*i:3*i+3,3*j:3*j+3]=Hrep[h];break
            else:raise AssertionError("coset")
        ind[k]=M
    Hblock=np.zeros((6,6,2),int);Hblock[:3,:3]=H;Hblock[3:,3:]=H
    assert len(set(tuple(M.ravel())for M in ind.values()))==672
    checks=0
    for k,g in D.items():
        M=ind[k]
        assert np.array_equal(mdot(conj(M.transpose(1,0,2)),mdot(Hblock,M)),Hblock)
        for h in GG:
            assert np.array_equal(mdot(M,ind[key(h)]),ind[key(g@h%8)])
            checks+=1
    assert np.array_equal(ind[key(-I%8)],-I[...,None]*one)
    return dict(alpha_lift_rank=36,full_O_lattice_to_J8_intertwiner=Phi.tolist(),full_O_lattice_alternating_pairing=JH.tolist(),full_O_lattice_PSL_intertwiner_checks=len(G),alpha=A.tolist(),norm_lattice_gram2=Q2.tolist(),norm_lattice_determinant=int(det(Q2)),norm_lattice_enumeration_bounds=bounds,norm_lattice_points_checked=len(vecs),norm_lattice_minimum=2,norm_lattice_minimal_vectors=42,projective_frame_operator_eigenvalues={"7":1,"7/4":8,"0":12},projective_frame_uniform_channel_traceless_factor="1/4",chirality_histogram=dict(chirality),triangle_chirality_abs_nonzero="sqrt(7)/8",alpha_split_eigenvalues=[3,6],mod2_Fano_flags=[list(map(int,f))for f in flags],mod7_anisotropic_lines=[list(x)for x in lines],mod7_norm_type_counts=dict(types),cross_prime_flag_line_equivariance_checks=eq,nonsquare_lifts_square_to_minusI=2,odd_complex_dimension_antiunitary_square_minusI_impossible=True,induced_six_complex_mode_unitary_group_order=len(ind),induced_group_multiplication_checks=checks,induced_nonsquare_generator=ind[key(n)].tolist(),simultaneous_basis=T.tolist(),Hermitian_H=H.tolist(),eigenspace_basis=V.tolist(),intertwiner=X.tolist(),
        frame_basis_indices=list(basis),frame_coordinates=C.tolist(),frame_Gram2=gram.tolist(),group_order=len(G),normal_order7_orbit=len(orb),
        pair_overlap_numerators_over_four=dict(pair),triple_Bargmann_numerators_over_eight=[[*k,v]for k,v in sorted(triple.items())])
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
