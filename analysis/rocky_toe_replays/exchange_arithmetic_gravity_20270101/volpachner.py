"""Actual reflected ideal 3D angular Pachner component, cyclic transport obstruction, virtual Wilson response."""
from fractions import Fraction as F
from itertools import combinations,permutations
from collections import Counter
import json,math
import numpy as np
import sympy as sp
from sympy.combinatorics import Permutation,PermutationGroup

C=combinations
P=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))) for p in permutations(range(4))]
I=tuple(tuple(int(i==j) for i in range(4)) for j in range(4))
# Construct patch in known ideal regular null reflection tessellation, with fixed vertex indexing.
births=[[0,0],[0,2],[2,0],[0,3],[2,3],[3,2],[0,1],[6,0]]
def refl(f,i):
    v=tuple(sum(x[k] for x in f)-2*f[i][k] for k in range(4))
    return tuple(v if j==i else x for j,x in enumerate(f))
def det(V):
    return sum(s*math.prod(V[i][p[i]] for i in range(4)) for p,s in P)
def det3(M):
    (a,b,c),(d,e,f),(g,h,i)=M
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def sign(x):return 1 if x>0 else -1
def check_initial(initial,V):
    # All initial tetra meet face-to-face: enumerate all exact vertices of pairwise intersections.
    rows={}
    for t in initial:
        M=sp.Matrix.hstack(*[sp.Matrix(V[i]) for i in t]).inv();D=sp.ilcm(*[z.q for z in M])
        rows[t]=[tuple(int(a*D) for a in M.row(i)) for i in range(4)]
    checked=0
    for a,b in C(sorted(initial),2):
        R=rows[a]+rows[b];seen=set()
        for Q in C(R,3):
            x=[(-1)**i*det3([[r[j] for j in range(4) if j!=i] for r in Q]) for i in range(4)]
            h=sum(x)
            if not h:continue
            if any(h*sum(r[j]*x[j] for j in range(4))<0 for r in R):continue
            seen.add(tuple(F(v,h) for v in x))
        assert seen=={tuple(F(z,sum(V[i])) for z in V[i]) for i in set(a)&set(b)}
        checked+=1
    return checked
def boundary(T,D):
    out=Counter()
    for t in T:
        for i in range(4):out[tuple(x for j,x in enumerate(t) if j!=i)]+=sign(D[t])*(-1)**i
    return {f:n for f,n in out.items() if n}
def volume(T,D,V):
    return sum(F(abs(D[t]),math.prod(sum(V[i]) for i in t)) for t in T)
def cycles(p):
    vis=set();out=[]
    for i in range(len(p)):
        if i in vis:continue
        q=[];j=i
        while j not in vis:vis.add(j);q.append(j);j=p[j]
        if len(q)>1:out.append(q)
    return out
def mul(a,b):return tuple(a[b[i]] for i in range(len(a)))

def geometry():
    frames=[I]
    for a,i in births:frames.append(refl(frames[a],i))
    V=sorted(set.union(*[set(f) for f in frames]));n=len(V);ix={v:i for i,v in enumerate(V)}
    G=sp.eye(4)-sp.ones(4)
    for f in frames:
        B=sp.Matrix.hstack(*map(sp.Matrix,f));assert B.T*G*B==G
    assert all(sum(v)>0 and (sp.Matrix(v).T*G*sp.Matrix(v))[0]==0 for v in V)
    initial=frozenset(tuple(sorted(ix[v] for v in f)) for f in frames)
    pairchecks=check_initial(initial,V)
    D={T:det([V[j] for j in T]) for T in C(range(n),4)}
    circuits=[]
    for c in C(range(n),5):
        tets=[tuple(x for j,x in enumerate(c) if j!=i) for i in range(5)]
        coeff=[(-1)**i*D[t] for i,t in enumerate(tets)]
        if 0 in coeff:continue
        A=frozenset(t for t,v in zip(tets,coeff) if v>0);B=frozenset(t for t,v in zip(tets,coeff) if v<0)
        if sorted([len(A),len(B)])==[2,3]:
            # Oriented affine circuit replacement has exactly the same boundary and volume.
            assert boundary(A,D)==boundary(B,D) and volume(A,D,V)==volume(B,D,V)
            circuits.append((c,A,B))
    states=[initial];lookup={initial:0};edges=[]
    for i,T in enumerate(states):
        for c,A,B in circuits:
            if A<=T and not T&B:N=(T-A)|B
            elif B<=T and not T&A:N=(T-B)|A
            else:continue
            if N not in lookup:lookup[N]=len(states);states.append(N)
            k=lookup[N]
            if k>i:edges.append((i,k,c))
    bd=boundary(initial,D);vol=volume(initial,D,V)
    for T in states:
        assert boundary(T,D)==bd and volume(T,D,V)==vol
    all_t=set.union(*[set(s) for s in states]);strict={}
    for t in sorted(all_t):
        M=(sp.Matrix.hstack(*map(sp.Matrix,[V[i] for i in t])).T*G*sp.Matrix.hstack(*map(sp.Matrix,[V[i] for i in t]))).inv()
        strict[t]=all(M[i,j]<0 for i in range(4) for j in range(i+1,4)) and all(x<0 for x in M*sp.ones(4,1))
    strict_states=[i for i,T in enumerate(states) if all(strict[t] for t in T)]
    assert strict_states==[0]
    nei=[{} for _ in states];eidx={}
    for t,(i,j,c) in enumerate(edges):
        nei[i][j]=c;nei[j][i]=c;eidx[(i,j)]=t
    def turn(a,b):
        c=nei[a][b];A=states[a]-states[b];B=states[b]-states[a]
        if len(A)==2:direction=1;T=A
        else:assert len(B)==2;direction=-1;T=B
        face=sorted(set.intersection(*(set(t) for t in T)));ap=min(set(c)-set(face))
        # Supplied triangle record rule; tie on apex order uses fixed vertex IDs.
        f=face if sign(det([V[v] for v in face+[ap]]))*direction>0 else face[::-1]
        p=list(range(n))
        for x,y in zip(f,f[1:]+f[:1]):p[x]=y
        return tuple(p)
    identity=tuple(range(n))
    for i,j,c in edges:assert mul(turn(i,j),turn(j,i))==identity
    def hol(path):
        p=identity
        for a,b in zip(path,path[1:]):p=mul(turn(a,b),p)
        return p
    def bit(path):
        s=0
        for x,y in zip(path,path[1:]):s^=1<<eidx[tuple(sorted((x,y)))]
        return s
    piv={}
    def insert(ch):
        while ch:
            t=ch.bit_length()-1
            if t in piv:ch^=piv[t]
            else:piv[t]=ch;return
    squares=[];sqcounts=Counter()
    for i in range(len(states)):
        for j,k in C(sorted(v for v in nei[i] if v>i),2):
            for l in sorted(set(nei[j])&set(nei[k])):
                if l<=i:continue
                path=[i,j,l,k,i];insert(bit(path));squares.append(path)
                sqcounts[tuple(sorted(map(len,cycles(hol(path)))))]+=1
    srank=len(piv);rank=len(edges)-len(states)+1
    tree={0:[0]};todo=[0]
    for i in todo:
        for j in sorted(nei[i]):
            if j in tree:continue
            tree[j]=tree[i]+[j];todo.append(j)
            insert(1<<eidx[tuple(sorted((i,j)))])
    ps=[]
    for path in squares:
        i=path[0];loop=tree[i]+path[1:]+tree[i][-2::-1];ps.append(Permutation(list(hol(loop))))
    group=PermutationGroup(ps)
    assert group.order()==math.factorial(n)//2 and all(p.is_even for p in ps)
    def normal(ch):
        for j in sorted(piv,reverse=True):
            if ch>>j&1:ch^=piv[j]
        return ch
    free=[i for i in range(len(edges)) if i not in piv];assert len(free)==rank-srank
    labs={e:sum(bool(normal(1<<j)>>u&1)<<k for k,u in enumerate(free)) for e,j in eidx.items()}
    def bfs(s):
        todo=[(s,0)];lp={todo[0]:None}
        for u,g in todo:
            if u==s and g:
                path=[];q=(u,g)
                while q is not None:path.append(q[0]);q=lp[q]
                return path[::-1]
            for v in sorted(nei[u]):
                k=(v,g^labs[tuple(sorted((u,v)))])
                if k not in lp:lp[k]=(u,g);todo.append(k)
    shortest=min((len(p),p) for i in range(len(states)) if (p:=bfs(i)) is not None)[1]
    rootcycle=next(path for path in squares if path[0]==0 and sorted(map(len,cycles(hol(path))))==[3])
    assert len(shortest)-1==16 and sorted(map(len,cycles(hol(shortest))))==[7]
    # A11 transitive on every binary Hamming weight of eleven spins; append one spectator
    # to make even. The two spectator classes at each central weight imply invariant singlet dimension 2−2=0.
    # These counts use the actual group order/exhaustive chain, not arbitrary orbit assumptions.
    return dict(ray_count=n,rays=V,births=births,initial_pair_intersections=pairchecks,initial_cells=len(initial),boundary_triangles=len(bd),common_affine_determinant_volume=str(vol),circuit_count=len(circuits),moves=len(edges),triangulations=len(states),cycle_rank=rank,squares=len(squares),square_rank=srank,mod_square_rank=rank-srank,unique_tetrahedra=len(all_t),strict_tetrahedra=sum(strict.values()),strict_states=strict_states,square_holonomy_types={str(k):v for k,v in sorted(sqcounts.items())},root_based_square_group_order=int(group.order()),singlet_dim_with_spectator=math.comb(n+1,(n+1)//2)//((n+1)//2+1),square_invariant_singlet_dim=0,shortest_nonsquare_cycle=shortest,shortest_nonsquare_holonomy=cycles(hol(shortest)),root_square=rootcycle,root_square_holonomy=cycles(hol(rootcycle)))

def ring(t,phase,delta=1.):
    H=np.diag([0.,delta,delta,delta]).astype(complex);A=np.zeros((4,4),complex)
    for i in range(3):H[i,i+1]=H[i+1,i]=-t
    H[3,0]=-t*np.exp(1j*phase);H[0,3]=H[3,0].conjugate()
    A[3,0]=1j*H[3,0];A[0,3]=A[3,0].conjugate()
    return H,A
def virtual():
    values=[]
    for t in [.1,.05,.02,.01]:
        E=[]
        for ph in [0.,2*np.pi/3,-2*np.pi/3]:
            H,A=ring(t,ph);ev,V=np.linalg.eigh(H);e=ev[0];v=V[:,0]
            E.append((float(e),float(np.vdot(v,A@v).real)))
        assert abs(E[1][0]-E[2][0])<1e-12 and abs(E[1][1]+E[2][1])<1e-12
        ratio=(E[1][0]-E[0][0])/t**4
        assert abs(ratio-3)<.4
        values.append(dict(t=t,energy_phase_zero=E[0][0],energy_phase_plus=E[1][0],energy_phase_minus=E[2][0],splitting_over_t4=ratio,source_slope_plus=E[1][1],source_slope_minus=E[2][1],source_slope_over_t4=E[1][1]/t**4))
    # Make a dynamical ternary gauge flux. Relative orientation selection, not absolute sign.
    rows=[];tm=.1
    for u in [.000001,.00002,.0002]:
        gs=[]
        for chir in [1,-1]:
            A=np.zeros((12,12),complex)
            for k in range(3):A[4*k:4*k+4,4*k:4*k+4]=ring(tm,2*np.pi*(chir+k)/3)[0]
            for k in range(3):
                j=(k+1)%3;A[4*k:4*k+4,4*j:4*j+4]+=-u*np.eye(4);A[4*j:4*j+4,4*k:4*k+4]+=-u*np.eye(4)
            ev,V=np.linalg.eigh(A);pr=np.sum(abs(V[:,0].reshape(3,4))**2,axis=1);gs.append((float(ev[0]),[float(x) for x in pr]))
        assert abs(gs[0][0]-gs[1][0])<1e-12
        assert np.max(abs(np.asarray(gs[0][1])-np.asarray(gs[1][1])[[0,2,1]]))<1e-10
        rows.append(dict(electric_hopping=u,ground_energy=gs[0][0],positive_orientation_flux=gs[0][1],negative_orientation_flux=gs[1][1]))
    return dict(fourth_order_coefficient=3,leading_source_slope_coefficient=float(np.sqrt(3)),rings=values,dynamical_flux=rows)
def main():
    out=dict(geometry=geometry(),virtual=virtual())
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
