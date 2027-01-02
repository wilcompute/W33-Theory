"""Rational Whitney energy-current versus actual geometric shift flux test."""
from fractions import Fraction as F
from pathlib import Path
import itertools as it,json,math,collections
import numpy as np
import sympy as s

def cross(a,b):return s.Matrix(a).cross(s.Matrix(b))
def dot(a,b):return s.Matrix(a).dot(s.Matrix(b))
def sub(a,b):return s.Matrix(a)-s.Matrix(b)
def flatten(A):return s.Matrix(A.rows*A.cols,1,list(A))
def rank(A):return A.to_DM().rank()
def data(v,t,vertex=None):
    p=[s.Matrix(v[i]) for i in t];a,b,c=[p[i]-p[0] for i in (1,2,3)];det=a.dot(b.cross(c));assert det
    g=[b.cross(c)/det,c.cross(a)/det,a.cross(b)/det];g=[-sum(g,s.zeros(3,1))]+g;vol=abs(det)/6
    ee=list(it.combinations(range(4),2));m=s.zeros(6);k=s.zeros(6)
    for a,(i,j) in enumerate(ee):
        for b,(u,w) in enumerate(ee):
            def q(z,l):
                if vertex is None:return vol*(1+int(z==l))/20
                return vol*math.prod(math.factorial(n)for n in collections.Counter([z,l,vertex]).values())/120
            m[a,b]=q(i,u)*g[j].dot(g[w])-q(i,w)*g[j].dot(g[u])-q(j,u)*g[i].dot(g[w])+q(j,w)*g[i].dot(g[u])
            k[a,b]=4*vol*g[i].cross(g[j]).dot(g[u].cross(g[w]))/(1 if vertex is None else 4)
    return [(t[i],t[j]) for i,j in ee],m,k,g

def case(v,T,tag):
    v=[s.Matrix(x)for x in v];T=[tuple(sorted(t))for t in T]
    E=sorted({e for t in T for e in it.combinations(t,2)})
    faces=sorted({f for t in T for f in it.combinations(t,3)})
    V=len(v);ne=len(E);nf=len(faces)
    M=s.zeros(ne);K=s.zeros(ne);local=[]
    for t in T:
        ed,m,k,g=data(v,t); ids=[E.index(e)for e in ed];mc=s.zeros(ne);kc=s.zeros(ne)
        for i,a in enumerate(ids):
            for j,b in enumerate(ids):mc[a,b]=m[i,j];kc[a,b]=k[i,j]
        M+=mc;K+=kc;local.append((mc,kc))
    G=s.Matrix([[int(b==q)-int(a==q)for q in range(1,V)]for a,b in E]);I=s.eye(ne)
    P=I-G*(G.T*M*G).inv()*G.T*M
    # Choose independent quotient basis via exact pivot columns of physical projector.
    idx=P.rref()[1];B=P[:,list(idx)];N=B.cols
    m=B.T*M*B;mi=m.inv();k=B.T*K*B; assert m.det() and k.det()
    # Cochain -> physical coordinates, invariant under addition of any gradient.
    Q=mi*B.T*M; assert Q*B==s.eye(N) and Q*G==s.zeros(N,G.cols)
    D=s.zeros(nf,ne)
    for i,(a,b,c) in enumerate(faces):
        for e,sign in [((a,b),1),((b,c),1),((a,c),-1)]:D[i,E.index(e)]=sign
    assert D*G==s.zeros(nf,G.cols);assert rank(D*B)==N
    # Exact coarse constant curl 2u e_i, edge integral of u cross x.
    R=s.Matrix([[s.eye(3)[:,i].cross((v[a]+v[b])/2).dot(v[b]-v[a])for i in range(3)]for a,b in E]);Rr=Q*R
    area=s.Matrix([list((v[b]-v[a]).cross(v[c]-v[a]))for a,b,c in faces]);assert D*R==area
    zero=[s.zeros(3,1)for a in range(V)]
    def vel(a,i):
        x=[z.copy() for z in zero];x[a][i]=1;return x
    def area_change(vdot):
        return s.Matrix([list((vdot[b]-vdot[a]).cross(v[c]-v[a])+(v[b]-v[a]).cross(vdot[c]-vdot[a]))for a,b,c in faces])
    # Actual shifts of the physical face flux of each constant B probe. No interpolation convention needed.
    S=s.Matrix.hstack(*[flatten(area_change(vel(a,i)))for a in range(V)for i in range(3)])
    S_fixed=S[:,12:];rs=rank(S);assert rs==3*V-3
    # For every local energy bracket {H_i,H_j}, its q action is T_j K_i - T_i K_j (sign fixes orientation only).
    Ts=[mi*B.T*mc*B*mi for mc,kc in local];Ks=[B.T*kc*B for mc,kc in local]
    shifts=[Ts[j]*Ks[i]-Ts[i]*Ks[j]for i,j in it.combinations(range(len(T)),2)]
    currents=s.Matrix.hstack(*[flatten(D*B*A*Rr)for A in shifts]) if shifts else s.zeros(3*nf,0)
    cr=rank(currents);aug=rank(S.row_join(currents));aug_fixed=rank(S_fixed.row_join(currents))
    null=S.T.to_DM().nullspace().to_Matrix(); res=null*currents
    fails=[i for i in range(currents.cols)if any(res[:,i])]
    # Every column of S is a valid cochain variation given by edge integration of i_v dA modulo gradient.
    # Exact independent check: row matrix u -> (curl A = 2u).i_v dA integrated along edge.
    for a in range(V):
        for i in range(3):
            w=vel(a,i)
            edge=s.Matrix([[2*s.eye(3)[:,j].dot(((w[b]+w[c])/2).cross(v[c]-v[b]))for j in range(3)]for b,c in E])
            assert flatten(D*edge)==S[:,3*a+i]
    # finite actual displacement derivative algebra: faces change exact quadratic in displacement.
    u=[s.Matrix([s.Rational((i+1)*(j+1),31)for j in range(3)])for i in range(V)]
    eps=s.Rational(1,37);vp=[x+eps*y for x,y in zip(v,u)];vm=[x-eps*y for x,y in zip(v,u)]
    def areas(vv):return s.Matrix([list((vv[b]-vv[a]).cross(vv[c]-vv[a]))for a,b,c in faces])
    assert (areas(vp)-areas(vm))/(2*eps)==area_change(u)
    # Witness rational left null functional for first failure, normalize to small primitive integer when possible.
    cert=None
    if fails:
        for wrow in range(null.rows):
            w=null[wrow,:].T
            witness=w.dot(currents[:,fails[0]])
            if witness:
                den=s.ilcm(*[x.q for x in w]);wi=w*den;g=s.igcd(*list(wi));wi=wi/g
                val=wi.dot(currents[:,fails[0]]);assert val and wi.T*S==s.zeros(1,S.cols)
                cert=dict(pair=list(it.combinations(range(len(T)),2))[fails[0]],covector=[str(x)for x in wi],nonzero_pairing=str(val));break
    # Correlated one scalar lapse per vertex, linearly interpolated; exact triple barycentric mass.
    mv=[s.zeros(ne)for _ in range(V)];kv=[s.zeros(ne)for _ in range(V)]
    for t in T:
        for iv,a in enumerate(t):
            ed,mc,kc,g=data(v,t,iv);ids=[E.index(e)for e in ed]
            for i,e in enumerate(ids):
                for j,f in enumerate(ids):mv[a][e,f]+=mc[i,j];kv[a][e,f]+=kc[i,j]
    assert sum(mv,s.zeros(ne))==M and sum(kv,s.zeros(ne))==K
    tv=[mi*B.T*mc*B*mi for mc in mv];kv=[B.T*kc*B for kc in kv]
    vpairs=list(it.combinations(range(V),2));vcur=s.Matrix.hstack(*[flatten(D*B*(tv[j]*kv[i]-tv[i]*kv[j])*Rr)for i,j in vpairs])
    vres=null*vcur;vfails=[i for i in range(vcur.cols)if any(vres[:,i])]
    interior=[k for k,(i,j)in enumerate(vpairs)if i>=4 and j>=4]
    vint=[vpairs[i]for i in interior if i in vfails]
    row=dict(tag=tag,vertices=V,tetrahedra=len(T),edges=ne,faces=nf,physical_q=N,geometry_shift_rank=rs,boundary_fixed_shift_rank=rank(S_fixed),current_rank=cr,joined_rank=aug,boundary_fixed_joined_rank=aug_fixed,pair_count=len(shifts),pairs_not_representable_by_any_vertex_velocity=len(fails),witness=cert,vertex_lapse_pair_count=len(vpairs),vertex_lapse_pairs_not_representable=len(vfails),vertex_lapse_joined_rank=rank(S.row_join(vcur)),interior_lapse_pairs=[list(vpairs[i])for i in interior],interior_lapse_failures=vint)
    print(row,flush=True);return row

def main():
    z=s.Rational(0);o=s.Rational(1);base=[[z,z,z],[o,z,z],[z,o,z],[z,z,o]]
    T=[tuple(i for i in range(5)if i!=j)for j in range(4)]
    rows=[]
    for p,tag in [([s.Rational(1,4)]*3,'centroid'),([s.Rational(1,10),s.Rational(1,5),s.Rational(3,10)],'offcenter'),([s.Rational(1,7),s.Rational(2,7),s.Rational(3,7)],'asymmetric')]: rows.append(case(base+[p],T,tag))
    v=base+[[s.Rational(1,10),s.Rational(1,5),s.Rational(3,10)]];t=T[0];w=[s.Rational(x,11)for x in (1,2,3,5)];v.append([sum(a*v[j][i]for a,j in zip(w,t))for i in range(3)])
    rows.append(case(v,T[1:]+[tuple(sorted(tuple(a for a in t if a!=b)+(5,)))for b in t],'two nested insertions'))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Exact rational Whitney local energy-current shifts tested against actual geometric vertex velocities on constant-curl probes, independent of interpolation. No theorem for field-dependent shifts or arbitrary nonlinear gravity.',cases=rows),indent=2)+'\n')
if __name__=='__main__':main()
