import json
from fractions import Fraction as Q
from itertools import combinations
from collections import defaultdict, Counter
import math
import numpy as np
import sympy as sp

Dxy={0:(0,0),1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
def w0(i,j):
    return tuple(map(Q,(*Dxy[(j-i)%7],(j//7-i//7+1)%3-1)))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,c):return tuple(c*x for x in a)
def det(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def coordinates(w,tet):
    return [w(tet[0],x) for x in tet]
def determinant(w,tet):
    _,a,b,c=coordinates(w,tet)
    return abs(det(a,b,c))
def bary(pos,q):
    p,a,b,c=pos; A,B,C,Y=[sub(x,p) for x in (a,b,c,q)]
    d=det(A,B,C)
    v=[det(Y,B,C)/d,det(A,Y,C)/d,det(A,B,Y)/d]
    return (1-sum(v),*v)

class Mesh:
    def __init__(self):
        self.faces=defaultdict(set);self.edges=Counter();self.cells=set();self.U=21
        faces={tuple(sorted((i,(i+1)%7,(i+j)%7))) for i in range(7) for j in (3,5)}
        assert len(faces)==14
        for l in range(3):
            for f in sorted(faces):
                lo=[7*l+i for i in f]; hi=[7*((l+1)%3)+i for i in f]
                for j in range(3): self.edit(lo[:j+1]+hi[j:],1)
        self.D={e:w0(*e) for e in self.edges}
        self.check()
    def w(self,i,j):
        if i==j:return (Q(0),)*3
        return self.D[i,j] if i<j else mul(self.D[j,i],-1)
    def put(self,i,j,d):
        k=tuple(sorted((i,j)));v=d if i<j else mul(d,-1)
        if k in self.D: assert self.D[k]==v
        self.D[k]=v
    def edit(self,tet,s):
        tet=tuple(sorted(tet));assert len(set(tet))==4
        if s==1:assert tet not in self.cells;self.cells.add(tet)
        else:self.cells.remove(tet)
        for f in combinations(tet,3):
            if s==1:self.faces[f].add(tet)
            else:
                self.faces[f].remove(tet)
                if not self.faces[f]:del self.faces[f]
        for e in combinations(tet,2):
            self.edges[e]+=s
            if not self.edges[e]:del self.edges[e]
    def check(self,full=True):
        assert all(len(v)==2 for v in self.faces.values())
        assert len(self.edges)==self.U+len(self.cells)
        assert set(self.D)==set(self.edges)
        if full:
            for i,j,k in self.faces:assert add(self.w(i,j),self.w(j,k))==self.w(i,k)
    def adjacent(self,tet):
        pos=coordinates(self.w,tet)
        T=tuple(sorted(tet))
        out=[]
        for i in range(4):
            f=tuple(sorted(tet[:i]+tet[i+1:]))
            n=next(iter(self.faces[f]-{T}))
            y=next(iter(set(n)-set(f)))
            q=add(pos[tet.index(f[0])],self.w(f[0],y))
            assert all(sub(q,pos[tet.index(v)])==self.w(v,y) for v in f)
            l=bary(pos,q);assert l[i]<0
            out.append((f,n,y,q,l))
        assert len({e[2] for e in out})==4
        return pos,out
    def period(self):
        cyc=[[0,1,2,3,4,5,6,0],[0,2,1,0],[0,7,14,0]]
        return [[int(x) for x in sumvec(self.w(i,j) for i,j in zip(c,c[1:]))] for c in cyc]
    def volume(self):return sum(determinant(self.w,t) for t in self.cells)/6

def sumvec(v):
    a=(Q(0),)*3
    for b in v:a=add(a,b)
    return a

def admissible(A,l,i):
    # Strictly positive barycentric coordinates on intersection with face.
    return A[i]>0 and l[i]<0 and all((-l[i])*A[j]+A[i]*l[j]>0 for j in range(4) if j!=i)
def feasible_seed(L,I):
    # At the unit-volume seed, each opposite lambda_i is -1 and every
    # other negative coordinate is also -1. Constraints alpha_j>alpha_i
    # are exactly strict arcs. Topological order produces a rational witness.
    e=[(i,j) for i in I for j in range(4) if i!=j and L[i][j]<0]
    assert all(L[i][j]==L[i][i]==-1 for i,j in e)
    rem=set(range(4));order=[]
    while rem:
        z=next((z for z in sorted(rem) if all(j!=z or i not in rem for i,j in e)),None)
        if z is None:return None
        order.append(z);rem.remove(z)
    A=[Q(0)]*4
    for i,z in enumerate(order):A[z]=Q(i+1,10)
    assert all(admissible(A,L[i],i) for i in I)
    return A

def seed_test(m):
    census=Counter();centroid=Counter();constraints=Counter()
    seed=None
    for t in sorted(m.cells):
        pos,adj=m.adjacent(t)
        assert determinant(m.w,t)==1
        L=[x[-1] for x in adj]
        for i,l in enumerate(L):
            constraints[str(tuple(map(int,l)))]+=1
            assert l[i]==-1
        for omit in range(4):
            allowed=[i for i in range(4) if i!=omit]
            if seed is None and all(L[i][omit]>=0 and all(L[i][j]>=0 for j in range(4) if j!=i) for i in allowed):
                seed=(t[omit],*tuple(t[j] for j in allowed))
            for k in (2,3):
                for I in combinations(allowed,k):
                    a=feasible_seed(L,I);assert a is not None;census[k]+=1
                    if not all(admissible([Q(1,4)]*4,L[i],i) for i in I):centroid[k]+=1
    assert seed is not None
    return {'all_seed_two_face_choices':census[2], 'all_seed_three_face_choices':census[3],
            'centroid_failure_two_face_choices':centroid[2],'centroid_failure_three_face_choices':centroid[3],
            'opposite_barycentric_census':dict(sorted(constraints.items())),'selected_seed':list(seed)},seed

def good(c,L):
    # All three prospective neighbors admit a point radially between A
    # and c. Their A-coordinate is nonnegative, and negative i coordinate
    # is uniquely smallest after dividing by c_j on base BCD.
    return all(L[i][0]>=0 and L[i][i]<0 and
               all(L[i][j]*c[i-1] > L[i][i]*c[j-1] for j in (1,2,3) if j!=i)
               for i in (1,2,3))

def grow(m,tet,c,k):
    pos,adj=m.adjacent(tet);L=[z[-1] for z in adj]
    assert good(c,L)
    A=(Q(1,2),*(z/2 for z in c));assert sum(A)==1
    X=sumvec(mul(p,a) for a,p in zip(A,pos))
    I=list(range(1,k+1));assert all(admissible(A,L[i],i) for i in I)
    x=m.U;m.U+=1
    for i in range(4):m.put(tet[i],x,sub(X,pos[i]))
    # First 1->4 exact flat subdivision.
    old=determinant(m.w,tet)
    T=tuple(sorted(tet));m.edit(T,-1)
    children=[]
    for i,(f,n,y,q,l) in enumerate(adj):
        child=(*f,x);m.edit(child,1);children.append(child)
    assert sum(determinant(m.w,a) for a in children)==old
    assert all(determinant(m.w,a)>0 for a in children)
    # Each bipyramid flip replaces two nonoverlapping tetra by three;
    # the strict convexity condition was certified above.
    for i in I:
        f,n,y,q,l=adj[i];assert tuple(sorted((y,x))) not in m.edges
        m.put(y,x,sub(X,q))
        before=determinant(m.w,(*f,x))+determinant(m.w,n)
        m.edit((*f,x),-1);m.edit(n,-1)
        new=[(*e,x,y) for e in combinations(f,2)]
        for a in new:m.edit(a,1)
        dopo=[determinant(m.w,a) for a in new]
        assert all(d>0 for d in dopo) and sum(dopo)==before
    m.check(False)
    newt=(x,*tet[1:]);assert determinant(m.w,newt)==old/2
    _,newadj=m.adjacent(newt);L2=[z[-1] for z in newadj]
    if k==3:
        assert good(c,L2)
        return newt,c,0
    # The skipped base slot is 3. The old A replacement now has tied
    # ratios; make slot 3 slightly smaller, all other strict inequalities
    # persist for a sufficiently small rational perturbation.
    eps=Q(1,2);tries=0
    while True:
        cc=[*c[:2],c[2]*(1-eps)]
        cc=tuple(z/sum(cc) for z in cc)
        if good(cc,L2):return newt,cc,tries+1
        eps/=2;tries+=1
        assert tries<10000


# Strict pentagram scheduler. B is the subset of blocked slots; the chosen
# retained slot toggles, with at most two blocked slots after the move.
def eligible(B):
    return [(i,tuple(j for j in range(4) if j!=i and j not in B), B^{i}) for i in range(4) if len(B^{i})<=2]

def feasible(L,I):
    # Strict positive ratio constraints alpha_j > (-l_j/-l_i) alpha_i.
    # Exact cycle-product criterion; enlarge by 1+epsilon, then take the
    # maximal path-product from an auxiliary source connected to every slot.
    e={(i,j):L[i][j]/L[i][i] for i in I for j in range(4) if i!=j and L[i][j]<0}
    from itertools import permutations
    prods=[]
    for n in (2,3,4):
        for cyc in permutations(range(4),n):
            if cyc[0]!=min(cyc):continue
            edges=list(zip(cyc,cyc[1:]+cyc[:1]))
            if all(k in e for k in edges):prods.append((math.prod(e[k] for k in edges),n))
    if any(p>=1 for p,n in prods):return None
    eps=Q(1,2)
    while any(p*(1+eps)**n>=1 for p,n in prods):eps/=2
    a=[Q(1)]*4
    for _ in range(3):
        b=a[:]
        for (i,j),r in e.items():b[j]=max(b[j],r*(1+eps)*a[i])
        a=b
    a=[z/sum(a) for z in a]
    assert all(admissible(a,L[i],i) for i in I)
    return tuple(a)

def branch(m,tet,i,I):
    pos,adj=m.adjacent(tet);L=[z[-1] for z in adj]
    A=feasible(L,I)
    if A is None:return None
    X=sumvec(mul(p,a) for a,p in zip(A,pos));x=m.U;m.U+=1
    for j in range(4):m.put(tet[j],x,sub(X,pos[j]))
    m.edit(tet,-1);old=determinant(m.w,tet)
    for f,n,y,q,l in adj:m.edit((*f,x),1)
    assert sum(determinant(m.w,(*a[0],x)) for a in adj)==old
    for j in I:
        f,n,y,q,l=adj[j];m.put(y,x,sub(X,q))
        before=determinant(m.w,(*f,x))+determinant(m.w,n)
        m.edit((*f,x),-1);m.edit(n,-1)
        new=[(*e,x,y) for e in combinations(f,2)]
        for a in new:m.edit(a,1)
        ds=[determinant(m.w,a) for a in new]
        assert min(ds)>0 and sum(ds)==before
    m.check(False)
    return tuple(x if j==i else t for j,t in enumerate(tet))

def marked_geometry():
    import copy
    seed=Mesh();_,t=seed_test(seed)
    layer=[(seed,t,set(),0)]
    rows=[]
    for depth in range(1,6):
        new=[];bad=0
        for m,t,B,N in layer:
            for i,I,C in eligible(B):
                mm=copy.deepcopy(m);tt=branch(mm,t,i,I)
                if tt is None:bad+=1;continue
                new.append((mm,tt,C,N+1+len(I)))
        rows.append({'depth':depth,'valid':len(new),'failed_extensions':bad,'ticks_min':min(v[3] for v in new),'ticks_max':max(v[3] for v in new)})
        # Avoid excessive memory by continuing breadth-first only to five.
        layer=new
    for m,t,B,N in layer:
        assert m.volume()==21 and m.period()==[[7,0,0],[-2,1,0],[0,0,3]]
    return rows

def signed4(p):
    # Coordinates (t,x,y,z), signed determinant by expansion along time.
    A=[sub(x,p[0]) for x in p[1:]]
    return sum((-1)**i*A[i][0]*det(*(A[j][1:] for j in range(4) if j!=i)) for i in range(4))
def flux(p):
    # A=t dx wedge dy wedge dz; exact 3-face integral, lattice units.
    return sum(x[0] for x in p)/4*det(*(sub(x,p[0])[1:] for x in p[1:]))/6

def slab(m,lower,upper):
    """Actual tetrahedron prism split into four oriented 4-simplices."""
    v=Q(0);checks=0
    for tet in sorted(m.cells):
        pos=coordinates(m.w,tet);bot=[(lower[i],*x) for i,x in zip(tet,pos)];top=[(upper[i],*x) for i,x in zip(tet,pos)]
        for j in range(4):
            p=bot[:j+1]+top[j:]
            d=signed4(p);assert d!=0
            bd=sum((-1)**i*flux(p[:i]+p[i+1:]) for i in range(5))
            assert bd==d/24
            v+=abs(d)/24;checks+=1
    boundary=sum((sum(upper[i]-lower[i] for i in tet)/4)*determinant(m.w,tet)/6 for tet in m.cells)
    assert v==boundary
    return v,checks

def volume_clock():
    m=Mesh();_,t=seed_test(m);c=(Q(1,3),)*3;out=[];n=0
    for b in range(17):
        if b in (0,1,4,8,16):
            low=[Q(0)]*m.U;mid=[Q(1,4)+Q((i*17)%19,40) for i in range(m.U)];high=[Q(1)]*m.U
            a,j=slab(m,low,high);v1,k=slab(m,low,mid);v2,l=slab(m,mid,high)
            assert a==v1+v2==21
            out.append(dict(block=b,ticks=n,tetra=len(m.cells),fourvolume=str(a),tilted_slabs=[str(v1),str(v2)],stokes_checks=j+k+l))
        if b<16:
            k=3 if b%3==0 else 2;t,c,_=grow(m,t,c,k);n+=k+1
    return out

def homogeneous_clock():
    # Coordinate spatial torus volume 1, Planck convention 8 pi G=1.
    # u=a^3, H constraint -p_a^2/(12a)+p_phi^2/(2a^3)+Lambda*a^3=0.
    a,p_a,p,lam=sp.symbols('a p_a p lam',positive=True)
    H=-p_a**2/(12*a)+p**2/(2*a**3)+lam*a**3
    # H_V=H0/u; Lambda=-H_V on constraint; Hamiltonian gauge N=1/u.
    Hv=sp.expand(H/a**3-lam)
    assert sp.diff(Hv,p_a)==-p_a/(6*a**4)
    assert sp.diff(Hv,p)==p/a**6
    from scipy.integrate import solve_ivp
    data=[]
    for L in (0.,.02,.3):
        for pp in (.25,1.,2.):
            u0=1.5;A=3*L;B=1.5*pp**2;y0=math.sqrt(A*u0*u0+B)
            times=np.linspace(0,2,33)
            def flow(V,z):
                a,pa,phi=z
                return [-pa/(6*a**4),-pa*pa/(3*a**5)+3*pp*pp/a**7,pp/a**6]
            a0=u0**(1/3);pa0=-math.sqrt(6*pp*pp/a0**2+12*L*a0**4)
            z=solve_ivp(flow,(0,2),(a0,pa0,0),rtol=1e-11,atol=1e-12,t_eval=times).y
            u=z[0]**3;exact=np.sqrt(u0*u0+2*y0*times+A*times**2)
            energy=-z[1]**2/(12*z[0]**4)+pp*pp/(2*z[0]**6)
            err=float(max(abs(u-exact)));ce=float(max(abs(energy+L)));assert err<1e-8 and ce<1e-8
            data.append(dict(Lambda=L,p_phi=pp,volume_error=err,energy_residual=ce,final_u=float(u[-1])))
    return data

def marked_poisson():
    from scipy.linalg import expm
    from scipy.stats import poisson
    from fractions import Fraction
    # Mark law from 0a8874: six short prefixes (cost 6), four long (8).
    ps=[Q(1,8)]*6+[Q(1,16)]*4
    assert sum(ps)==1
    mean=sum(p*c for p,c in zip(ps,[6]*6+[8]*4));bits=sum(p*c for p,c in zip(ps,[3]*6+[4]*4))
    second=sum(p*c*c for p,c in zip(ps,[6]*6+[8]*4))
    # Conditional on physical volume v in units with density rho=1, N~Pois(v).
    # Every mark records branch identity. The averaged qubit phase update is
    # a compound Poisson channel, offdiag multiplier exp(v(e^iθ-1)).
    theta=.41;parts=[.19,.31,.50,2.2];v=sum(parts)
    full=np.exp(v*(np.exp(1j*theta)-1))
    split=np.prod([np.exp(w*(np.exp(1j*theta)-1)) for w in parts])
    from math import comb
    # distribution under subdivision, comparing total event-count probabilities
    arr=np.array([1.]);K=50
    for w in parts:arr=np.convolve(arr,poisson.pmf(np.arange(K),w))
    pr=float(max(abs(arr[:K]-poisson.pmf(np.arange(K),v))));assert pr<1e-14
    # For a distinct update at each spacelike cell A,B, independent local maps
    # commute on disjoint registers; same-site noncommutative controls don't.
    X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);I=np.eye(2)
    A=np.kron(expm(1j*.3*X),I);B=np.kron(I,expm(1j*.8*Z))
    comm=float(np.linalg.norm(A@B-B@A));noncomm=float(np.linalg.norm(expm(1j*.3*X)@expm(1j*.8*Z)-expm(1j*.8*Z)@expm(1j*.3*X)))
    assert comm<1e-14 and noncomm>.1
    # Same normalized record capacity does not fix event intensity; the mark
    # entropy excludes time-of-point and event-number information.
    return dict(mark_mean_ticks=str(mean),conditional_mark_bits=str(bits),mark_second_moment=str(second),expected_total_ticks_per_fourvolume=str(mean),variance_total_ticks_per_fourvolume=str(second),poisson_subdivision_residual=pr,phase_channel_subdivision_residual=float(abs(full-split)),offdiagonal_retention=float(abs(full)),disjoint_unitary_commutator=comm,overlapping_unitary_commutator=noncomm)

if __name__=='__main__':
    print(json.dumps(dict(geometry=marked_geometry(),four_volume=volume_clock(),homogeneous_reduced=homogeneous_clock(),marked_process=marked_poisson()),indent=2,sort_keys=True))
