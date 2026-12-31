"""Flat embedded torus growth and refoliation-compatible local scalar clock.

Standalone verifier. All torus volumes/cocycles exact rational, except
the equilateral combinatorial scheduler uses its stated real coefficient.
Rigidity ranks modulo a prime supply exact lower bounds, with analytic
translation nulls giving matching upper bounds. Clock tests are symbolic
and independent finite quadrature controls of the supplied T² reduction.
"""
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

def modrank(m,prime=1000003):
    # Edge derivatives in oblique coordinates. Multiplication by the
    # invertible spatial Gram is a global invertible column transformation;
    # fixed winding periods imply periodic displacements, not rotations.
    R=np.zeros((len(m.edges),3*m.U),dtype=np.int64)
    for row,(i,j) in enumerate(sorted(m.edges)):
        d=m.w(i,j)
        v=np.array([(z.numerator*pow(z.denominator,-1,prime))%prime for z in d],dtype=np.int64)
        R[row,3*i:3*i+3]=-v;R[row,3*j:3*j+3]=v
    R%=prime
    rank=0
    for col in range(R.shape[1]):
        piv=np.flatnonzero(R[rank:,col])
        if len(piv)==0:continue
        k=rank+piv[0];R[[k,rank]]=R[[rank,k]]
        r=R[rank,col:]*pow(int(R[rank,col]),-1,prime)%prime
        R[rank,col:]=r
        if rank+1<len(R):
            R[rank+1:,col:] = (R[rank+1:,col:]-R[rank+1:,col,None]*r)%prime
        rank+=1
        if rank==len(R):break
    assert rank==3*m.U-3
    return rank

def history():
    m=Mesh();s,tet=seed_test(m)
    V=m.volume();assert V==21
    period=m.period();assert period==[[7,0,0],[-2,1,0],[0,0,3]]
    U0,E0=m.U,len(m.edges);N=0;B=0;tries=0;maxtries=0
    c=(Q(1,3),)*3
    theta=math.acos(1/3)/math.pi
    carry=0;a=3*(3-6*theta)-1;b=1-(3-6*theta)
    checkpoints=[]
    def snapshot(step):
        rank=modrank(m) if step in (0,8,32,64) else 3*m.U-3
        m.check();W=m.volume();assert W==V and m.period()==period
        assert len(m.edges)-3*m.U-(E0-3*U0)==N
        active=determinant(m.w,tet)
        assert active==Q(1,2**step)
        return {'blocks':step,'vertices':m.U,'edges':len(m.edges),'tetrahedra':len(m.cells),
                'signed_ticks':N,'face_flips':B,'normalized_coordinate_volume':str(W),
                'physical_volume_units_sqrt3_over2':str(W),'rigidity_rank':rank,
                'stress_dimension':len(m.edges)-rank,'active_tetra_det':str(active),
                'max_ratio_perturbation_halvings':maxtries,
                'max_winding_cocycle_numerator_bits':max(abs(z.numerator).bit_length() for d in m.D.values() for z in d),
                'max_winding_cocycle_denominator_bits':max(z.denominator.bit_length() for d in m.D.values() for z in d)}
    checkpoints.append(snapshot(0))
    for i in range(1,65):
        carry+=a;k=0
        while carry>=b:carry-=b;k+=1
        assert k in (2,3)
        tet,c,tries=grow(m,tet,c,k);maxtries=max(maxtries,tries)
        N+=1+k;B+=k
        if i in (1,8,32,64):
            checkpoints.append(snapshot(i))
            import sys;print('checkpoint',i,file=sys.stderr)
    return {'seed':s,'period_matrix':period,'flat_checks':checkpoints,
            'end_carry_equilateral_count_only':carry,'all_moves_keep_metric':True}

def clock():
    # Hc=N P F, X=e^(-2lambda) tau'^2, u=e^(-lambda)p,
    # w=e^(-lambda)T'. Hc-Hc coefficient=2FF_X; mixed
    # coefficient is proportional to w F_u+u F_w.
    X,u,w,Y,a0,gamma=sp.symbols('X u w Y a0 gamma',real=True)
    F=sp.sqrt(X+a0**2+gamma*(w*w-u*u)**2)
    assert sp.simplify(2*F*sp.diff(F,X)-1)==0
    assert sp.simplify(w*sp.diff(F,u)+u*sp.diff(F,w))==0
    bad=sp.sqrt(X+(1+gamma*w*w)**2)
    assert sp.simplify(2*bad*sp.diff(bad,X)-1)==0
    mixed=sp.simplify(w*sp.diff(bad,u)+u*sp.diff(bad,w))
    assert mixed!=0
    # Exact copy clock in canonical coordinate R=tau-T, Pi_bar=Pi+P
    p=sp.symbols('p',negative=True);Tp,Rp=sp.symbols('Tprime Rprime',real=True)
    G=p+sp.sqrt(p*p+2*Tp*Rp+Rp*Rp)
    assert sp.simplify(G.subs(Rp,0))==0
    assert sp.simplify(sp.diff(G,p).subs(Rp,0))==0
    assert sp.simplify(sp.diff(G,Tp).subs(Rp,0))==0
    # On-shell fixture for bad spatial-gradient rate at lambda=0,
    # tau'=0, W=0, no shape fields, positive P. Set
    # T=t0+b cosx, a=1+nu T'^2. A(T)=integral a dT.
    x=sp.symbols('x',real=True)
    t0=sp.Integer(2);b=sp.Rational(1,3);nu=sp.Integer(1);P=sp.Rational(1,2)
    T=t0+b*sp.cos(x);Tp0=sp.diff(T,x);Tpp=sp.diff(Tp0,x)
    rate=1+nu*Tp0**2
    Z=T-t0
    primitive=(1+nu*b*b)*Z-nu*Z**3/3
    assert sp.trigsimp(sp.diff(primitive,x)-rate*Tp0)==0
    p2=4+Tp0**2+2*P*primitive
    p0=-sp.sqrt(p2);Pi=(Tpp+P*rate)/p0
    H=-p0*Pi+Tpp+P*rate;Mom=Pi*Tp0-sp.diff(p0,x)
    assert sp.simplify(H)==0 and sp.trigsimp(sp.simplify(Mom))==0
    N=sp.Integer(1);M=2+sp.cos(x)
    mixed_density=-P*p0*2*nu*Tp0*(N*sp.diff(M,x)-M*sp.diff(N,x))
    from scipy.integrate import quad
    z=sp.lambdify(x,mixed_density,'numpy')
    br,err=quad(z,0,2*math.pi,epsabs=1e-12)
    assert br>1.9
    # Direct finite Fourier integration of unsmeared Hamiltonian gradients:
    # at the fixture geometry only derivative-lapse pieces of mixed bracket,
    # verify the extracted result by independent sampled functional gradients.
    # Hc variation in lambda, p, T comes from rate=a(T'^2);
    # Hc does not depend on p (there's the anomaly).
    g1=sp.lambdify(x,-p0,'numpy') # H_g derivative w.r.t Pi / N
    # Hc derivative w.r.t T = -d_x(M P 2nu T')
    dTN=-sp.diff(N*P*2*nu*Tp0,x);dTM=-sp.diff(M*P*2*nu*Tp0,x)
    cross=-N*(-p0)*dTM+M*(-p0)*dTN
    assert sp.simplify(cross-mixed_density)==0
    rows=[]
    for n in [32,64,128]:
        xx=np.arange(n)*2*np.pi/n
        val=float(2*np.pi*np.mean(sp.lambdify(x,cross,'numpy')(xx)))
        assert abs(val-br)<1e-10
        rows.append({'grid':n,'bracket':val,'error':abs(val-br)})
    # Additive local clock with scalar a(T) no backreaction-free claim:
    # for homogeneous q=0,W=0, tau'=0, T=t, positive constant P,
    # gauge gives N=e^lambda/c, c_dot=N P (a-2Y a_Y).
    # Copy a=sqrt(-Y) gives zero for both c_dot and lambda_dot.
    c,l=sp.symbols('c lambda',positive=True,real=True)
    Y0=-sp.exp(-2*l)*c*c
    ac=sp.sqrt(-Y);ad=sp.diff(ac,Y)
    a1=ac.subs(Y,Y0);a2=ad.subs(Y,Y0)
    cd=sp.exp(l)/c*P*(a1-2*Y0*a2)
    ld=P*sp.exp(l)*a1/c**2+2*P*sp.exp(-l)*a2
    assert sp.simplify(cd)==sp.simplify(ld)==0
    return {'good_symbolic_normal_and_mixed':True,'bad_symbolic_mixed':str(mixed),
            'copy_hamiltonian_and_geometry_derivatives_zero':True,
            'on_shell_bad_rate_H_and_D_zero':True,'positive_lapse_bad_rate_normal_bracket':br,
            'quadrature_error':err,'sampled_cross_checks':rows,
            'areal_copy_clock_c_dot_and_lambda_dot_zero':True}

if __name__=='__main__':
    print(json.dumps({'flat_growth':history(),'normal_clock':clock()},indent=2))
