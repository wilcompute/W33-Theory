"""Single-fermion gauge hops, pair binding, and loss-record transfer across split histories.
Requires photon.py in same packet for C,D and exact local controls.
"""
import itertools as it,json
from pathlib import Path
import numpy as np,scipy.sparse as sp
from scipy.sparse.linalg import eigsh,expm_multiply
from photon import C,D,A,b,controls,check,mx,sq,fid,apply_fermion
# Triangle links 0->1, 1->2, 0->2. 0-root tree consists of two direct links.
edges=[(0,1),(1,2),(0,2)]
G=np.array([[1,0,1],[-1,1,0],[0,-1,-1]])
p=np.array([[0,0,0],[1,0,0],[0,0,1]])
B=np.array([1,1,-1])
assert not np.any(G@B)
positions=list(it.product(range(3),repeat=3));pi={x:i for i,x in enumerate(positions)}
perms=list(it.permutations(range(3)))
permuted=[np.array([pi[tuple(x[i] for i in perm)] for x in positions]) for perm in perms]
# Actual elementary orbital-species fermion signs in ordered global basis.
# Species-major basis: within each orbital's block, order sites 0,1,2.
# At most one particle per orbital species, and optional flag species 9.
car=0
for I in b[3]:
    for xs in positions:
        st=tuple(3*a+x for a,x in zip(I,xs))
        for j,a in enumerate(I):
            for x,y in edges:
                for u,v in ((x,y),(y,x)):
                    if xs[j]!=u:continue
                    st1,s1=apply_fermion(st,3*a+u,False);st2,s2=apply_fermion(st1,3*a+v,True)
                    target=list(xs);target[j]=v
                    assert s1*s2==1 and st2==tuple(3*a+x for a,x in zip(I,target))
                    car+=1
# Same check for two old species plus co-moving flag
for I in b[2]:
    I=(*I,9)
    for xs in positions:
        st=tuple(3*a+x for a,x in zip(I,xs))
        for j,a in enumerate(I):
            for x,y in edges:
                for u,v in ((x,y),(y,x)):
                    if xs[j]!=u:continue
                    st1,s1=apply_fermion(st,3*a+u,False);st2,s2=apply_fermion(st1,3*a+v,True)
                    target=list(xs);target[j]=v
                    assert s1*s2==1 and st2==tuple(3*a+x for a,x in zip(I,target))
                    car+=1
def run(M=7,J=2.,t=.65,e=.2,K=1.):
    n=2*M+1;N=n*27;flux=np.arange(-M,M+1)
    def shift(d):
        i=np.arange(n);j=i+d;ok=(j>=0)&(j<n)
        return sp.csr_matrix((np.ones(ok.sum()),(j[ok],i[ok])),shape=(n,n))
    W=shift(1);V=-K*(W+W.T)/2
    E=flux[:,None]*B;Hvac=sp.diags(e*np.sum(E*E,axis=1)/2)+V
    val,vec=eigsh(Hvac,k=1,which='SA',v0=np.ones(n),tol=1e-12);psi=vec[:,0]
    psi*=np.sign(psi[M])
    blocks=[[None]*27 for _ in positions]
    potential=[]
    for i,xs in enumerate(positions):
        pp=sum(p[x] for x in xs)
        q=3*np.eye(3,dtype=int)[0]-sum(np.eye(3,dtype=int)[x] for x in xs)
        assert np.all((pp+E)@G.T==q)
        bind=-J*sum(a==b for a,b in it.combinations(xs,2))
        blocks[i][i]=sp.diags(e*np.sum((pp+E)**2,axis=1)/2+bind)+V
        for k,x in enumerate(xs):
            for l,(u,v) in enumerate(edges):
                for a,bb,sgn in ((u,v,1),(v,u,-1)):
                    if x!=a:continue
                    ys=list(xs);ys[k]=bb;yi=pi[tuple(ys)]
                    delta=p[a]-p[bb];delta=delta.copy();delta[l]+=sgn
                    d=delta[1];assert np.array_equal(B*d,delta)
                    assert blocks[yi][i] is None
                    blocks[yi][i]=-t*shift(d)
    Hmot=sp.bmat(blocks,format='csr')
    assert (Hmot-Hmot.T).nnz==0
    for perm in permuted:
        perm_ext=(perm[:,None]*n+np.arange(n)[None,:]).ravel()
        assert (Hmot[perm_ext][:,perm_ext]-Hmot).nnz==0
    # Internal controls only when three objects are colocated.
    X=np.zeros((4,4));X[0,1]=X[1,0]=1;X[2,3]=X[3,2]=1
    Z=np.diag([1.,-1,1,-1]);hs=[.18*X,.22*Z,.17j*Z@X]
    h2,h3=zip(*(controls(h) for h in hs))
    def full(ctrl):
        d=ctrl[0].shape[0];zero=sp.csr_matrix((n*d,n*d))
        U=sp.block_diag([sp.kron(sp.eye(n),sp.csr_matrix(ctrl[xs[0]]),format='csr') if len(set(xs))==1 else zero
                         for xs in positions],format='csr')
        return sp.kron(Hmot,sp.eye(d),format='csr')+U
    H3=full(h3);H2=full(h2);Hg=full(hs)
    init=np.zeros((N,4),complex);ls=np.array([1,1j,1,0])/np.sqrt(3);init[:n]=psi[:,None]*ls
    T=2.
    ideal=expm_multiply(-1j*T*Hg,init.ravel()).reshape(N,4)
    initial=init@C.T
    actual=expm_multiply(-1j*T*H3,initial.ravel()).reshape(N,84)
    res=mx(actual-ideal@C.T);check(res)
    # Actual global loss maps, not just local A: remove species a in slot r,
    # put flag species 9 last, and permute corresponding position coordinates.
    oldmap=[]
    for l in range(9):
        columns=[]
        for j,I in enumerate(b[3]):
            if l not in I:continue
            r=I.index(l);s=tuple(k for k in range(3) if k!=r)+(r,)
            newI=tuple(k for k in I if k!=l);z=b[2].index(newI)
            perm=np.array([pi[tuple(x[k] for k in s)] for x in positions])
            dest=(perm[:,None]*n+np.arange(n)[None,:]).ravel()
            # Explicit check on Fock states with b† ordered as final species.
            for xs in positions:
                st=tuple(3*a+x for a,x in zip(I,xs));st1,s1=apply_fermion(st,3*l+xs[r],False)
                st2,s2=apply_fermion(st1,27+xs[r],True)
                assert s1*s2==(-1)**r
                assert st2==tuple(3*a+xs[k] for k,a in enumerate(I) if k!=r)+(27+xs[r],)
            columns.append((j,z,(-1)**r,dest))
        oldmap.append(columns)
    def loss(v,l):
        out=np.zeros((N,36),complex)
        for j,z,sgn,dest in oldmap[l]:
            out[dest,z]+=sgn*v[:,j]
        return np.sqrt(3)*out
    err=0.;loss_norm=0.;dec=1.;maxsplit=0.
    for tau in (.2,.8,1.4):
        mid=expm_multiply(-1j*tau*H3,initial.ravel()).reshape(N,84)
        m=mid.reshape(27,n,84)
        split=sum(sq(m[i]) for i,xs in enumerate(positions) if len(set(xs))!=1);maxsplit=max(maxsplit,split)
        for l in range(9):
            v=loss(mid,l);loss_norm=max(loss_norm,abs(sq(v)-1))
            moved=expm_multiply(-1j*(T-tau)*H2,v.ravel()).reshape(N,36)
            expected=loss(actual,l)
            err=max(err,mx(expected-moved))
            decoded=(moved@D).reshape(N,9,4)
            dec=min(dec,fid(decoded[:,l,:],ideal))
    check(err);check(loss_norm)
    m=ideal.reshape(27,n,4)
    colocated=[sq(m[pi[(x,x,x)]]) for x in range(3)]
    # Reciprocal magnetic backaction conditioned on successful bound transfer.
    final=m[pi[(2,2,2)]];p2=sq(final)
    w0=float(np.vdot(psi,W@psi).real);w2=float(np.vdot(final,W@final).real/p2)
    return dict(M=M,J=J,t=t,physical_dims=[H3.shape[0],H2.shape[0]],car_hop_checks=car,
                permutation_checks=len(permuted),physical_no_loss_residual=res,loss_checks=27,
                loss_intertwining_residual=err,loss_norm_residual=loss_norm,worst_decoded_fidelity=dec,
                max_split_probability_at_loss=maxsplit,final_bound_position_probabilities=colocated,
                final_split_probability=1-sum(colocated),neutral_wilson=w0,conditional_bound_target_wilson=w2)
# Pure two-site bound-cluster control, identical elementary hopping; exact ED of all
# 2^N spatial configurations. Attraction -J per colocated pair.
def strong_binding():
    ans=[]
    for n in (2,3,4,5):
        pos=list(it.product(range(2),repeat=n));ix={x:i for i,x in enumerate(pos)};D=2**n
        H0=np.diag([-sum(x==y for x,y in it.combinations(xs,2)) for xs in pos]);T=np.zeros((D,D))
        for i,xs in enumerate(pos):
            for j in range(n):
                ys=list(xs);ys[j]^=1;T[ix[tuple(ys)],i]=-1
        # coefficient N! / product_{k=1}^{N-1} k(N-k) = N/(N-1)!.
        expected=2*n/math.factorial(n-1)
        for h in (.08,.04,.02):
            ev=np.linalg.eigvalsh(H0+h*T);gap=ev[1]-ev[0]
            ratio=gap/(h**n*expected)
            assert abs(ratio-1)<.045
            ans.append(dict(N=n,h=h,gap=float(gap),expected_coefficient=expected,ratio=float(ratio)))
    return ans
if __name__=='__main__':
    import math
    result=dict(bound_ladder_control=strong_binding(),quantum_triangle=run())
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',json.dumps(result['quantum_triangle'],indent=2))
