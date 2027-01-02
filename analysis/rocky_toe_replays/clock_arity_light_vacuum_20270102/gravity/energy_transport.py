"""Positive energy localization and clock swaps under genuine Pachner transports; frame inertial force."""
from pachner import freud,faces,move,eq
from itertools import combinations
import sympy as sp
from scipy.sparse import csr_matrix,diags,eye
import numpy as np,json
from pathlib import Path
def controls(L):
    t=freud(L);edges=set(faces(t,2));adj={}
    for u in t:
        for f in combinations(u,3):adj.setdefault(f,[]).append(u)
    for f,(a,b) in adj.items():
        x=next(v for v in a if v not in f);y=next(v for v in b if v not in f)
        if tuple(sorted((x,y))) not in edges:v=f+(x,y);break
    rows=[]
    for kind,verts in [(23,v),(14,t[0])]:
        _,T,Ti,J,Jp,W,z=move(t,kind,verts);zp=T@z;zd=J@z;zpd=Jp@W@zp
        n=len(z);rng=np.random.default_rng(501)
        # exact localized rank-one projectors, positive energies, derivatives
        checks=0;maxsupport=0
        for i in range(n):
            P=T[:,i]@Ti[i,:]
            assert eq(W@P,P.T@W)
            assert int(zp@W@(P@zp))==int(z[i]**2)
            assert int(zp@W@(P@zpd))==int(z[i]*zd[i])
            assert int(zp@W@(P@zp))>=0
            maxsupport=max(maxsupport,P.nnz);checks+=1
        assert eq(T@Ti,eye(n,dtype=np.int64,format='csr'))
        # Current matrix on old record labels preserved exactly in transported frame.
        I=diags(z,dtype=np.int64)@J@diags(z,dtype=np.int64)
        assert eq(I.T,-I) and not np.any(I.diagonal())
        assert np.array_equal(np.asarray(I.sum(axis=1)).ravel(),z*zd)
        assert int((z*zd).sum())==0
        swaps=0;maxnaive=0
        for i,j in rng.integers(0,n,(30,2)):
            rates=np.ones(n,dtype=np.int64);rates[i]=2;rates[j]=3
            swapped=rates.copy();swapped[[i,j]]=swapped[[j,i]]
            olddiff=int(z@(diags(swapped-rates,dtype=np.int64)@z))
            Nd=T@diags(swapped-rates,dtype=np.int64)@Ti
            newdiff=int(zp@W@(Nd@zp));assert olddiff==newdiff
            assert olddiff==(rates[j]-rates[i])*(z[i]**2-z[j]**2)
            naive=int(zp@W@(diags(swapped-rates,dtype=np.int64)@zp))
            maxnaive=max(maxnaive,abs(naive-newdiff));swaps+=1
        # Targeted swap involving changed coordinates to avoid random miss.
        changed=np.unique((T-eye(n,dtype=np.int64,format='csr')).nonzero()[1])
        for i,j in combinations(changed[:min(20,len(changed))],2):
            delta=np.zeros(n,dtype=np.int64);delta[i]=1;delta[j]=-1
            exact=int(z@(delta*z));newdiff=int(zp@W@(T@diags(delta,dtype=np.int64)@Ti@zp))
            assert exact==newdiff
            naive=int(zp@W@(diags(delta,dtype=np.int64)@zp));maxnaive=max(maxnaive,abs(naive-newdiff));swaps+=1
        rows.append({'L':L,'move':kind,'localized_energy_and_current_checks':checks,'max_projector_nonzero_entries':maxsupport,
                 'clock_swap_checks':swaps,'naive_clock_swap_max_double_energy_defect':maxnaive})
    return rows

def frame_certificate():
    x1,x2,p1,p2,q,pi=sp.symbols('x1 x2 p1 p2 q pi',real=True)
    x=sp.Matrix([x1,x2]);p=sp.Matrix([p1,p2]);S=sp.Matrix([[1,q],[0,1]]);A=sp.Matrix([[0,1],[0,0]])
    X=S*x;P=S.inv().T*p;Pi=pi-(P.T*A*X)[0]
    z=(x1,x2,q,p1,p2,pi);Z=sp.Matrix([*X,q,*P,Pi])
    J=sp.zeros(6);J[:3,3:]=sp.eye(3);J[3:,:3]=-sp.eye(3)
    jac=Z.jacobian(z);assert sp.simplify(jac*J*jac.T-J)==sp.zeros(6)
    Q1,Q2,Q,pQ1,pQ2,PQ=sp.symbols('Q1 Q2 Q pQ1 pQ2 PQ',real=True)
    Xn=sp.Matrix([Q1,Q2]);Pn=sp.Matrix([pQ1,pQ2]);Sn=sp.Matrix([[1,Q],[0,1]])
    xold=Sn.inv()*Xn;pold=Sn.T*Pn;piold=PQ+(Pn.T*A*Xn)[0]
    Hm=(xold.dot(xold)+pold.dot(pold))/2
    H=Hm+piold**2/2+Q**2/2;Hnaive=Hm+PQ**2/2+Q**2/2
    zz=(Q1,Q2,Q,pQ1,pQ2,PQ)
    def bracket(a,b):return (sp.Matrix([sp.diff(a,i) for i in zz]).T*J*sp.Matrix([sp.diff(b,i) for i in zz]))[0]
    assert sp.simplify(bracket(bracket(Q,H),H)+Q)==0
    witness={Q1:1,Q2:2,Q:0,pQ1:0,pQ2:0,PQ:0}
    assert bracket(bracket(Q,H),H).subs(witness)==0
    na=bracket(bracket(Q,Hnaive),Hnaive).subs(witness);assert na==2
    return {'exact_full_symplectic_pullback':True,'corrected_q_acceleration':'-q',
            'naive_spurious_q_acceleration_at_witness':int(na),'corrected_q_acceleration_at_witness':0,
            'scope':'canonical active-space local shear analogue of moving-frame transport, not elementary Pachner interpolation'}
def main():
    out={'localization_and_clock_swap':sum((controls(L) for L in [3,4]),[]),'canonical_frame_connection':frame_certificate()}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
if __name__=='__main__':main()
