#!/usr/bin/env python3
"""Non-Abelian Heawood Wilson tomography; run with NumPy + SciPy."""
import itertools,json
import numpy as np
from scipy.linalg import expm
from collections import deque
I=np.eye(2,dtype=complex)
S=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def mat(a,v):return a*I-1j*np.einsum('i,ijk->jk',v,S)
def quat(U):return np.array([np.trace(U).real/2]+[(np.trace(1j*s@U)/2).real for s in S])
def su2(rng):
    a=rng.normal(size=4);a/=np.linalg.norm(a)
    return mat(a[0],a[1:])
def adj(A):return A.conj().T
def dist(A,B):return float(np.linalg.norm(A-B))
def tr(A):return float(np.trace(A).real/2)
def polar(A):
    u,s,v=np.linalg.svd(A);return u@v
def graph():
    E=sorted((i,7+(i+d)%7) for i in range(7) for d in (0,1,3))
    neighbors=[[] for _ in range(14)]
    p=list(range(14))
    def root(i):
        while p[i]!=i:i=p[i]
        return i
    tree=[];ch=[]
    for l,(i,j) in enumerate(E):
        neighbors[i].append(j);neighbors[j].append(i)
        a,b=root(i),root(j)
        if a==b:ch.append(l)
        else:tree.append((i,j));p[a]=b
    cs=[]
    def grow(path):
        if len(path)==6:
            if path[-1] in neighbors[path[0]] and path[1]<path[-1]:cs.append(path)
            return
        for j in neighbors[path[-1]]:
            if j>path[0] and j not in path:grow(path+[j])
    for i in range(14):grow([i])
    words=[]
    for c in cs:
        word=[]
        for i,j in zip(c,c[1:]+c[:1]):
            l=E.index(tuple(sorted((i,j))))
            if l in ch:word.append((ch.index(l)+1)*(1 if i<j else -1))
        words.append(word)
    ids=[8,9,0,2,12,11,4,6]
    assert [words[i] for i in ids]==[[1],[-2],[3],[4,1],[5],[6],[7],[8]]
    ta=[[]for _ in range(14)]
    for i,j in tree:ta[i].append(j);ta[j].append(i)
    paths={0:[0]};q=deque([0])
    while q:
        i=q.popleft()
        for j in ta[i]:
            if j not in paths:paths[j]=paths[i]+[j];q.append(j)
    return E,ch,cs,ids,words,paths
def blk(A,j,i):return A[2*j:2*j+2,2*i:2*i+2]
def pathprod(A,path):
    t=I.copy()
    for i,j in zip(path,path[1:]):t=blk(A,j,i)@t
    return t
def cross(U,V,i,j,k,l,rho,delta=0):
    amps=[blk(V,j,m)@blk(U,m,i) for m in range(14)]
    a=sum(amps);c=0j
    w=np.exp(2j*np.pi/3)
    diag=sum(np.trace(x@rho@adj(x)).real for x in amps)
    for m,n in itertools.product(range(3),repeat=2):
        z=a+(w**m-1)*amps[k]+(w**n-1)*amps[l]
        p=(1-delta)*np.trace(z@rho@adj(z)).real+delta*diag
        assert p>=-1e-14
        c+=p*w**(n-m)/9
    goal=(1-delta)*np.trace(adj(amps[l])@amps[k]@rho)
    assert abs(c-goal)<1e-12
    return c
# Qubit root tomography from four linearly independent density preparations.
states=[(I+S[2])/2,(I-S[2])/2,(I+S[0])/2,(I+S[1])/2]
def inv_tomo(y):
    y0,y1,yx,yy=y
    a=(y0+y1)/2
    return a*I+(yx-a)*S[0]+(yy-a)*S[1]+(y0-y1)/2*S[2]
def encode(word,X):
    W=I.copy()
    for i in word:W=(X[i-1] if i>0 else adj(X[-i-1]))@W
    return W
def reconstruct(W):
    X=W.copy();X[1]=adj(W[1]);X[3]=adj(X[0])@W[3];return X
# Scalar trace reconstruction. No trusted spin frame; words are measured
# by a supplied controlled-loop reference rail.
def scalar_recon(X):
    n=len(X);a=np.array([tr(x) for x in X]);sq=1-a*a
    calls=0
    def pair(i,j):
        nonlocal calls
        if i==j:return sq[i]
        calls+=1;return a[i]*a[j]-tr(X[i]@X[j])
    q=np.zeros((n,3));i=int(np.argmax(sq))
    if sq[i]<1e-12:return np.array([mat(x,v) for x,v in zip(a,q)]),0,0
    q[i,0]=np.sqrt(sq[i])
    for k in range(n):
        if k!=i:q[k,0]=pair(i,k)/q[i,0]
    rem=np.maximum(0,sq-q[:,0]**2);j=int(np.argmax(rem))
    if rem[j]<1e-12:return np.array([mat(x,v) for x,v in zip(a,q)]),n+calls,1
    q[j,1]=np.sqrt(rem[j])
    dij=q[i,0]*q[j,0];crossnorm=q[i,0]*q[j,1]
    for k in range(n):
        if k in (i,j):continue
        djk=pair(j,k);dik=q[i,0]*q[k,0]
        q[k,1]=(djk-q[j,0]*q[k,0])/q[j,1]
        calls+=1
        t=tr(X[i]@X[j]@X[k])
        q[k,2]=(a[i]*a[j]*a[k]-a[i]*djk-a[j]*dik-a[k]*dij-t)/crossnorm
    return np.array([mat(x,v) for x,v in zip(a,q)]),n+calls,int(np.linalg.matrix_rank(q,tol=1e-9))
def run():
    E,ch,cs,ids,words,paths=graph()
    errors=[];gauge_err=[];tomo_err=[];dephase_err=[];round_results=[];scalar_err=[]
    maxcalls=0;settings=0
    for seed in range(4):
        rng=np.random.default_rng(4381+seed)
        H=np.zeros((28,28),complex);weights=rng.uniform(.7,1.3,len(E))
        # All edges random, not tree gauge.
        G=np.zeros_like(H)
        for l,(i,j) in enumerate(E):
            q=su2(rng);H[2*j:2*j+2,2*i:2*i+2]=weights[l]*q
            H[2*i:2*i+2,2*j:2*j+2]=weights[l]*adj(q)
        L=H.copy()
        for l,(i,j) in enumerate(E):
            L[2*j:2*j+2,2*i:2*i+2]/=weights[l]
            L[2*i:2*i+2,2*j:2*j+2]/=weights[l]
        T=[pathprod(L,paths[i]) for i in range(14)]
        X=np.array([adj(T[j])@blk(L,j,i)@T[i] for i,j in [E[k] for k in ch]])
        Wtrue=np.array([encode(words[k],X) for k in ids])
        D=np.zeros_like(H)
        for k in range(14):D[2*k:2*k+2,2*k:2*k+2]=su2(rng)
        Hg=D@H@adj(D)
        d0=blk(D,0,0)
        Lg=D@L@adj(D);Tg=[pathprod(Lg,paths[i]) for i in range(14)]
        # Compare all 28 Wilson words in actual unfixed gauge.
        for c,w in zip(cs,words):
            point=c[0];m=pathprod(L,c+c[:1])
            gauge_err.append(dist(adj(T[point])@m@T[point],encode(w,X)))
        prev=None
        for t in (.12,.06,.03):
            U=expm(-1j*t*H);V=expm(-2j*t*H)
            Ug=expm(-1j*t*Hg);Vg=expm(-2j*t*Hg)
            est=[]
            for b,k in enumerate(ids):
                c=cs[k];i,j,k1,l=c[0],c[3],c[1],c[5]
                # Pass through tree with position-conditioned short-time hops.
                # Normalization uses state-dependent success probability, not
                # an assumed perfect shared spin frame.
                A=pathprod(U,paths[i]);Ag=pathprod(Ug,paths[i])
                mag=1.
                for v,w in zip(c,c[1:]+c[:1]):mag*=weights[E.index(tuple(sorted((v,w))))]
                ym=[]
                for rho in states:
                    r=A@rho@adj(A);r/=np.trace(r).real
                    rg=Ag@d0@rho@adj(d0)@adj(Ag);rg/=np.trace(rg).real
                    z=cross(U,V,i,j,k1,l,r)
                    zg=cross(Ug,Vg,i,j,k1,l,rg)
                    zd=cross(U,V,i,j,k1,l,r,delta=.42)
                    gauge_err.append(abs(z-zg));dephase_err.append(abs(zd-.58*z))
                    ym.append(z/(4*t**6*mag));settings+=27
                est.append(inv_tomo(ym))
            est=np.array(est)
            assert np.linalg.norm(est-Wtrue)<1.0
            error=max(dist(a,b) for a,b in zip(est,Wtrue))
            chord_error=max(dist(a,b) for a,b in zip(reconstruct(np.array([polar(w) for w in est])),X))
            row=dict(seed=seed,t=t,wilson_error=error,chord_error=chord_error)
            if prev is not None:
                ext=(4*est-prev)/3
                row['extrapolated_max_wilson_error']=max(dist(a,b) for a,b in zip(ext,Wtrue))
                row['extrapolated_chord_error']=max(dist(a,b) for a,b in zip(reconstruct(np.array([polar(w) for w in ext])),X))
            round_results.append(row);prev=est
        # Scalar loop invariants determine reconstructed generator in any common root conjugacy.
        # Compare all 1,2,3 words and long random products.
        for control in ['generic','central','collinear','planar']:
            Y=Wtrue.copy()
            if control!='generic':
                v={'central':np.zeros((8,3)),'collinear':np.c_[rng.normal(size=8),np.zeros((8,2))],'planar':np.c_[rng.normal(size=(8,2)),np.zeros(8)]}[control]
                q=np.c_[rng.normal(size=8),v];q/=np.linalg.norm(q,axis=1)[:,None];Y=np.array([mat(z[0],z[1:]) for z in q])
            Z,cnt,rank=scalar_recon(Y);maxcalls=max(maxcalls,cnt)
            for length in [1,2,3,7,12]:
                for _ in range(25):
                    w=rng.integers(1,9,size=length)*rng.choice([-1,1],size=length)
                    scalar_err.append(abs(tr(encode(w,Y))-tr(encode(w,Z))))
    # Quaternion reflection keeps all single/pair data, changes triple and cannot be common SU2 gauge.
    A=[mat(0,e) for e in np.eye(3)]
    B=[mat(0,-e) for e in np.eye(3)]
    assert max(abs(tr(A[i])-tr(B[i])) for i in range(3))<1e-14
    assert max(abs(tr(A[i]@A[j])-tr(B[i]@B[j])) for i,j in itertools.product(range(3),repeat=2))<1e-14
    assert abs(tr(A[0]@A[1]@A[2])-tr(B[0]@B[1]@B[2]))==2
    assert max(gauge_err)<1e-12 and max(dephase_err)<1e-12 and max(scalar_err)<1e-10
    return dict(chords=ch,cycle_count=len(cs),free_basis_indices=ids,free_basis_cycles=[cs[i]for i in ids],free_basis_words=[words[i]for i in ids],root_tree_paths=paths,measurements=settings,gauge_residual=max(gauge_err),dephase_residual=max(dephase_err),max_scalar_trace_residual=max(scalar_err),scalar_probes_max=maxcalls,handedness_triple=[tr(A[0]@A[1]@A[2]),tr(B[0]@B[1]@B[2])],rows=round_results)
# Exact non-Abelian 3-cell boundary identity for an explicitly supplied cube.
def bianchi():
    rng=np.random.default_rng(8032)
    E=[(i,i^(1<<a)) for i in range(8) for a in range(3) if i<i^(1<<a)]
    T=[(i^(1<<int(np.floor(np.log2(i)))),i) for i in range(1,8)]
    ch=[e for e in E if e not in T]
    faces=[]
    for a in range(3):
        b,c=[j for j in range(3) if j!=a]
        for v in range(2):
            i=v<<a
            faces.append([i,i^(1<<b),i^(1<<b)^(1<<c),i^(1<<c)])
    words=[]
    for f in faces:
        w=[]
        for i,j in zip(f,f[1:]+f[:1]):
            e=tuple(sorted((i,j)))
            if e in ch:w.append((1+ch.index(e))*(1 if i<j else -1))
        words.append(w)
    order=[1,-6,-3,-2,5,4]
    free=[]
    for k in order:
        w=words[abs(k)-1];w=w if k>0 else [-j for j in w[::-1]]
        for j in w:
            if free and free[-1]==-j:free.pop()
            else:free.append(j)
    assert free==[]
    assert words==[[-3],[-4],[-2],[1,-5],[-1],[2,4,-5,-3]]
    checks=[]
    for n in (2,3,4):
        err=[];false=[];trace=[]
        for seed in range(20):
            X=[]
            for i in ch:
                Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
                Q,R=np.linalg.qr(Z);Q[:,0]/=np.linalg.det(Q);X.append(Q)
            W=[]
            for w in words:
                A=np.eye(n,dtype=complex)
                for j in w:A=(X[j-1] if j>0 else adj(X[-j-1]))@A
                W.append(A)
            def ordered(W):
                P=np.eye(n,dtype=complex)
                for k in order:P=(W[k-1] if k>0 else adj(W[-k-1]))@P
                return P
            err.append(dist(ordered(W),np.eye(n)))
            # Same six individual Wilson traces, but intentionally inconsistent
            # relative frame on one face: changes face tuple rather than gauge.
            Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            G,R=np.linalg.qr(Z);G[:,0]/=np.linalg.det(G)
            bad=W.copy();bad[0]=G@bad[0]@adj(G)
            trace.append(abs(np.trace(bad[0])-np.trace(W[0])))
            false.append(dist(ordered(bad),np.eye(n)))
        assert max(err)<1e-12 and max(trace)<1e-12 and min(false)>1e-3
        checks.append(dict(SU_n=n,examples=len(err),closure_residual=max(err),unchanged_trace_residual=max(trace),minimum_false_closure_error=min(false),maximum_false_closure_error=max(false)))
    return dict(chords=ch,faces=faces,words=words,face_order_and_orientation=order,free_word=free,groups=checks)
if __name__=='__main__':
    out=run();out['cube_bianchi']=bianchi();print(json.dumps(out,indent=2))

