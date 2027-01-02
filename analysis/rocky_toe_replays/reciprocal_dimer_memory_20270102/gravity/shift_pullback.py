"""Exact native affine embedding shift with reciprocal physical metric (not ADM)."""
from pathlib import Path
import itertools as it,json
import sympy as s
import numpy as np
from shift_flux import data,rank

def metric_tet(v,t,g,gd=None):
    p=[s.Matrix(v[i])for i in t];a,b,c=[p[i]-p[0]for i in (1,2,3)];det=a.dot(b.cross(c));assert det
    grad=[b.cross(c)/det,c.cross(a)/det,a.cross(b)/det];grad=[-sum(grad,s.zeros(3,1))]+grad;vol=abs(det)/6
    ee=list(it.combinations(range(4),2));m=s.zeros(6);k=s.zeros(6);md=s.zeros(6);kd=s.zeros(6)
    root=s.sqrt(g.det());gi=g.inv();assert root.is_Rational
    if gd is not None:
        rd=root*s.trace(gi*gd)/2;gid=-gi*gd*gi;mdot_metric=rd*gi+root*gid;kdot_metric=gd/root-g*rd/root**2
    for a,(i,j)in enumerate(ee):
        for b,(u,w)in enumerate(ee):
            def q(z,l):return vol*(1+int(z==l))/20
            def mass(A):return q(i,u)*grad[j].dot(A*grad[w])-q(i,w)*grad[j].dot(A*grad[u])-q(j,u)*grad[i].dot(A*grad[w])+q(j,w)*grad[i].dot(A*grad[u])
            curl=grad[i].cross(grad[j]);curl2=grad[u].cross(grad[w])
            m[a,b]=mass(root*gi);k[a,b]=4*vol*curl.dot(g*curl2)/root
            if gd is not None:md[a,b]=mass(mdot_metric);kd[a,b]=4*vol*curl.dot(kdot_metric*curl2)
    return [(t[i],t[j])for i,j in ee],m,k,md,kd

def jac(v,t):
    a,b,c,d=[s.Matrix(v[i])for i in t]
    return s.Matrix.hstack(b-a,c-a,d-a)

def assemble(v,ref,T,h,hd=None,euclidean=False):
    E=sorted({e for t in T for e in it.combinations(t,2)});ne=len(E);V=len(v);M=s.zeros(ne);K=s.zeros(ne);Md=s.zeros(ne);Kd=s.zeros(ne);metrics=[];maps=[]
    for t in T:
        F=jac(v,t)*jac(ref,t).inv();assert F.det()>0;Fi=F.inv();maps.append(F)
        g=s.eye(3)if euclidean else Fi.T*h*Fi;gd=None if hd is None or euclidean else Fi.T*hd*Fi;metrics.append(g)
        ed,m,k,md,kd=metric_tet(v,t,g,gd);ids=[E.index(e)for e in ed]
        for i,a in enumerate(ids):
            for j,b in enumerate(ids):M[a,b]+=m[i,j];K[a,b]+=k[i,j];Md[a,b]+=md[i,j];Kd[a,b]+=kd[i,j]
    # Actual induced tangential metric on every shared face: must agree across piecewise affine maps.
    compatible=0
    for i,j in it.combinations(range(len(T)),2):
        face=sorted(set(T[i])&set(T[j]));
        if len(face)!=3:continue
        a,b,c=[s.Matrix(v[k])for k in face];A=s.Matrix.hstack(b-a,c-a)
        assert A.T*metrics[i]*A==A.T*metrics[j]*A;compatible+=1
    G=s.Matrix([[int(b==q)-int(a==q)for q in range(1,V)]for a,b in E]);I=s.eye(ne)
    # Fixed combinatorial tree gauge; choose independent coordinate injection into quotient.
    tree=list(G.T.rref()[1]);B=I[:,[i for i in range(ne)if i not in tree]]
    P=I-G*(G.T*M*G).inv()*G.T*M;Bp=P*B;N=B.cols
    m=Bp.T*M*Bp;k=B.T*K*B;assert m.det() and k.det();
    # Orthogonal-to-gradient stationary projection: the metric derivative of minimized mass uses no projector derivative.
    md=Bp.T*Md*Bp;kd=B.T*Kd*B
    return m,k,md,kd,maps,compatible

def case(ref,a,b,T,tag):
    T=[tuple(sorted(t))for t in T];h=s.diag(1,1,1);hd=s.diag(2,-2,0)
    mr,kr,mdr,kdr,fr,cf=assemble(ref,ref,T,h,hd);N=mr.cols
    ma,ka,mda,kda,fa,ca=assemble(a,ref,T,h,hd)
    mb,kb,mdb,kdb,fb,cb=assemble(b,ref,T,h,hd)
    assert (ma,ka,mda,kda)==(mr,kr,mdr,kdr)==(mb,kb,mdb,kdb)
    for i,t in enumerate(T):assert jac(b,t)*jac(a,t).inv()*fa[i]==fb[i]
    # Test nontrivial physical metric, not only flat h=I, with identical invariant Hodge and stress.
    ratio=s.Rational(7,5);h2=s.diag(ratio**2,ratio**-2,1);hd2=s.diag(2*ratio,-2*ratio**-3,0)
    m2,k2,md2,kd2,*_=assemble(ref,ref,T,h2,hd2);m2a,k2a,md2a,kd2a,*_=assemble(a,ref,T,h2,hd2)
    assert (m2,k2,md2,kd2)==(m2a,k2a,md2a,kd2a)
    # Explicit physical reciprocal stress (same q,p; metric is not gauged away).
    q=s.Matrix([s.Rational((j+2)%5-2,7) for j in range(N)]);p=s.Matrix([s.Rational((j+1)%7-3,11)for j in range(N)])
    E=lambda m,k:(p.dot(m.inv()*p)+q.dot(k*q))/2
    stress=(-p.dot(m2.inv()*md2*m2.inv()*p)+q.dot(kd2*q))/2
    assert stress!=0
    eps=s.Rational(1,100000);plus=ratio+eps;minus=ratio-eps
    mp,kp,*_=assemble(a,ref,T,s.diag(plus**2,plus**-2,1));mm,km,*_=assemble(a,ref,T,s.diag(minus**2,minus**-2,1))
    err=abs(float((E(mp,kp)-E(mm,km))/(2*eps)-stress));assert err<1e-6
    # Distinguish genuine Euclidean mesh changes: no symplectic conjugacy when squared normal frequencies have different sum.
    me,ke,*_=assemble(a,ref,T,h,euclidean=True);tr0=s.trace(mr.inv()*kr);tr1=s.trace(me.inv()*ke)
    assert tr0!=tr1
    vals=np.linalg.eigvals(np.array(mr.inv()*kr,float)).real;assert np.min(vals)>0
    # Maxwell canonical flow with a moving coordinate embedding carried as auxiliary coordinates: embedding P=0 is first-class.
    # H(q,p,sigma) independent of every X coordinate after reciprocal pullback; reduced physical pairs N + one sigma pair.
    out=dict(tag=tag,tets=len(T),vertices=len(ref),physical_Maxwell_pairs=N,compensated_metric_pair_count=N+1,embedding_coordinate_constraints=3*(len(ref)-4),shared_face_metric_compatibility_checks=ca+cb+cf,affine_composition_checks=len(T),matrix_identity_checks=12,anisotropic_physical_stress=float(stress),centered_stress_FD_error=err,reference_trace_frequency_squared=float(tr0),uncompensated_trace_frequency_squared=float(tr1),minimum_physical_frequency_squared=float(np.min(vals)))
    print(out,flush=True);return out

def main():
    R=s.Rational;base=[[R(0)]*3,[R(1),R(0),R(0)],[R(0),R(1),R(0)],[R(0),R(0),R(1)]]
    T=[tuple(i for i in range(5)if i!=j)for j in range(4)];r=base+[[R(1,4)]*3];a=base+[[R(1,10),R(1,5),R(3,10)]];b=base+[[R(1,7),R(2,7),R(3,7)]]
    rows=[case(r,a,b,T,'single-refinement')];t=T[0];w=[R(x,11)for x in (1,2,3,5)]
    def insert(v):return v+[[sum(y*v[j][i]for y,j in zip(w,t))for i in range(3)]]
    rows.append(case(insert(r),insert(a),insert(b),T[1:]+[tuple(sorted(tuple(x for x in t if x!=i)+(5,)))for i in t],'nested-refinement'))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Supplied piecewise-affine embeddings and reciprocal pulled-back metric: exact spatial relabeling gauge plus independent physical anisotropic metric strain, not nonlinear refoliation or autonomous GR.',cases=rows),indent=2)+'\n')
if __name__=='__main__':main()
