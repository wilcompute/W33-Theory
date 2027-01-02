"""Full deck-block moment normalization of a joint apolar quartic and cubic plane.
Run python full_balance.py. Inputs frozen from preceding research packet.
No fit to observed masses; moment balancing is an algebraic comparator only.
"""
import json, math, itertools
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.linalg import expm, block_diag
DIR=Path(__file__).resolve().parent
D=6
GROUPS=((0,3),(1,4),(2,5))
def bas():
    out=[]
    # Orthogonal trace-free diagonal generators.
    for k in range(1,D):
        b=np.zeros((D,D),complex)
        b[np.arange(k),np.arange(k)]=1/math.sqrt(k*(k+1))
        b[k,k]=-k/math.sqrt(k*(k+1));out.append(b)
    for i,j in GROUPS:
        b=np.zeros((D,D),complex);b[i,j]=b[j,i]=1/math.sqrt(2);out.append(b)
        b=b*1j;b[j,i]*=-1;out.append(b)
    return np.array(out)
B=bas()
assert len(B)==11 and np.max(abs(np.einsum('aij,bji->ab',B,B)-np.eye(11)))<1e-14
def vals(rows):return {tuple(m):float(Fraction(c)) if isinstance(c,str) else float(c) for m,c in rows}
def cnt(I):return tuple(I.count(i)for i in range(D))
def sympoly(P,n,apolar):
    return np.array([P.get(cnt(I),0)/(1 if apolar else math.factorial(n)/math.prod(math.factorial(k)for k in cnt(I)))for I in itertools.product(range(D),repeat=n)],complex).reshape((D,)*n)
def act(t,g,derivative=False):
    # g applied to each tensor slot (or Lie derivative with a sum of slots).
    z=np.zeros_like(t) if derivative else t
    for k in range(t.ndim):
        u=np.moveaxis(np.tensordot(g,t if derivative else z,axes=(1,k)),0,k)
        z=z+u if derivative else u
    return z
def move(Q,C,g):
    v=act(Q,g);h=np.linalg.inv(g).T
    w=np.array([act(c,h)for c in C])
    return v,w
def obj(Q,C):
    A=C.reshape(2,-1)
    return np.log(np.vdot(Q,Q).real)+np.linalg.slogdet(A.conj()@A.T)[1]
def stats(Q,C):
    q=Q/np.linalg.norm(Q)
    # Row orthonormal basis of plane, irrespective of its generators.
    _,_,v=np.linalg.svd(C.reshape(2,-1),full_matrices=False)
    c=v.reshape(C.shape)
    # d log norm^2 = 2 E[A]; Hessian = 4 Var[A].
    # For wedge of two orthonormal vectors, Var is norm squared of
    # infinitesimal plane motion perpendicular to plane.
    dQ=[];dC=[];grad=[]
    for X in B:
        a=act(q,X,True);b=np.array([act(z,-X.T,True)for z in c]).reshape(2,-1)
        x=np.vdot(q,a);y=np.trace(b@v.conj().T)
        dQ.append((a-x*q).ravel());dC.append((b-(b@v.conj().T)@v).ravel())
        grad.append(2*(x+y).real)
    a=np.array(dQ);b=np.array(dC)
    return np.array(grad),4*(a@a.conj().T+b@b.conj().T).real
def opt(Q,C):
    g=np.eye(D,dtype=complex);f0=obj(Q,C)
    for it in range(100):
        f=obj(Q,C);v,h=stats(Q,C)
        if np.linalg.norm(v)<1e-10:break
        d=np.linalg.solve(h+1e-12*np.eye(len(B)),v)
        alpha=min(1.,1./max(np.linalg.norm(d),1e-30))
        while True:
            u=expm(-alpha*np.einsum('i,ijk->jk',d,B));q,c=move(Q,C,u)
            if obj(q,c)<=f-1e-4*alpha*(d@v)+1e-14:break
            alpha*=.5
            if alpha<2**-30:raise RuntimeError('line search stalled')
        Q,C=q,c;g=u@g
    v,h=stats(Q,C)
    assert np.linalg.norm(v)<1e-8 and min(np.linalg.eigvalsh(h))>1e-5
    return g,float(np.linalg.norm(v)),float(min(np.linalg.eigvalsh(h))),float(f0-obj(Q,C)),it
def induced2(g,mon):
    # B2 row = expansion of products of g rows.
    ix={m:i for i,m in enumerate(mon)}
    n=len(mon)
    A=np.zeros((n,n),complex)
    for a,m in enumerate(mon):
        i,j=[i for i,k in enumerate(m)for _ in range(k)]
        for k,l in itertools.product(range(D),repeat=2):
            z=tuple(int(t==k)+int(t==l)for t in range(D))
            if z in ix:A[a,ix[z]]+=g[i,k]*g[j,l]
            else:assert abs(g[i,k]*g[j,l])<1e-12
    return A
def polygram(g,mon):
    A=induced2(g,mon)
    M=np.diag([math.prod(math.factorial(k)for k in m)/2 for m in mon])
    Ai=np.linalg.inv(A)
    return Ai@M@Ai.conj().T
def orth(R,K):
    # dual orthonormal quotient basis (relations as rows).
    L=np.linalg.cholesky(K)
    _,s,v=np.linalg.svd(R@L,full_matrices=True)
    r=sum(s>1e-9*s[0])if len(s)else 0
    return v[r:]@np.linalg.inv(L)
def up(s,tr,g):
    a=[tuple(m)for m in s['A']['2']['mons']]
    b=[tuple(m)for m in s['A']['1']['mons']]
    Y=np.array([[tr.get(tuple(x+y for x,y in zip(m,n)),0)for n in b]for m in a])
    U=orth(np.array(s['A']['2']['R']),polygram(g,a))
    V=orth(np.array(s['A']['1']['R']),polygram(g,b))
    S=np.linalg.svd(U@Y@V.T,compute_uv=False)
    return S/S[0]
def run():
    rows=[];checks=[]
    seeds=json.loads((DIR/'input_seeds.json').read_text())
    for z in json.loads((DIR/'input_joint.json').read_text()):
        t=vals(z['F']);P=[vals(p)for p in z['p']]
        Q=sympoly(t,4,True);C=np.array([sympoly(p,3,False)for p in P])
        g,res,hess,decr,it=opt(Q,C)
        K=g.conj().T@g
        row=dict(seed=z['seed'],gradient_norm=res,minimum_full_Hessian=hess,objective_decrease=decr,iterations=it,metric_condition_number=float(np.linalg.cond(K)))
        row['max_off_diagonal_metric']=float(np.max(abs(K-np.diag(np.diag(K)))));row['metric']=K.real.tolist()
        # Test finite directional difference for derivative and Hessian at initial data.
        x=np.arange(11)-4; x=x/np.linalg.norm(x)
        X=np.einsum('i,ijk->jk',x,B)
        v,H=stats(Q,C);e=1e-4
        fm=obj(*move(Q,C,expm(-e*X)));fp=obj(*move(Q,C,expm(e*X)));f=obj(Q,C)
        dg=abs((fp-fm)/(2*e)-x@v);dh=abs((fp+fm-2*f)/e**2-x@H@x)
        assert dg<1e-6 and dh<1e-5
        checks.append([float(dg),float(dh)])
        # Arbitrary complex block changing the input coordinate chart.
        A=np.eye(6,dtype=complex)
        A[0,3]=.3+.2j;A[1,4]=-.4j;A[2,5]=-.6+.1j
        Q1,C1=move(Q,C,A);g1,_,_,_,_=opt(Q1,C1)
        row['coordinate_covariance_residual']=float(np.linalg.norm(A.conj().T@g1.conj().T@g1@A-K)/np.linalg.norm(K))
        assert row['coordinate_covariance_residual']<1e-7
        M=np.array([[2,1],[3,5]],complex)
        C1=(M@C.reshape(2,-1)).reshape(C.shape)
        g2,_,_,_,_=opt(Q,C1)
        row['plane_basis_covariance_residual']=float(np.linalg.norm(g2.conj().T@g2-K)/np.linalg.norm(K))
        assert row['plane_basis_covariance_residual']<1e-7
        if isinstance(z['seed'],int):
            s=seeds[z['seed']]
            r=up(s,t,g);row['charm_ratio']=float(r[1]);row['up_ratio']=float(r[2]);row['flat_charm_ratio']=float(up(s,t,np.eye(6))[1])
            # Also transport the complete quotient pairing, relations and kinetic
            # metric under a genuinely complex coordinate map, not just K itself.
            a=[tuple(m)for m in s['A']['2']['mons']];b=[tuple(m)for m in s['A']['1']['mons']]
            Y=np.array([[t.get(tuple(x+y for x,y in zip(m,n)),0)for n in b]for m in a])
            U,V=induced2(A,a),induced2(A,b)
            R1=np.array(s['A']['2']['R']);R2=np.array(s['A']['1']['R'])
            K1=U@polygram(g,a)@U.conj().T;K2=V@polygram(g,b)@V.conj().T
            Y1=U@Y@V.T
            z1=orth(R1@np.linalg.inv(U),K1);z2=orth(R2@np.linalg.inv(V),K2)
            ss=np.linalg.svd(z1@Y1@z2.T,compute_uv=False);ss/=ss[0]
            row['complete_complex_quotient_covariance_error']=float(np.max(abs(ss-r)))
            assert row['complete_complex_quotient_covariance_error']<1e-8
        rows.append(row)
    return dict(rows=rows,maximum_gradient_fd_residual=max(r[0]for r in checks),maximum_Hessian_fd_residual=max(r[1]for r in checks),scope='Joint full deck-block Hermitian moment normalization; numerical stationary points and positive Hessian; not a physical CY/HYM metric.')
if __name__=='__main__': print(json.dumps(run(),indent=2))
