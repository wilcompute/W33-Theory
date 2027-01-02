"""Exact infinitesimal closure, face compatibility and energy-current frame tests."""
import itertools as it
import json
from pathlib import Path
import sympy as s
from whitney_reference import data,rank,flatten
import numpy as np

def coli(x): return s.Matrix(x)
def case(v,T,tag,with_currents=True,quadratic_check=True):
    v=[coli(x) for x in v]; T=[tuple(sorted(t)) for t in T]
    E=sorted({e for t in T for e in it.combinations(t,2)})
    F=sorted({f for t in T for f in it.combinations(t,3)})
    V=len(v); ne=len(E); nf=len(F); nt=len(T)
    D=s.zeros(nf,ne)
    for i,(a,b,c) in enumerate(F):
        for e,sgn in [((a,b),1),((b,c),1),((a,c),-1)]:D[i,E.index(e)]=sgn
    C=s.zeros(nt,nf)
    for i,t in enumerate(T):
        for j,a in enumerate(t): C[i,F.index(tuple(x for x in t if x!=a))]=(-1)**j
    assert C*D==s.zeros(nt,ne)
    Q_face=D[:,list(D.rref()[1])]; N=Q_face.cols
    assert N==ne-V+1==nf-nt
    R=s.Matrix([list((v[b]-v[a]).cross(v[c]-v[a]))for a,b,c in F])
    assert C*R==s.zeros(nt,3)
    # all closed face-vector perturbations in 3N coordinates
    Q=s.kronecker_product(Q_face,s.eye(3))
    assert rank(Q)==3*N
    # Cell-affine coframe infinitesimal reconstruct on three independent faces, 9 coefficients.
    def coframe_maps():
        maps=[]
        for t in T:
            fs=[F.index(f) for f in it.combinations(t,3)]
            ids=[fs[j] for j in R[fs,:].T.rref()[1]]
            normals=R[ids,:].T
            assert normals.det()!=0
            # For every allowed flux delta, C_c = dA * A^-1
            # derivative cofactor L = tr(C_c)/2 I - C_c^T
            cols=[]
            for j in range(3*N):
                dA=s.Matrix(nf,3,list(Q[:,j]))[ids,:].T
                J=dA*normals.inv()
                L=s.trace(J)*s.eye(3)/2-J.T
                assert (s.trace(L)*s.eye(3)-L.T)*R[fs,:].T==s.Matrix(nf,3,list(Q[:,j]))[fs,:].T
                cols.append(flatten(L))
            maps.append(s.Matrix.hstack(*cols))
        return maps
    maps=coframe_maps()
    local_normals=[]
    for t in T:
        fs=[F.index(f) for f in it.combinations(t,3)]; ids=[fs[j] for j in R[fs,:].T.rref()[1]]; local_normals.append((ids,R[ids,:].T.inv()))
    # exact geometric vertex deformation response columns
    Scols=[]
    for i in range(V):
        for j in range(3):
            vel=[s.zeros(3,1)for _ in v];vel[i][j]=1
            d=s.Matrix([list((vel[b]-vel[a]).cross(v[c]-v[a])+(v[b]-v[a]).cross(vel[c]-vel[a]))for a,b,c in F])
            Scols.append(flatten(d))
    S=s.Matrix.hstack(*Scols)
    assert rank(S)==3*V-3
    assert rank(Q.row_join(S))==3*N
    qi=(Q.T*Q).inv()*Q.T
    Sm=qi*S
    # each internal face jump is a traceless 2x2 matrix on tangent plane
    jump_blocks=[]; shear_blocks=[]; twist_blocks=[]; normal_checks=0; face_labels=[]
    for i,j in it.combinations(range(nt),2):
        f=tuple(sorted(set(T[i])&set(T[j])))
        if len(f)!=3: continue
        a,b,c=f; U=s.Matrix.hstack(v[b]-v[a],v[c]-v[a]); g=U.T*U
        inv=g.inv()*U.T
        columns=[]; shears=[]; twists=[]
        for k in range(3*N):
            dL=s.Matrix(3,3,list(maps[i][:,k]-maps[j][:,k]))
            W=inv*dL*U
            assert U*W==dL*U and s.trace(W)==0
            normal_checks+=1
            columns.append(flatten(W))
            h=g*W+W.T*g
            assert s.trace(g.inv()*h)==0
            shears.append(s.Matrix([h[0,0],h[0,1],h[1,1]]))
            twists.append(s.Matrix([(g*W-W.T*g)[0,1]]))
        jump_blocks.append(s.Matrix.hstack(*columns));shear_blocks.append(s.Matrix.hstack(*shears));twist_blocks.append(s.Matrix.hstack(*twists));face_labels.append(f)
    jumps=s.Matrix.vstack(*jump_blocks) if jump_blocks else s.zeros(0,3*N)
    shears=s.Matrix.vstack(*shear_blocks) if shear_blocks else s.zeros(0,3*N)
    twists=s.Matrix.vstack(*twist_blocks) if twist_blocks else s.zeros(0,3*N)
    defect=3*N-(3*V-3)
    assert jumps*Sm==s.zeros(jumps.rows,Sm.cols)
    assert rank(jumps)==defect
    assert rank(shears.row_join(s.zeros(shears.rows,0)))<=defect
    assert rank(shears.col_join(twists))==defect
    # Construct actual scalar-gradient rotations explicitly: area derivative −gradφ × a_f.
    scalarcols=[]
    for u in range(V):
        da=[None]*nf
        for t in T:
            a,b,c,d=t; U=s.Matrix.hstack(v[b]-v[a],v[c]-v[a],v[d]-v[a])
            grad=U.T.inv()*s.Matrix([int(b==u)-int(a==u),int(c==u)-int(a==u),int(d==u)-int(a==u)])
            for f in it.combinations(t,3):
                i=F.index(f); b=-grad.cross(R[i,:].T)
                if da[i] is not None: assert da[i]==b
                da[i]=b
        col=flatten(s.Matrix([list(a)for a in da])); assert Q*qi*col==col
        scalarcols.append(qi*col)
    scalar=s.Matrix.hstack(*scalarcols)
    assert shears*scalar==s.zeros(shears.rows,V)
    assert rank(scalar)==V-1
    assert rank(Sm.row_join(scalar))==4*V-7==3*N-rank(shears)
    # Invariant nonlinear shared metric mismatch potential sum tr(g_i^-1 g_j)−2.
    # For equal face determinants its first nonzero term = tr((g^-1 δg)^2)/2.
    # Assemble positive quadratic form from per-face strain maps.
    Jpen=s.zeros(3*N); si=0
    for f in face_labels:
        a,b,c=f;U=s.Matrix.hstack(v[b]-v[a],v[c]-v[a]);g=U.T*U; gi=g.inv()
        sym=[s.Matrix([[1,0],[0,0]]),s.Matrix([[0,1],[1,0]]),s.Matrix([[0,0],[0,1]])]
        metric=s.Matrix([[s.trace(gi*x*gi*y)/2 for y in sym] for x in sym])
        M=shears[3*si:3*si+3,:];Jpen+=M.T*metric*M;si+=1
    assert rank(Jpen)==rank(shears)
    # Exact quadratic compatibility of infinitesimal pure twists.
    # Hold outer boundary area vectors fixed. This removes all affine boundary shifts.
    obstruction_rank=None;obstruction_basis=[];obstruction_mixed=[]
    if quadratic_check:
        boundary=[i for i,f in enumerate(F) if sum(set(f)<=set(t) for t in T)==1]
        pick=[3*i+j for i in boundary for j in range(3)]
        boundarymap=Q[pick,:]
        fixed=boundarymap.nullspace()
        Fixed=s.Matrix.hstack(*fixed) if fixed else s.zeros(3*N,0)
        # nonvertex shape-matched directions modulo the interior vertex shifts
        Nsh=(shears*Fixed).nullspace()
        compat=Fixed*s.Matrix.hstack(*Nsh) if Nsh else s.zeros(3*N,0)
        interiorgeom=Sm[:,12:]
        assert rank(boundarymap*interiorgeom)==0
        assert rank(shears*interiorgeom)==0
        span=interiorgeom; twists_basis=[]
        for j in range(compat.cols):
            z=compat[:,j]
            if rank(span.row_join(z))>rank(span):
                twists_basis.append(z); span=span.row_join(z)
        assert len(twists_basis)==defect-rank(shears)
        # quadratic Taylor coefficient of metric of cell: C(t)=I+t A,
        # g=det(C) C^-1 C^-T.
        def quadratic(w):
            Fw=s.Matrix(nf,3,list(Q*w))
            C=[]
            for ids,iv in local_normals: C.append(Fw[ids,:].T*iv)
            vals=[]
            for A in C:
                tr=s.trace(A); v2=(tr**2-s.trace(A*A))/2
                vals.append(v2*s.eye(3)-tr*(A+A.T)+A*A+A.T*A.T+A*A.T)
            out=[]
            for i,j in it.combinations(range(nt),2):
                f=tuple(sorted(set(T[i])&set(T[j])))
                if len(f)!=3: continue
                a,b,c=f; U=s.Matrix.hstack(v[b]-v[a],v[c]-v[a]); h=U.T*(vals[i]-vals[j])*U
                out.extend([h[0,0],h[0,1],h[1,1]])
            return s.Matrix(out)
        J=shears*Fixed
        baseq=[quadratic(z) for z in twists_basis]
        mixedq=[quadratic(a+b)-baseq[i]-baseq[j] for i,a in enumerate(twists_basis) for j,b in enumerate(twists_basis) if i<j]
        qrank=rank(J)
        obstruction_basis=[rank(J.row_join(z))>qrank for z in baseq]
        obstruction_mixed=[rank(J.row_join(z))>qrank for z in mixedq]
        obstruction_rank=rank(J.row_join(s.Matrix.hstack(*(baseq+mixedq))))-qrank if baseq else 0
    row=dict(tag=tag,vertices=V,edges=ne,faces=nf,cells=nt,closed_area_dimension=3*N,vertex_dimension=3*V-3,frame_defect_dimension=defect,internal_faces=len(face_labels),jump_rank=rank(jumps),shear_rank=rank(shears),twist_rank=rank(twists),normal_checks=normal_checks,shape_matching_nonvertex_dimension=defect-rank(shears),scalar_gradient_rank=rank(scalar),vertex_plus_gradient_rank=rank(Sm.row_join(scalar)),invariant_positive_penalty_rank=rank(Jpen),quadratic_obstruction_rank=obstruction_rank,quadratic_basis_obstructions=obstruction_basis,quadratic_mixed_obstructions=obstruction_mixed)
    # exact Whitney energy current action
    if with_currents:
        M=s.zeros(ne);K=s.zeros(ne);local=[]
        for t in T:
            ee,m,k,_=data(v,t);ids=[E.index(e)for e in ee];mc=s.zeros(ne);kc=s.zeros(ne)
            for u,a in enumerate(ids):
                for w,b in enumerate(ids):mc[a,b]=m[u,w];kc[a,b]=k[u,w]
            M+=mc;K+=kc;local.append((mc,kc))
        G=s.Matrix([[int(b==q)-int(a==q)for q in range(1,V)] for a,b in E]);P=s.eye(ne)-G*(G.T*M*G).inv()*G.T*M
        B=P[:,list(P.rref()[1])];m=B.T*M*B;mi=m.inv();Qe=mi*B.T*M
        # constant probe R0 from line integrals
        R0=s.Matrix([[s.eye(3)[:,i].cross((v[a]+v[b])/2).dot(v[b]-v[a])for i in range(3)]for a,b in E])
        assert D*R0==R
        Ts=[mi*B.T*mc*B*mi for mc,kc in local];Ks=[B.T*kc*B for mc,kc in local]
        currents=s.Matrix.hstack(*[qi*flatten(D*B*(Ts[j]*Ks[i]-Ts[i]*Ks[j])*Qe*R0)for i,j in it.combinations(range(nt),2)]) if nt>1 else s.zeros(3*N,0)
        jj=jumps*currents;ss=shears*currents;tt=twists*currents
        row.update(currents_count=currents.cols,current_jump_rank=rank(jj),current_shear_rank=rank(ss),current_twist_rank=rank(tt),currents_violating_shape=sum(1 for j in range(ss.cols) if any(ss[:,j])),currents_violating_jump=sum(1 for j in range(jj.cols) if any(jj[:,j])))
        if ss.cols and any(ss):
            k=next((i,j)for i in range(ss.rows)for j in range(ss.cols) if ss[i,j])
            row['first_shape_witness']=dict(face=list(face_labels[k[0]//3]),component=k[0]%3,cell_pair=list(it.combinations(range(nt),2))[k[1]],value=str(ss[k]))
    print(row,flush=True);return row

def main():
    R=s.Rational;base=[[0,0,0],[1,0,0],[0,1,0],[0,0,1]]
    T=[tuple(i for i in range(5)if i!=j)for j in range(4)]
    rows=[case(base+[p],T,tag)for p,tag in [([R(1,4)]*3,'centroid'),([R(1,10),R(1,5),R(3,10)],'offcenter'),([R(1,7),R(2,7),R(3,7)],'asymmetric')]]
    v=base+[[R(1,10),R(1,5),R(3,10)]]
    # nested insertions for depth controls
    for depth in range(2,5):
        t=T[0];weights=[R(w,11) for w in (1,2,3,5)]
        v.append([sum(a*v[j][i]for a,j in zip(weights,t))for i in range(3)])
        T=T[1:]+[tuple(sorted(tuple(a for a in t if a!=b)+(len(v)-1,))) for b in t]
        rows.append(case(v,T,f'nested-{depth}',with_currents=depth<=2))
    bip=[[0,0,0],[1,0,0],[0,1,0],[s.Rational(1,4),s.Rational(1,4),1],[s.Rational(1,4),s.Rational(1,4),-1]]
    rows.append(case(bip,[(0,1,2,3),(0,1,2,4)],'bipyramid-2',quadratic_check=False))
    rows.append(case(bip,[(0,1,3,4),(0,2,3,4),(1,2,3,4)],'bipyramid-3',quadratic_check=False))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cases=rows),indent=2)+'\n')
if __name__=='__main__':main()
