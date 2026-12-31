"""Exact invariant selection and E6 cubic loop coupling from the Klein frame."""
import json,itertools as it
from collections import defaultdict,Counter
import numpy as np
from fractions import Fraction
from math import factorial
# O=Z[a] with a²−a+2=0, a=(1+i√7)/2.
def plus(x,y):return (x[0]+y[0],x[1]+y[1])
def scale(x,n):return (x[0]*n,x[1]*n)
def mul(x,y):
    a,b=x;c,d=y
    return (a*c-2*b*d,a*d+b*c+b*d)
def conj(x):return (x[0]+x[1],-x[1])
def div(x,n):
    assert x[0]%n==0 and x[1]%n==0
    return (x[0]//n,x[1]//n)
def sump(xs):
    r=(0,0)
    for x in xs:r=plus(r,x)
    return r
# Actual verified Klein character class sizes, power maps; both 7 classes.
classes=[(1,1,(3,0)),(21,2,(-1,0)),(56,3,(0,0)),(42,4,(1,0)),(24,7,(-1,1)),(24,7,(0,-1))]
def cp(j,k):
    n,o,c=classes[j]
    if k%o==0:return (3,0)
    if o==4 and k%4==2:return (-1,0)
    if o==7 and k%7 not in (1,2,4):return conj(c)
    return c
def symchars(vals,D):
    S=[(1,0)]
    for d in range(1,D+1):
        S.append(div(sump(mul(vals[k-1],S[d-k])for k in range(1,d+1)),d))
    return S
def finite_dims(D):
    ed={(i,j):symchars([mul(cp(i,k),conj(cp(j,k)))for k in range(1,D+1)],D)for i,j in it.product(range(6),repeat=2)}
    out={}
    for abc in it.product(range(D+1),repeat=3):
        if sum(abc)>D:continue
        a,b,c=abc;s=(0,0)
        for i,j,k in it.product(range(6),repeat=3):
            n=classes[i][0]*classes[j][0]*classes[k][0]
            s=plus(s,scale(mul(mul(ed[i,j][a],ed[j,k][b]),ed[k,i][c]),n))
        z=div(s,168**3);assert z[1]==0;out[abc]=z[0]
    return out
# Weyl-denominator extraction of continuous SU(3)^3 invariants.
Z=(0,)*6
fund=[(1,0),(0,1),(-1,-1)]
def wadd(a,b):return tuple(x+y for x,y in zip(a,b))
def weights(i,j):
    L=[]
    for a,b in it.product(fund,repeat=2):
        z=list(Z);z[2*i:2*i+2]=a;z[2*j:2*j+2]=[-x for x in b];L.append(tuple(z))
    return L
def symweight(W,D):
    A=[defaultdict(int)for _ in range(D+1)];A[0][Z]=1
    for w in W:
        for n in range(1,D+1):
            for p,c in A[n-1].items():A[n][wadd(p,w)]+=c
    return A
def continuous_dims(D):
    W=[symweight(weights(i,j),D)for i,j in [(0,1),(1,2),(2,0)]]
    den={Z:1}
    for j in range(3):
        for r in [(1,-1),(2,1),(1,2)]:
            a=list(Z);a[2*j:2*j+2]=r
            for k,c in list(den.items()):
                p=wadd(k,a);den[p]=den.get(p,0)-c
    den={tuple(-x for x in p):c for p,c in den.items()if c}
    out={}
    for abc in it.product(range(D+1),repeat=3):
        if sum(abc)>D:continue
        a,b,c=abc;A,B,C=[W[i][n]for i,n in enumerate(abc)]
        # Convolve two smaller dictionaries and extract target by third.
        A,B,C=sorted([A,B,C],key=len)
        P=defaultdict(int)
        for u,m in A.items():
            for v,n in B.items():P[wadd(u,v)]+=m*n
        s=0
        for u,m in P.items():
            for d,n in den.items():
                s+=m*n*C.get(tuple(a-b for a,b in zip(d,u)),0)
        out[abc]=s
    return out

FRAME=np.array([[[1, 0], [0, 0], [0, 0], [0, 1], [-1, 1], [-1, 0], [-1, 0], [1, 0], [1, 0], [0, 1], [-1, 0], [0, -1], [-1, 0], [-1, 0], [-1, 1], [-2, 0], [0, 0], [0, -1], [0, 0], [1, -1], [-1, 1]], [[0, 0], [1, 0], [0, 0], [1, 0], [0, 1], [-1, 1], [-1, 0], [0, 0], [1, -1], [2, 0], [0, 1], [0, 0], [0, 1], [-1, 0], [1, 0], [-1, 1], [1, 0], [-1, 0], [1, -1], [0, -1], [1, 0]], [[0, 0], [0, 0], [1, 0], [1, -1], [1, 0], [1, 0], [0, 1], [1, -1], [0, -1], [1, -1], [1, 0], [-1, 0], [0, 0], [-1, 1], [1, 0], [0, 1], [0, -1], [-1, 0], [-1, 0], [-2, 0], [0, 0]]],int)
H=np.array([[[2, 0], [1, -1], [0, -1]], [[0, 1], [2, 0], [1, -1]], [[-1, 1], [0, 1], [2, 0]]],int)
GRAM=np.array([[[2, 0], [1, -1], [0, -1], [-1, 1], [0, 1], [-1, 0], [-1, 0], [0, 0], [-1, 0], [0, 0], [0, -1], [0, -1], [0, 0], [-1, 1], [-1, 0], [-1, 0], [-1, 0], [-1, 0], [-1, 0], [0, 0], [-1, 1]], [[0, 1], [2, 0], [1, -1], [-1, 0], [-1, 1], [-1, 0], [0, -1], [-1, 0], [0, -1], [1, 0], [1, 0], [1, 0], [0, 1], [-1, 0], [1, -1], [0, 0], [0, 0], [-1, 0], [1, -1], [0, 0], [0, 0]], [[-1, 1], [0, 1], [2, 0], [0, -1], [-1, 0], [1, -1], [1, 0], [1, -1], [1, -1], [0, 0], [1, 0], [0, 0], [-1, 0], [-1, 0], [1, 0], [0, 0], [0, -1], [0, -1], [0, 0], [-1, 0], [-1, 0]], [[0, -1], [-1, 0], [-1, 1], [2, 0], [1, 0], [0, 1], [-1, 1], [1, 0], [1, 0], [1, 0], [-1, 1], [-1, 0], [0, 0], [0, 0], [0, 1], [-1, 1], [1, 0], [0, 0], [0, 0], [0, -1], [1, 0]], [[1, -1], [0, -1], [-1, 0], [1, 0], [2, 0], [0, 1], [-1, 1], [0, 0], [-1, 0], [1, -1], [0, 0], [-1, 0], [1, 0], [0, 1], [0, 0], [0, 1], [0, 0], [-1, 1], [-1, 0], [-1, 0], [1, 0]], [[-1, 0], [-1, 0], [0, 1], [1, -1], [1, -1], [2, 0], [0, 1], [1, 0], [0, 0], [0, -1], [1, 0], [0, 0], [1, -1], [0, 0], [0, 0], [1, 0], [1, -1], [1, 0], [-1, 0], [-1, 0], [0, -1]], [[-1, 0], [-1, 1], [1, 0], [0, -1], [0, -1], [1, -1], [2, 0], [0, -1], [0, 0], [-1, 0], [0, 0], [-1, 1], [-1, 0], [1, 0], [1, 0], [1, 0], [-1, 0], [0, 0], [0, 1], [-1, 1], [0, 0]], [[0, 0], [-1, 0], [0, 1], [1, 0], [0, 0], [1, 0], [-1, 1], [2, 0], [1, 0], [0, 0], [0, 0], [0, -1], [0, -1], [-1, 0], [-1, 1], [-1, 0], [1, -1], [1, -1], [-1, 0], [0, -1], [-1, 0]], [[-1, 0], [-1, 1], [0, 1], [1, 0], [-1, 0], [0, 0], [0, 0], [1, 0], [2, 0], [0, 1], [-1, 1], [0, 0], [-1, 0], [0, -1], [0, 1], [-1, 0], [1, 0], [1, -1], [1, 0], [1, -1], [0, 0]], [[0, 0], [1, 0], [0, 0], [1, 0], [0, 1], [-1, 1], [-1, 0], [0, 0], [1, -1], [2, 0], [0, 1], [0, 0], [0, 1], [-1, 0], [1, 0], [-1, 1], [1, 0], [-1, 0], [1, -1], [0, -1], [1, 0]], [[-1, 1], [1, 0], [1, 0], [0, -1], [0, 0], [1, 0], [0, 0], [0, 0], [0, -1], [1, -1], [2, 0], [1, 0], [1, 0], [-1, 0], [1, -1], [1, 0], [1, -1], [0, 0], [0, -1], [-1, 0], [0, -1]], [[-1, 1], [1, 0], [0, 0], [-1, 0], [-1, 0], [0, 0], [0, -1], [-1, 1], [0, 0], [0, 0], [1, 0], [2, 0], [1, 0], [0, -1], [0, -1], [1, -1], [1, 0], [1, 0], [1, -1], [1, 0], [0, -1]], [[0, 0], [1, -1], [-1, 0], [0, 0], [1, 0], [0, 1], [-1, 0], [-1, 1], [-1, 0], [1, -1], [1, 0], [1, 0], [2, 0], [0, 0], [0, -1], [1, 0], [1, 0], [0, 1], [0, -1], [0, 0], [1, -1]], [[0, -1], [-1, 0], [-1, 0], [0, 0], [1, -1], [0, 0], [1, 0], [-1, 0], [-1, 1], [-1, 0], [-1, 0], [-1, 1], [0, 0], [2, 0], [0, 0], [1, 0], [-1, 1], [0, 1], [0, 1], [0, 1], [1, 0]], [[-1, 0], [0, 1], [1, 0], [1, -1], [0, 0], [0, 0], [1, 0], [0, -1], [1, -1], [1, 0], [0, 1], [-1, 1], [-1, 1], [0, 0], [2, 0], [0, 1], [0, 0], [-1, 0], [1, 0], [-1, 0], [1, 0]], [[-1, 0], [0, 0], [0, 0], [0, -1], [1, -1], [1, 0], [1, 0], [-1, 0], [-1, 0], [0, -1], [1, 0], [0, 1], [1, 0], [1, 0], [1, -1], [2, 0], [0, 0], [0, 1], [0, 0], [-1, 1], [1, -1]], [[-1, 0], [0, 0], [-1, 1], [1, 0], [0, 0], [0, 1], [-1, 0], [0, 1], [1, 0], [1, 0], [0, 1], [1, 0], [1, 0], [0, -1], [0, 0], [0, 0], [2, 0], [1, 0], [1, -1], [1, -1], [1, -1]], [[-1, 0], [-1, 0], [-1, 1], [0, 0], [0, -1], [1, 0], [0, 0], [0, 1], [0, 1], [-1, 0], [0, 0], [1, 0], [1, -1], [1, -1], [-1, 0], [1, -1], [1, 0], [2, 0], [0, 0], [1, 0], [0, -1]], [[-1, 0], [0, 1], [0, 0], [0, 0], [-1, 0], [-1, 0], [1, -1], [-1, 0], [1, 0], [0, 1], [-1, 1], [0, 1], [-1, 1], [1, -1], [1, 0], [0, 0], [0, 1], [0, 0], [2, 0], [1, 0], [1, 0]], [[0, 0], [0, 0], [-1, 0], [-1, 1], [-1, 0], [-1, 0], [0, -1], [-1, 1], [0, 1], [-1, 1], [-1, 0], [1, 0], [0, 0], [1, -1], [-1, 0], [0, -1], [0, 1], [1, 0], [1, 0], [2, 0], [0, 0]], [[0, -1], [0, 0], [-1, 0], [1, 0], [1, 0], [-1, 1], [0, 0], [-1, 0], [0, 0], [1, 0], [-1, 1], [-1, 1], [0, 1], [1, 0], [1, 0], [0, 1], [0, 1], [-1, 1], [1, 0], [0, 0], [2, 0]]],int)
RHO=np.array([[[[-2, 0], [-1, 1], [0, 1]], [[-1, 1], [1, 0], [1, 0]], [[0, 1], [1, 0], [1, -1]]], [[[-1, 0], [-1, 0], [-1, 1]], [[-1, 1], [0, 1], [1, 0]], [[1, 0], [0, 0], [0, 0]]]],int)
def balanced_dims(D):
    f=[(0,0)]*(D+1)
    for i,j,k in it.product(range(6),repeat=3):
        vals=[sump([mul(cp(i,p),conj(cp(j,p))),mul(cp(j,p),conj(cp(k,p))),mul(cp(k,p),conj(cp(i,p)))])for p in range(1,D+1)]
        S=symchars(vals,D);n=classes[i][0]*classes[j][0]*classes[k][0]
        for d,s in enumerate(S):f[d]=plus(f[d],scale(mul(s,conj(s)),n))
    finite=[div(s,168**3)[0]for s in f]
    W=symweight(sum([weights(i,j)for i,j in [(0,1),(1,2),(2,0)]],[]),D)
    den={Z:1}
    for j in range(3):
        for r in [(1,-1),(2,1),(1,2)]:
            x=list(Z);x[2*j:2*j+2]=r
            for k,c in list(den.items()):
                p=wadd(k,x);den[p]=den.get(p,0)-c
    den={p:c for p,c in den.items()if c}
    cont=[]
    for n in range(D+1):
        P=W[n];s=0
        for p,v in P.items():
            for d,c in den.items():s+=v*c*P.get(wadd(p,d),0)
        cont.append(s)
    return finite,cont
# O arithmetic for arrays.
def mmul(a,b):
    x,y=np.moveaxis(a,-1,0);u,v=np.moveaxis(b,-1,0)
    return np.stack((x*u-2*y*v,x*v+y*u+y*v),axis=-1)
def mdot(A,B):return sum(mmul(A[:,i,None,:],B[None,i,:,:])for i in range(A.shape[1]))
def mconj(A):
    x,y=np.moveaxis(A,-1,0);return np.stack((x+y,-y),axis=-1)
def mkey(A):return tuple(map(int,A.ravel()))
def frame_cert():
    one=np.array([1,0],int)
    I=np.eye(3,dtype=int)[...,None]*one
    G={mkey(I):I};todo=[I];frames={mkey(FRAME[:,i]) for i in range(21)}|{mkey(-FRAME[:,i])for i in range(21)}
    while todo:
        a=todo.pop()
        for b in RHO:
            c=mdot(a,b);k=mkey(c)
            if k not in G:G[k]=c;todo.append(c)
    assert len(G)==168
    for g in G.values():
        assert np.array_equal(mdot(mconj(g.transpose(1,0,2)),mdot(H,g)),H)
        assert {mkey(mdot(g,FRAME)[:,i])for i in range(21)}<=frames
    assert np.array_equal(mdot(mconj(FRAME.transpose(1,0,2)),mdot(H,FRAME)),GRAM)
    # Quartic coefficient tensor in integer O coordinates, scaled by four
    # since each normalized vector contributes (1/sqrt2)^4.
    T=np.zeros((3,3,3,3,2),int)
    for abcd in it.product(range(3),repeat=4):
        r=one[None,:]*np.ones((21,1),int)
        for a in abcd:r=mmul(r,FRAME[a])
        T[abcd]=r.sum(axis=0)
    assert np.any(T)
    # Norm² = sum Gram_ij^4 / 16, exact.
    n=mmul(mmul(GRAM,GRAM),mmul(GRAM,GRAM)).sum(axis=(0,1))
    assert n[1]==0
    norm=Fraction(int(n[0]),16)
    # exact character of symmetric-square irrep (check norm 1).
    char2=[symchars([cp(j,k)for k in (1,2)],2)[2]for j in range(6)]
    assert div(sump(scale(mul(s,conj(s)),classes[j][0])for j,s in enumerate(char2)),168)==(1,0)
    # Numerically transform actual frame to orthonormal physical coords and
    # independently check full one- and two-body Choi marginals.
    alpha=(1+1j*np.sqrt(7))/2
    HC=H[...,0]+alpha*H[...,1];C=FRAME[...,0]+alpha*FRAME[...,1]
    V=np.linalg.cholesky(HC).conj().T@C/np.sqrt(2)
    assert np.max(abs(V.conj().T@V-(GRAM[...,0]+alpha*GRAM[...,1])/2))<1e-12
    T0=np.einsum('ai,bi,ci,di->abcd',V,V,V,V)
    assert abs(np.vdot(T0,T0)-float(norm))<1e-11
    psi=T0/np.sqrt(float(norm));r1=psi.reshape(3,27)@psi.reshape(3,27).conj().T
    r2=psi.reshape(9,9)@psi.reshape(9,9).conj().T
    S=np.eye(9).reshape(3,3,3,3).transpose(1,0,2,3).reshape(9,9)
    res1=np.max(abs(r1-np.eye(3)/3));res2=np.max(abs(r2-(np.eye(9)+S)/12))
    assert max(res1,res2)<1e-12
    # Exact norm symmetry yields encoded map W=√3 T with reference first.
    # Test all matrix units, physical output1 after tracing 2 and3.
    W=np.sqrt(3)*psi.reshape(3,27).T
    assert np.max(abs(W.conj().T@W-np.eye(3)))<1e-12
    err=0.
    for i,j in it.product(range(3),repeat=2):
        rho=np.outer(W[:,i],W[:,j].conj()).reshape(3,9,3,9)
        share=np.einsum('abcb->ac',rho)
        target=np.eye(3)*int(i==j)/4;target=target.astype(complex);target[j,i]+=1/4
        err=max(err,float(np.max(abs(share-target))))
    assert err<1e-12
    # Actual invariant quartic q(X)=sum(<v_i|X|v_j>)^4. For rank-one
    # X=P_k, quartic value is absolute fourth-moment of row k squared.
    identity_val=norm
    pvals=[]
    for k in range(21):
        g=GRAM[k]
        s=mmul(mmul(g,g),mmul(g,g)).sum(axis=0)
        n=mmul(s,mconj(s));assert n[1]==0
        pvals.append(Fraction(int(n[0]),256))
    assert len(set(pvals))==1
    # Chirality from E6 loop on actual rank-one fields.
    loops=Counter();phase=Counter()
    for i,j,k in it.product(range(21),repeat=3):
        z=mul(mul(tuple(GRAM[i,j]),tuple(GRAM[j,k])),tuple(GRAM[k,i]))
        loops[tuple(map(int,z))]+=1
        phase[int(z[1])]+=1
    return dict(group_order=len(G),quartic_tensor_scaled4=T.tolist(),quartic_tensor_norm2=str(norm),quartic_identity_value=str(identity_val),quartic_rank_one_frame_value=str(pvals[0]),symmetric_square_character_norm=1,one_body_marginal_max_residual=float(res1),two_body_marginal_max_residual=float(res2),single_share_transpose_channel_residual=err,ordered_triple_loop_numerators_over_eight=[[*k,v]for k,v in sorted(loops.items())],ordered_triple_chirality=dict(phase))
def cubic_cert():
    ix=lambda b,i,j:9*b+3*i+j
    def eps(i,j,k):
        if len({i,j,k})<3:return 0
        return (-1)**sum(x>y for r,x in enumerate([i,j,k])for y in [i,j,k][r+1:])
    D=[]
    for b in range(3):D.append({tuple(sorted(ix(b,i,p[i])for i in range(3))):eps(*p)for p in it.permutations(range(3))})
    D.append({tuple(sorted([ix(0,a,b),ix(1,b,c),ix(2,c,a)])):1 for a,b,c in it.product(range(3),repeat=3)})
    F={}
    for d,sg in zip(D,[1,1,1,-1]):
        for m,c in d.items():F[m]=sg*c
    assert len(F)==45
    def T(a,b,c):
        M=np.zeros((27,27),int)
        for d,e in it.product(range(3),repeat=2):
            for out,inp,s in [(ix(2,c,d),ix(0,e,b),eps(d,a,e)),(ix(0,a,d),ix(1,e,c),eps(d,b,e)),(ix(1,b,d),ix(2,e,a),eps(d,c,e))]:
                M[out,inp]=s
        return M
    def diff(F,T):
        out=Counter();entries=np.argwhere(T)
        by=defaultdict(list)
        for j,k in entries:by[int(j)].append((int(k),int(T[j,k])))
        for mon,c in F.items():
            for pos,i in enumerate(mon):
                for k,v in by[i]:
                    m=list(mon);m[pos]=k;out[tuple(sorted(m))]+=c*v
        return {m:c for m,c in out.items()if c}
    def blockgen(f,E):
        M=np.zeros((27,27),int)
        for a,b in it.product(range(3),repeat=2):
            for x in range(3):
                M[ix(f,a,x),ix(f,b,x)]+=E[a,b]
                M[ix((f-1)%3,x,b),ix((f-1)%3,x,a)]-=E[a,b]
        return M
    elementary=[]
    for f in range(3):
        for a,b in it.product(range(3),repeat=2):
            if a!=b:
                E=np.zeros((3,3),int);E[a,b]=1;elementary.append(blockgen(f,E))
        for a in (0,1):
            E=np.zeros((3,3),int);E[a,a]=1;E[a+1,a+1]=-1;elementary.append(blockgen(f,E))
    Tset=[T(a,b,c)for a,b,c in it.product(range(3),repeat=3)]
    B=np.array(elementary+Tset+[M.T for M in Tset])
    assert B.shape==(78,27,27)
    assert all(not diff(F,M)for M in B)
    # fixed t enforces same coefficient for determinants and opposite loop
    res=[diff(d,Tset[0])for d in D];mon=set().union(*(set(r)for r in res))
    rows=np.array([[r.get(m,0)for r in res]for m in sorted(mon)])
    assert np.all(rows@np.array([1,1,1,-1])==0)
    assert abs(round(np.linalg.det(rows[:,:3].T@rows[:,:3])))>0
    # Exact Lie closure using rational projection with integral denominator18.
    V=B.reshape(78,729);G=V@V.T
    N=np.rint(np.linalg.inv(G)*18).astype(int)
    assert np.array_equal(N@G,18*np.eye(78,dtype=int))
    checks=0; NV=N@V
    for i,j in it.combinations(range(78),2):
        comm=(B[i]@B[j]-B[j]@B[i]).ravel()
        c=NV@comm
        assert np.array_equal(c@V,18*comm)
        checks+=1
    # Exact lower bound on full cubic stabilizer rank via modular elimination.
    dics=[]
    for i,j in it.product(range(27),repeat=2):
        E=np.zeros((27,27),int);E[i,j]=1;dics.append(diff(F,E))
    keys=sorted(set().union(*(set(d)for d in dics)))
    L=np.array([[d.get(m,0)for d in dics]for m in keys],int)%1009
    rank=0
    for i in range(729):
        v=np.flatnonzero(L[rank:,i])
        if not len(v):continue
        k=int(v[0])+rank;L[[rank,k]]=L[[k,rank]]
        L[rank]=L[rank]*pow(int(L[rank,i]),-1,1009)%1009
        sel=np.flatnonzero(L[rank+1:,i])+rank+1
        if len(sel):L[sel]=(L[sel]-L[sel,i,None]*L[rank])%1009
        rank+=1
        if rank==len(L):break
    assert rank==651
    # central sign action on determinant and trace
    center=[]
    for s in it.product([1,-1],repeat=3):
        edge=[s[i]*s[(i+1)%3]for i in range(3)]
        center.append([*s,*edge,edge[0]*edge[1]*edge[2]])
    assert sum(all(v==1 for v in r[3:])for r in center)==2
    return dict(cubic_stabilizer_dim=729-rank,cubic_stabilizer_modular_rank=rank,lie_closure_checks=checks,offdiagonal_generators=len(Tset)*2,unique_relative_coefficients=[1,1,1,-1],primitive_generator_norm2=[int(np.sum(B[0]**2)),int(np.sum(Tset[0]**2))],symmetric_cubic_tensor_norm2="15/2",normalized_cubic_support_weights=["2/15","2/15","2/15","3/5"],central_sign_census=center)
def main():
    f=finite_dims(5);g=continuous_dims(5)
    holf=[sum(v for k,v in f.items()if sum(k)==n)for n in range(6)]
    holg=[sum(v for k,v in g.items()if sum(k)==n)for n in range(6)]
    assert holf==[1,0,0,4,3,0] and holg==[1,0,0,4,0,0]
    bf,bg=balanced_dims(4);assert bf==[1,3,18,98,711]and bg==[1,3,18,83,363]
    return dict(holomorphic_finite=holf,holomorphic_continuous=holg,holomorphic_multidegrees=[[*k,v,g[k]]for k,v in f.items()if v],balanced_finite=bf,balanced_continuous=bg,frame=frame_cert(),E6=cubic_cert())
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
