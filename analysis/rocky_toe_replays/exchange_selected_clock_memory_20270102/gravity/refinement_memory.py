"""Exact finite-field certificates and positive reduced memory for nested Whitney refinement."""
from fractions import Fraction as F
from pathlib import Path
import itertools as it, json, math
import numpy as np
from scipy.linalg import eigh, solve, cholesky, solve_triangular

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def scale(a,b): return [x*b for x in a]
def tetdata(v,t):
    # exact signed determinant, barycentric gradients, and ordered edge matrices
    p=[v[i] for i in t]
    a,b,c=[sub(p[i],p[0]) for i in (1,2,3)]
    det=dot(a,cross(b,c)); assert det
    g=[scale(cross(b,c),1/det),scale(cross(c,a),1/det),scale(cross(a,b),1/det)]
    g=[[-sum(x) for x in zip(*g)]]+g
    vol=abs(det)/6
    E=list(it.combinations(range(4),2))
    M=[];K=[]
    for i,j in E:
        mr=[];kr=[]
        for k,l in E:
            def q(u,w):return vol*(1+int(u==w))/20
            mr.append(q(i,k)*dot(g[j],g[l])-q(i,l)*dot(g[j],g[k])-q(j,k)*dot(g[i],g[l])+q(j,l)*dot(g[i],g[k]))
            kr.append(4*vol*dot(cross(g[i],g[j]),cross(g[k],g[l])))
        M.append(mr);K.append(kr)
    return [tuple(sorted([t[i],t[j]])) for i,j in E],M,K

def invmod(a,P):
    n=len(a)
    m=np.hstack((np.array(a,dtype=np.int64)%P,np.eye(n,dtype=np.int64)))
    for j in range(n):
        piv=next((i for i in range(j,n) if m[i,j]),None)
        if piv is None: raise ValueError('singular at prime')
        m[[j,piv]]=m[[piv,j]]
        m[j]=(m[j]*pow(int(m[j,j]),-1,P))%P
        w=m[:,j].copy();w[j]=0;m=(m-w[:,None]*m[j])%P
    return m[:,n:]
def rankmod(a,P):
    m=np.array(a,dtype=np.int64)%P;k=0
    for j in range(m.shape[1]):
        piv=next((i for i in range(k,len(m)) if m[i,j]),None)
        if piv is None:continue
        m[[k,piv]]=m[[piv,k]]
        m[k]=(m[k]*pow(int(m[k,j]),-1,P))%P
        w=m[:,j].copy();w[k]=0;m=(m-w[:,None]*m[k])%P
        k+=1
        if k==len(m):break
    return k

def mod(x,P):
    f=F(x);return (f.numerator*pow(f.denominator,-1,P))%P

def meshdata(v,T,parents):
    E=sorted({e for t in T for e in it.combinations(t,2)})
    n=len(E); mc=np.zeros((n,n));kc=np.zeros((n,n))
    prim=10007
    M=np.zeros((n,n),np.int64);K=M.copy()
    for t in T:
        ed,m,k=tetdata(v,tuple(sorted(t)))
        ids=[E.index(e) for e in ed]
        mc[np.ix_(ids,ids)]+=np.array(m,float);kc[np.ix_(ids,ids)]+=np.array(k,float)
        M[np.ix_(ids,ids)]+=[[mod(x,prim) for x in row]for row in m]
        K[np.ix_(ids,ids)]+=[[mod(x,prim) for x in row]for row in k]
    c=[F(1,4)]*3
    R=[[dot(cross([int(i==j)for i in range(3)],sub(scale([x+y for x,y in zip(v[a],v[b])],F(1,2)),c)),sub(v[b],v[a])) for j in range(3)]for a,b in E]
    G=np.array([[int(b==q)-int(a==q)for q in range(1,len(v))]for a,b in E],np.int64)
    aux=[i for i,e in enumerate(E) if e[1]>=4 and e not in parents]
    assert len(aux)==3*(len(v)-4)
    B=np.eye(n,dtype=np.int64)[:,aux]
    return M%prim,K%prim,np.array([[mod(x,prim)for x in row]for row in R],np.int64),G,B,prim,mc,kc,np.array(R,float)

def blocks_mod(M,K,R,G,B,P):
    # Rotation cochains represent exactly the three original physical coarse fields.
    def mm(*xs):
        a=xs[0]
        for x in xs[1:]:a=(a@x)%P
        return a
    assert not mm(G.T,M,R).any() and not mm(K,G).any()
    assert not mm(R.T,K,B).any()
    m=mm(R.T,M,R); k=mm(R.T,K,R)
    A=mm(B.T,K,B);C=mm(R.T,M,B)
    GG=mm(G.T,M,G);BG=mm(B.T,M,G)
    D=(mm(B.T,M,B)-mm(BG,invmod(GG,P),BG.T))%P
    assert rankmod(A,P)==len(A)==rankmod(D,P)
    # Reachability rank using A^-1 D (self-adjoint under the A metric).
    Ai=invmod(A,P);L=mm(Ai,D);X=mm(Ai,C.T);Q=X
    ranks=[]
    for j in range(len(A)):
        rk=rankmod(Q,P);ranks.append(rk)
        if rk==len(A):break
        X=mm(L,X);Q=np.hstack((Q,X))
    # Full rank over a prime proves full rank over the rationals, not just tolerance-based rank.
    return m,k,A,C,D,ranks

def schur(M,n,ids):
    keep=[i for i in range(len(M)) if i not in ids]
    return M[np.ix_(keep,keep)]-M[np.ix_(keep,ids)]@solve(M[np.ix_(ids,ids)],M[np.ix_(ids,keep)],assume_a='sym')

def floating(M,K,R,G,B,depth):
    assert np.max(np.abs(G.T@M@R))<1e-8
    m=R.T@M@R;k=R.T@K@R;A=B.T@K@B;C=R.T@M@B
    BP=B-G@solve(G.T@M@G,G.T@M@B,assume_a='pos')
    D=BP.T@M@BP
    MM=np.block([[m,C],[C.T,D]]);KK=np.block([[k,np.zeros_like(C)],[np.zeros_like(C.T),A]])
    assert np.all(eigh(MM,eigvals_only=True)>0)
    L=cholesky(A,lower=True)
    S=solve_triangular(L,D,lower=True);S=solve_triangular(L,S.T,lower=True).T
    Z=solve_triangular(L,C.T,lower=True)
    ev,U=eigh(S); mu=ev[-1]
    assert ev[0]>0
    residue_weights=np.sum((Z.T@U)**2,axis=0)/ev
    # Exact Schur has F(lambda)=Z^T(I-lambda S)^-1 Z.
    lam=0.7/mu
    E=KK-lam*MM
    full=schur(E,3,list(range(3,len(E))))
    parts=E.copy()
    # sequential eliminate newest triples of auxiliaries in a different order
    while len(parts)>3:parts=schur(parts,3,list(range(len(parts)-3,len(parts))))
    assert np.linalg.norm(full-parts)<1e-6*max(1,np.linalg.norm(full))
    # passive Galerkin approximations in the A metric from Krylov powers
    cert=[]
    for sign in [-1,1]:
        for zfrac in [.1,.7]:
            z=sign*zfrac/mu;H=np.eye(len(S))-z*S
            f=Z.T@solve(H,Z,assume_a='pos')
            Q=Z.copy();prev=np.zeros_like(f);X=Z.copy()
            for ell in range(1,min(5,depth*2)+1):
                Uq,sv,_=np.linalg.svd(Q,full_matrices=False); V=Uq[:,sv>1e-10*max(sv)]
                fp=Z.T@V@solve(V.T@H@V,V.T@Z,assume_a='pos')
                rho=zfrac/(1+zfrac) if sign<0 else zfrac
                norm=max(1,np.linalg.norm(f));err=f-fp
                eigerr=eigh(err,eigvals_only=True)
                assert min(eigerr)>-1e-8*norm
                assert min(eigh(fp-prev,eigvals_only=True))>-1e-8*norm
                assert max(eigh(err-rho**(2*ell)*f,eigvals_only=True))<1e-8*norm
                cert.append(dict(sign=sign,frequency_fraction=zfrac,steps=ell,aux_dim=V.shape[1],relative_error=float(np.linalg.norm(err)/np.linalg.norm(f)),rho_bound=float(rho**(2*ell))))
                prev=fp;X=S@X/mu;Q=np.hstack((Q,X))
    return dict(poles=sorted((1/ev).tolist()),total_residue_weight=float(sum(residue_weights)),min_nonzero_residue=float(min(residue_weights)),sequential_schur_error=float(np.linalg.norm(full-parts)),reduction=cert)


def cube_memory():
    # Exact analytic continuum control: a rotation projected onto the
    # divergence-free natural-Maxwell modes retains infinitely many poles.
    import sympy as sy
    x=sy.symbols('x',real=True)
    # Independent integral checks, including even-parity zero controls.
    rows=[]
    for k in range(1,13):
        s=sy.integrate(sy.sin(k*sy.pi*x),(x,0,1))
        c=sy.integrate((x-sy.Rational(1,2))*sy.cos(k*sy.pi*x),(x,0,1))
        assert sy.simplify(s-(1-(-1)**k)/(k*sy.pi))==0
        assert sy.simplify(c-(((-1)**k)-1)/(k*k*sy.pi**2))==0
        rows.append(dict(k=k,sine=str(s),linear_cosine=str(c)))
    examples=[]
    for n,m in [(1,1),(1,3),(1,5),(1,9),(1,101),(3,9),(2,3)]:
        overlap=sy.simplify(2/(sy.sqrt(n*n+m*m))*
            (m*(1-(-1)**n)*(1-(-1)**m)/(n*m*m*sy.pi**3)+
             n*(1-(-1)**n)*(1-(-1)**m)/(m*n*n*sy.pi**3)))
        expected=(16/(sy.pi**3*n*m*sy.sqrt(n*n+m*m)))if n%2 and m%2 else 0
        assert sy.simplify(overlap-expected)==0
        examples.append(dict(n=n,m=m,pole_over_pi2=n*n+m*m,residue_times_pi6=str(sy.simplify(overlap**2*sy.pi**6))))
    return dict(integrals=rows,examples=examples,scope='Continuum unit cube natural curl boundary condition and Gauss transverse projection. Infinite distinct positive residues for n=1, m odd, no assertion of spectral convergence of the skinny nested tetra meshes.')

def main():
    # Fixed outer tetrahedron, unchanged six boundary edges. Refine successive
    # cells selected deterministically from the current list; strictly interior
    # rational barycentric weights chosen without optimizing transfer ranks.
    v=[[F(0),F(0),F(0)],[F(1),F(0),F(0)],[F(0),F(1),F(0)],[F(0),F(0),F(1)]]
    T=[(0,1,2,3)];parents=set();out=[];m0=k0=None
    for ii in range(1,19):
        # choose cyclic current cell; alternate weights
        j=(7*ii+ii*ii)%len(T);t=T.pop(j)
        weights=[F(x,11) for x in (1,2,3,5)] if ii%2 else [F(x,13) for x in (2,3,3,5)]
        v.append([sum(w*v[a][b] for w,a in zip(weights,t))for b in range(3)]);n=len(v)-1
        parents.add((min(t),n));T.extend(tuple(sorted(tuple(a for a in t if a!=b)+(n,)))for b in t)
        M,K,R,G,B,P,mf,kf,rf=meshdata(v,T,parents)
        m,k,A,C,D,ranks=blocks_mod(M,K,R,G,B,P)
        if m0 is None:m0,k0=m,k
        assert np.array_equal(m,m0) and np.array_equal(k,k0)
        assert ranks[-1]==3*ii,(ii,ranks)
        row=dict(depth=ii,physical_coarse=3,physical_aux=3*ii,prime=P,krylov_rank_growth=ranks,minimum_real_time_auxiliary_state=6*ii,coarse_mass_mod_p=m.tolist(),coarse_stiffness_mod_p=k.tolist())
        if ii in (1,2,4,6,8,12):row['floating']=floating(mf,kf,rf,G,B,ii)
        out.append(row);print(ii,ranks,flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='flat source-free Gauss quotient, fixed boundary, supplied Whitney Hodge; exact modular full rank witnesses and passive finite-frequency model reduction, not nonlinear gravity',cases=out,cube=cube_memory()),indent=2)+'\n')
if __name__=='__main__':main()
