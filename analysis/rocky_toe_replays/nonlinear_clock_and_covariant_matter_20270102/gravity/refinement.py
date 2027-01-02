"""Exact Whitney edge-element kernels on flat Pachner moves."""
import itertools as it
from pathlib import Path
import json
import sympy as s
import numpy as np
from scipy.linalg import eigh
R=s.Rational
def mesh(v,tets):
    ed=sorted({e for t in tets for e in it.combinations(sorted(t),2)})
    N=len(ed); M=s.zeros(N); K=s.zeros(N)
    for tt in tets:
        t=sorted(tt)
        X=s.Matrix([[1,*v[i]] for i in t]); Xi=X.inv()
        g=[Xi[1:4,i] for i in range(4)]
        vol=abs(X.det())/6
        el=list(it.combinations(range(4),2))
        for i,j in el:
            a=ed.index((t[i],t[j]))
            for k,l in el:
                b=ed.index((t[k],t[l]))
                q=lambda p,q:vol*(1+int(p==q))/20
                M[a,b]+=q(i,k)*g[j].dot(g[l])-q(i,l)*g[j].dot(g[k])-q(j,k)*g[i].dot(g[l])+q(j,l)*g[i].dot(g[k])
                K[a,b]+=4*vol*g[i].cross(g[j]).dot(g[k].cross(g[l]))
    return ed,M,K
def mat(A):return np.array(A,float)
def exact(A):return all(x==0 for x in A)
def matrix_str(A):return [[str(x) for x in row] for row in A.tolist()]
def subdivision(v,pt):
    v=v+[pt]
    ec,Mc,Kc=mesh(v,[(0,1,2,3)])
    ef,Mf,Kf=mesh(v,[tuple(i for i in range(4) if i!=j)+(4,) for j in range(4)])
    X=s.Matrix([[1,*p] for p in v[:4]])
    L=s.Matrix([[1,*p] for p in v])*X.inv()
    I=s.Matrix([[L[i,k]*L[j,l]-L[i,l]*L[j,k] for k,l in ec] for i,j in ef])
    B=s.zeros(len(ef),4)
    for i in range(4): B[ef.index((i,4)),i]=1
    # gradient of interior hat is sum of all radial edge unit cochains.
    G=B*s.ones(4,1)
    B=B[:,1:] - G*(G.T*Mf*B[:,1:])/(G.T*Mf*G)[0]
    assert exact(I.T*Mf*G) and exact(Kf*G)
    assert exact(I.T*Mf*I-Mc) and exact(I.T*Kf*I-Kc)
    assert exact(I.T*Kf*B)
    A=B.T*Kf*B; D=B.T*Mf*B; C=I.T*Mf*B
    corr=C*A.inv()*C.T
    # Closed source-free physical quotient: remove all gradients, not only interior.
    Gc=s.Matrix([[int(j==a)-int(i==a) for a in range(1,4)] for i,j in ec])
    T=s.Matrix.hstack(*(Gc.T*Mc).nullspace())
    Gfull=I*Gc
    Bphys=B-Gfull*(Gfull.T*Mf*Gfull).inv()*Gfull.T*Mf*B
    assert exact(Gfull.T*Mf*Bphys) and exact(G.T*Mf*Bphys)
    Cphys=T.T*I.T*Mf*Bphys
    Dphys=Bphys.T*Mf*Bphys
    assert exact(Bphys.T*Kf*Bphys-A)
    # Check exact universal formula on all coarse rotational fields A=w cross (x-c).
    cent=[sum(p[a] for p in v[:4])*R(1,4) for a in range(3)]
    vol=abs(X.det())/6
    Jrot=s.Matrix.hstack(*[s.Matrix([s.eye(3)[:,j].cross((s.Matrix(v[a])+s.Matrix(v[b]))/2-s.Matrix(cent)).dot(s.Matrix(v[b])-s.Matrix(v[a])) for a,b in ec]) for j in range(3)])
    assert exact(Gc.T*Mc*Jrot)
    expected=s.Matrix([[-vol*R(1,10)*X.inv()[1:4,i].dot(s.eye(3)[:,j].cross(s.Matrix(pt)-s.Matrix(cent))) for i in range(1,4)] for j in range(3)])
    assert exact(Jrot.T*C-expected)
    assert Cphys.rank()==(0 if list(pt)==cent else 2)
    assert exact(T.T*I.T*Mf*G)
    Kphys=T.T*Kc*T; Mphys=T.T*Mc*T
    cp=Cphys*A.inv()*Cphys.T
    Qphys=s.Matrix.hstack(I*T,Bphys)
    assert exact(Qphys.T*Mf*Qphys-s.BlockMatrix([[Mphys,Cphys],[Cphys.T,Dphys]]).as_explicit())
    MM=Qphys.T*Mf*Qphys; KK=Qphys.T*Kf*Qphys
    poles_f=eigh(mat(KK),mat(MM))[0]
    # Exact local work/continuity of coupled coarse+auxiliary canonical system.
    max_coarse_power=R(0)
    for k in range(1,6):
        q=s.Matrix([((i+1)*k%7)-3 for i in range(6)])
        qd=s.Matrix([((i+3)*k%11)-5 for i in range(6)])
        qdd=-MM.inv()*KK*q
        x,y=q[:3,0],q[3:,0]
        xd,yd=qd[:3,0],qd[3:,0]
        xdd,ydd=qdd[:3,0],qdd[3:,0]
        ec_dot=(xd.T*(Mphys*xdd+Kphys*x))[0]
        ea_dot=(yd.T*(Dphys*ydd+A*y))[0]
        ex_dot=(xdd.T*Cphys*yd+xd.T*Cphys*ydd)[0]
        assert ec_dot+ea_dot+ex_dot==0
        assert ec_dot==-(xd.T*Cphys*ydd)[0]
        max_coarse_power=max(max_coarse_power,abs(ec_dot))
    vacuum_shift=(sum(np.sqrt(poles_f))-sum(np.sqrt(eigh(mat(Kphys),mat(Mphys))[0])))/2
    poles_c=eigh(mat(Kphys),mat(Mphys))[0]
    if Cphys.rank()==0:
        expect=sorted(list(poles_c)+list(eigh(mat(A),mat(Dphys))[0]))
        assert np.max(np.abs(poles_f-expect))<1e-8
    poles=eigh(mat(A),mat(D))[0]
    assert all(poles>0)
    # verify exact frequency response formula with direct elimination of all 4 raw internal edges, retaining boundary coordinates
    direct=[]
    for z in [R(1,100),R(1,10),R(1,2),R(1)]:
        E=Mf*z-Kf
        U=I.T*E*I-I.T*E*B*(B.T*E*B).inv()*B.T*E*I
        formula=z*Mc-Kc+z*z*C*(A-z*D).inv()*C.T
        assert exact(U-formula)
        orig=s.zeros(len(ef),4)
        for i in range(4): orig[ef.index((i,4)),i]=1
        V=s.zeros(len(ef),6)
        for i,e in enumerate(ec):V[ef.index(e),i]=1
        U2=V.T*E*V-V.T*E*orig*(orig.T*E*orig).inv()*orig.T*E*V
        assert exact(U2-formula)
        direct.append(float(np.linalg.norm(mat(U-(z*Mc-Kc)))))
    return {'points':[[str(x) for x in p] for p in v],'cross_rank':C.rank(),'physical_cross_rank':Cphys.rank(),'max_coarse_hidden_work':str(max_coarse_power),'vacuum_frequency_sum_shift':float(vacuum_shift),'physical_correction_trace':str(s.trace(cp)),'physical_correction':matrix_str(cp),'coarse_physical_poles':poles_c.tolist(),'fine_physical_poles':poles_f.tolist(),'correction_rank':corr.rank(),'correction_trace':str(s.trace(corr)), 'poles_squared':[float(x) for x in poles], 'auxK':matrix_str(A),'auxM':matrix_str(D),'cross':matrix_str(C),'omega4_correction':matrix_str(corr),'frequency_samples_lam_001_01_05_1':direct}
def flip(v):
    e0,M0,K0=mesh(v,[(0,1,2,3),(0,1,2,4)])
    e1,M1,K1=mesh(v,[(0,1,3,4),(0,2,3,4),(1,2,3,4)])
    inds=[e1.index(e) for e in e0]; j=e1.index((3,4)); allj=[j]
    A=K1.extract(inds,inds); b=K1.extract(inds,allj); c=K1[j,j]
    S=A-b*b.T/c
    delta=S-K0
    result={'points':[[str(x) for x in p] for p in v],'static_defect_rank':delta.rank(),'static_defect':matrix_str(delta),'static_defect_spectrum':[float(x) for x in np.linalg.eigvalsh(mat(delta))]}
    # opposite apex edge internal, no additional gauge.
    resp=[]
    for z in [R(1,100),R(1,10),R(1,2),R(1)]:
        H=K1-z*M1
        S=H.extract(inds,inds)-H.extract(inds,allj)*H.extract(allj,inds)/H[j,j]
        d=S-(K0-z*M0)
        resp.append({'lambda':str(z),'rank':d.rank(),'norm':float(np.linalg.norm(mat(d)))})
    result['frequency_defects']=resp
    return result
def glued_centroid():
    # A globally transverse mode need not have zero mean separately on each simplex.
    v=[(0,0,0),(1,0,0),(0,1,0),(R(1,3),R(1,3),1),(R(1,3),R(1,3),-1)]
    v.append(tuple(sum(p[a] for p in v[:4])*R(1,4) for a in range(3)))
    old=[(0,1,2,3),(0,1,2,4)]
    new=[(0,1,2,4)]+[tuple(i for i in range(4) if i!=j)+(5,) for j in range(4)]
    ec,Mc,Kc=mesh(v,old); ef,Mf,Kf=mesh(v,new)
    I=s.zeros(len(ef),len(ec))
    for i,e in enumerate(ec):I[ef.index(e),i]=1
    loc=list(it.combinations(range(4),2))
    L=s.Matrix([[1,*p] for p in v])*s.Matrix([[1,*p] for p in v[:4]]).inv()
    B=s.zeros(len(ef),4)
    for i in range(4):
        j=ef.index((i,5)); B[j,i]=1
        for k,l in loc: I[j,ec.index((k,l))]=L[i,k]*L[5,l]-L[i,l]*L[5,k]
    G=B*s.ones(4,1)
    B=B[:,1:]-G*(G.T*Mf*B[:,1:])/(G.T*Mf*G)[0]
    assert exact(I.T*Mf*G) and exact(Kf*G)
    assert exact(I.T*Mf*I-Mc) and exact(I.T*Kf*I-Kc)
    assert exact(I.T*Kf*B)
    Gc=s.Matrix([[int(j==a)-int(i==a) for a in range(1,5)] for i,j in ec])
    T=s.Matrix.hstack(*(Gc.T*Mc).nullspace())
    Gfull=I*Gc
    Bphys=B-Gfull*(Gfull.T*Mf*Gfull).inv()*Gfull.T*Mf*B
    C=T.T*I.T*Mf*Bphys
    A=Bphys.T*Kf*Bphys
    D=Bphys.T*Mf*Bphys
    Q=s.Matrix.hstack(I*T,Bphys)
    fine=eigh(mat(Q.T*Kf*Q),mat(Q.T*Mf*Q))[0]
    coarse=eigh(mat(T.T*Kc*T),mat(T.T*Mc*T))[0]
    return {'cross_rank':C.rank(),'omega4_trace':str(s.trace(C*A.inv()*C.T)),
            'coarse_poles':coarse.tolist(),'fine_poles':fine.tolist()}
def symmetric_flip():
    h=s.symbols('h',positive=True); x=s.symbols('lambda')
    v=[(0,0,0),(1,0,0),(0,1,0),(R(1,3),R(1,3),h),(R(1,3),R(1,3),-h)]
    e0,M0,K0=mesh(v,[(0,1,2,3),(0,1,2,4)])
    e1,M1,K1=mesh(v,[(0,1,3,4),(0,2,3,4),(1,2,3,4)])
    inds=[e1.index(e) for e in e0]; j=e1.index((3,4))
    b=K1.extract(inds,[j]); delta=s.simplify(K1.extract(inds,inds)-b*b.T/K1[j,j]-K0)
    # Gauge transformations and globally constant B all lie in static defect kernel.
    G=s.Matrix([[int(j==a)-int(i==a) for a in range(1,5)] for i,j in e0])
    Rot=s.Matrix.hstack(*[s.Matrix([s.eye(3)[:,a].cross((s.Matrix(v[i])+s.Matrix(v[j]))/2).dot(s.Matrix(v[j])-s.Matrix(v[i])) for i,j in e0]) for a in range(3)])
    assert exact(s.simplify(delta*G))
    assert exact(s.simplify(delta*Rot))
    e_a=10*h-10/(3*h); e_b=10*h-10/(9*h)
    poly=delta.charpoly(x).as_expr()
    assert s.expand(poly-x**7*(x-e_a)*(x-e_b))==0
    return {'eigenvalues':[str(e_a),str(e_b),'0 x7'],'charpoly':str(s.factor(poly)),'zero_conditions':['h^2=1/3','h^2=1/9'],'matrix':matrix_str(delta.applyfunc(s.factor))}
def main():
    tetra=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]
    sub=[]
    for pt in [(R(1,4),)*3,(R(1,10),R(1,5),R(3,10)),(R(1,100),R(1,3),R(1,4))]:
        sub.append(subdivision(tetra,pt))
    v=[(0,0,0),(1,0,0),(0,1,0),(R(1,3),R(1,3),1),(R(1,3),R(1,3),-1)]
    fl=[flip(v),flip(v[:4]+[(R(1,4),R(1,5),-2)])]
    # Additional exact 1→4 physical rank tests and homothety control.
    for e in [R(1,100),R(1,1000)]:
        sub.append(subdivision(tetra,(R(1,4)+e,R(1,4),R(1,4))))
    scaled=subdivision([tuple(2*x for x in p) for p in tetra],tuple(2*x for x in [R(1,10),R(1,5),R(3,10)]))
    assert R(scaled['physical_correction_trace'])==8*R(sub[1]['physical_correction_trace'])
    assert np.max(np.abs(np.array(scaled['fine_physical_poles'])*4-np.array(sub[1]['fine_physical_poles'])))<1e-8
    sym=symmetric_flip()
    out={'one_four':sub,'two_three':fl,'symmetric_flip_exact':sym,'glued_centroid':glued_centroid(),'dilation_by_two':scaled}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print([(a['cross_rank'],a['correction_trace'],a['poles_squared']) for a in sub])
    print([(a['static_defect_rank'],a['static_defect_spectrum']) for a in fl])
if __name__=='__main__':main()
