"""Scoped TOE controls: run with numpy, scipy. No external data."""
import itertools as it
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.linalg import eigh

rng = np.random.default_rng(141226)
def adj(A):
    return np.linalg.det(A)*np.linalg.inv(A)

def fun(A, f):
    l, u = eigh(A)
    return (u*f(l))@u.T

def mean(A, B, t):
    R = fun(A, np.sqrt)
    S = np.linalg.inv(R)
    return R@fun(S@B@S, lambda x: x**t)@R

def geom():
    err = []
    for _ in range(100):
        X,Y = rng.normal(size=(2,3,3))
        A,B = X@X.T+np.eye(3),Y@Y.T+np.eye(3)
        t = rng.random()
        err.append(float(np.max(np.abs(adj(mean(A,B,t))-mean(adj(A),adj(B),t)))))
    assert max(err)<1e-8
    return {"trials":len(err),"max_abs_error":max(err)}

def laminate():
    def avg(xs): return sum(xs,F(0))/len(xs)
    def tensors(layers):
        a,b,c = zip(*layers)
        u,v,w = avg([1/F(x) for x in a]),avg([1/F(x) for x in b]),avg(c)
        rho = avg([1/F(x*y*z) for x,y,z in layers])
        P = (w/v,w/u,1/(u*v))
        S = (u/rho,v/rho,1/(w*rho))
        assert all(s/p==u*v/(w*rho) for s,p in zip(S,P))
        return P,S
    examples = []
    for layers in [[(1,1,1),(1,1,4)],[(1,1,1),(2,3,1)],[(1,1,1),(2,1,1)]]:
        P,S=tensors(layers)
        examples.append({"layers":layers,"photon_Q":list(map(str,P)),"scalar_Q":list(map(str,S))})
    for _ in range(100):
        tensors(rng.integers(1,10,size=(4,3)).tolist())
    # Exact two-layer transfer trace for c=1,4, a=b=1; period=1.
    bloch=[]
    for omega in [.1,.03,.01,.003]:
        K=2*np.arcsin(1.25*np.sin(omega/2))
        bloch.append([omega,float(omega/K)])
    assert abs(bloch[-1][1]-.8)<1e-6
    return {"rational_trials":103,"examples":examples,"scalar_bloch_velocity":bloch}

def ancilla():
    U=np.diag([1,1,-1,-1]); I=np.eye(4); X=np.array([[0,1],[1,0]]); Z=np.diag([1,-1])
    errors=[]; scaling=[]
    for _ in range(30):
        R=rng.normal(size=(4,4)); R=(R+R.T)/2
        E=(R+U@R@U)/2; O=(R-U@R@U)/2
        E/=max(1,np.linalg.norm(E,2)); O/=max(1,np.linalg.norm(O,2))
        V=np.kron(np.ones((2,1))/np.sqrt(2),I)
        for delta in [4,8,16,32]:
            H=-delta*np.kron(X,I)+np.kron(np.eye(2),E)+np.kron(Z,O)
            W=np.kron(X,U)
            assert np.linalg.norm(H@W-W@H)<1e-12
            l,R=eigh(H); P=R[:,:4]@R[:,:4].T
            B=V.T@P@V; iso=P@V@fun(B,lambda x:x**-.5)
            eff=iso.T@H@iso+delta*I
            errors.append(float(np.linalg.norm(eff@U-U@eff)))
            if delta==32: scaling.append(float(np.linalg.norm(eff-E+O@O/(2*delta),2)))
            assert l[4]>l[3] and np.linalg.norm(iso.T@iso-I)<1e-10
    assert max(errors)<1e-10 and max(scaling)<.002
    return {"trials":len(errors),"max_symmetry_error":max(errors),"max_SW_error_delta32":max(scaling)}

def rank(A,p):
    A=np.array(A,dtype=np.int64).copy()%p
    k=0
    for j in range(A.shape[1]):
        nz=np.flatnonzero(A[k:,j])
        if not len(nz): continue
        i=k+nz[0]; A[[k,i]]=A[[i,k]]
        A[k]=A[k]*pow(int(A[k,j]),-1,p)%p
        rows=np.arange(len(A))!=k
        A[rows]=(A[rows]-A[rows,j,None]*A[k])%p
        k+=1
        if k==len(A): break
    return k

def symp(n):
    J=np.zeros((2*n,2*n),dtype=np.int64)
    for i in range(0,2*n,2): J[i,i+1]=1; J[i+1,i]=-1
    return J

def modular(p,n):
    d=2*n; J=symp(n); N=p**(d+1)
    V=np.array(list(it.product(range(p),repeat=d)),dtype=np.int64)
    # columns: v, central character a, covector l, ordinary central flux z,
    # twist t, quantum dimension D.
    labels=[]
    for v in V:
        non=bool(np.any(v))
        if not non:
            for l in V:
                for z in range(p): labels.append((v,0,l,z,0,1))
        else:
            pivot=np.flatnonzero(v@J%p)[0]
            for l in V[V[:,pivot]==0]: labels.append((v,0,l,0,int(l@v%p),p))
        for a in range(1,p):
            for t in range(p):
                labels.append((v,a,np.zeros(d,dtype=int),0 if non else t*pow(a,-1,p)%p,t,p**n))
    v=np.array([x[0] for x in labels]); a=np.array([x[1] for x in labels])
    l=np.array([x[2] for x in labels]); z=np.array([x[3] for x in labels])
    t=np.array([x[4] for x in labels]); D=np.array([x[5] for x in labels])
    non=np.any(v!=0,axis=1); L=len(a); phase=np.full((L,L),-1,dtype=np.int8)
    for i in range(L):
        vi,ai,li,zi,ti=v[i],int(a[i]),l[i],z[i],t[i]
        # Abelian cocycle: support from two independent radical membership tests.
        def radleft():
            if ai: return np.all((ai*v-a[:,None]*vi)%p==0,axis=1)
            if non[i]: return (a==0)&(v@J@vi%p==0)
            return np.ones(L,dtype=bool)
        left=radleft()
        right=np.where(a!=0,np.all((a[:,None]*vi-ai*v)%p==0,axis=1),
                       np.where(non,(ai==0)&(v@J@vi%p==0),True))
        e1=ti*a*pow(ai,-1,p) if ai else v@li+zi*a
        inv=np.array([pow(int(x),-1,p) if x else 0 for x in a])
        e2=np.where(a!=0,t*ai*inv,l@vi+z*ai)
        ab=(-e1-e2)%p
        mask=left&right
        # Ordinary group double: commuting flux, centralizer trace support,
        # and conjugation Fourier sum. Evaluate independently of radical test.
        commute=(v@J@vi%p==0)
        if ai:
            if non[i]:
                j=np.flatnonzero(vi)[0]; s=v[:,j]*pow(int(vi[j]),-1,p)%p
                tr1=np.all((v-s[:,None]*vi)%p==0,axis=1)
                o1=ti*s+ai*z
            else:
                tr1=~non; o1=ai*z
        else:
            tr1=np.ones(L,dtype=bool); o1=v@li
        o2=l@vi+a*zi
        tr2=np.ones(L,dtype=bool)
        for j in np.flatnonzero(a!=0):
            if non[j]:
                k=np.flatnonzero(v[j])[0]
                s=int(vi[k])*pow(int(v[j,k]),-1,p)%p
                tr2[j]=np.all((vi-s*v[j])%p==0)
                o2[j]=t[j]*s+a[j]*zi
            else:
                tr2[j]=not non[i]; o2[j]=a[j]*zi
        fourier=np.all((ai*v-a[:,None]*vi)%p==0,axis=1)
        m2=commute&tr1&tr2&fourier
        # central electric character on the other flux center appears in
        # nonzero central character, not in the linear character.
        assert np.array_equal(mask,m2),(p,n,i)
        assert np.array_equal(ab[mask],(-o1-o2)[mask]%p),(p,n,i)
        phase[i,mask]=ab[mask]
    assert np.array_equal(phase,phase.T)
    assert int(D@D)==N*N
    # Compare flux-evaluation twists: central irreps see a*z; noncentral
    # Schrödinger irreps see t on the selected representative (v,0).
    ordinary_twist=np.where(a!=0,np.where(non,t,a*z%p),(l*v).sum(axis=1)%p)
    assert np.array_equal(t,ordinary_twist)
    # Exact cyclotomic orthogonality on selected rows, and exact Verlinde
    # integrality across every output for selected input pairs.
    rows=np.unique(np.r_[0,rng.integers(L,size=18)])
    orth=0
    for i in rows:
        for j in rows:
            mask=(phase[i]>=0)&(phase[j]>=0)
            counts=np.bincount((phase[i,mask]-phase[j,mask])%p,weights=D[mask]**2,minlength=p).astype(np.int64)
            assert np.all(counts[1:]==counts[1])
            assert D[i]*D[j]*(counts[0]-counts[1])==(N*N if i==j else 0)
            orth+=1
    # ensure representative high-dimensional pairs, both nontrivial and mixed
    high=np.flatnonzero(D==p**n); low=np.flatnonzero(D==1)
    pairs=[(0,int(high[0])),(int(high[0]),int(high[-1])),(int(high[-1]),int(high[-1])),
           (int(rng.choice(high)),int(rng.choice(high))),(int(rng.choice(low)),int(rng.choice(high)))]
    fusion=[]
    for i,j in pairs:
        out=np.zeros(L,dtype=int)
        for k in range(L):
            mask=(phase[i]>=0)&(phase[j]>=0)&(phase[k]>=0)
            counts=np.bincount((phase[i,mask]+phase[j,mask]-phase[k,mask])%p,weights=D[mask]**2,minlength=p).astype(np.int64)
            assert np.all(counts[1:]==counts[1])
            num=int(D[i]*D[j]*D[k]*(counts[0]-counts[1]))
            assert num>=0 and num%(N*N)==0
            out[k]=num//(N*N)
        assert out@D==D[i]*D[j]
        fusion.append({"pair":[i,j],"nonzero":int(np.count_nonzero(out)),"max_multiplicity":int(out.max())})
    return {"p":p,"n":n,"sectors":L,"S_entries":L*L,"T_entries":L,"orthogonality_pairs":orth,
            "fusion_coefficients":len(pairs)*L,"fusion":fusion,"nonzero_S":int(np.count_nonzero(phase>=0))}

def fourform(p,n):
    d=2*n+2
    T=np.zeros((d,d,d,d),dtype=np.int64)
    for k in range(n):
        inds=(0,1,2+2*k,3+2*k)
        for perm in it.permutations(range(4)):
            s=(-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
            T[tuple(inds[i] for i in perm)]=s
    e=np.eye(d,dtype=int); counts=[]
    for h in [np.zeros(d,dtype=int),e[0],e[2]]:
        H=np.einsum('i,ijkl->jkl',h,T)
        hist={}
        for g in it.product(range(p),repeat=d):
            B=np.einsum('i,ijk->jk',g,H)
            r=rank(B,p)
            hist[r]=hist.get(r,0)+1
        counts.append(hist)
    dims=[sum(c*p**(d-r) for r,c in hist.items()) for hist in counts]
    heis=p**(2*n+1)+(p**(2*n)-1)*p**(2*n-1)+(p-1)*p**(2*n+1)
    assert dims==[p**(2*d),p*p*heis,(p**3+(p**3-1)*p)*p**(2*(d-3))]
    mult=[1,(p*p-1)*p**(2*n),p**(2*n)-1]
    return {"p":p,"n":n,"holonomy_multiplicities":mult,"ranks":counts,"reduced_sectors":dims,
            "T3_dimension":sum(x*y for x,y in zip(dims,mult))}

def braids():
    results=[]
    for p in [3,5,7]:
        for r in range(2,6):
            for m in range(r+1,r+5):
                for _ in range(5):
                    vs=[x for x in np.eye(r,dtype=int)]
                    while len(vs)<m-1:
                        v=rng.integers(p,size=r)
                        if np.any(v): vs.append(v)
                    v=-np.sum(vs,axis=0)%p
                    if not np.any(v): continue
                    vs.append(v)
                    pairs=list(it.combinations(range(r),2)); zdim=len(pairs)
                    def wedge(v,w): return np.array([v[i]*w[j]-v[j]*w[i] for i,j in pairs])
                    cols=[]
                    for i,j in it.combinations(range(m),2):
                        b=np.zeros((m,zdim),dtype=int); b[i]=wedge(vs[j],vs[i]); b[j]=-b[i]; cols.append(b.ravel())
                    G=np.array([np.concatenate([wedge(w,v) for v in vs]) for w in np.eye(r,dtype=int)]).T
                    B=np.array(cols).T; R=rank(B,p); Rg=rank(G,p)
                    assert R==(r-1)*m-r*(r-1)//2
                    assert Rg==r and rank(np.column_stack([B,G]),p)==R
                    results.append([p,r,m,R-Rg])
    # Same complete graph K5, free center versus symplectic quotient over F5.
    p=5; r=4; vs=np.vstack([np.eye(r,dtype=int),-np.ones(r,dtype=int)])%p
    J=np.triu(np.ones((r,r),dtype=int),1); J=J-J.T
    assert rank(J,p)==4 and all(vs[i]@J@vs[j]%p for i,j in it.combinations(range(5),2))
    return {"trials":len(results),"same_graph_K5":{"p":5,"symplectic_exponent":0,"free_center_exponent":5},
            "sample":results[:12]}

def main():
    result={"geometric_mean":geom(),"laminate":laminate(),"autonomous_ancilla":ancilla(),
            "modular":[modular(3,1),modular(3,2),modular(5,1)],
            "fourform":[fourform(3,1),fourform(3,2),fourform(5,1)],"free_center_braids":braids()}
    dest=Path(__file__).with_name(Path(__file__).stem+"_results.json")
    dest.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
