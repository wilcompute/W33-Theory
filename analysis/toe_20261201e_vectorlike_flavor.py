"""AF-budget vectorlike matter mediator: physical CKM, charged Yukawa splitting, sterile rank."""
from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='2';os.environ['OMP_NUM_THREADS']='2'
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201d_one_pair_repaired.py'
exec(compile(f.read_text().split('vals=eig(')[0],str(f),'exec'))
vals=eig(-P.T@M[81:,81:]@Q,P.T@portal[81:,81:]@Q,right=False)
k=next(float(z.real) for z in vals if np.isfinite(z) and abs(z.imag)<1e-8 and np.linalg.matrix_rank(M+z.real*portal,tol=1e-8)==94)
N=null_space((M+k*portal)[81:,81:]);F=N@null_space(V[81:].conj().T@N)
assert F.shape[1]==4
Higgs={}
for q in [-3,3]:
    e,U=eigh(F.conj().T@Yop@F);L=F@U[:,abs(e-q)<1e-8]
    e,U=eigh(L.conj().T@action(g2[-1])@L);u=L@U[:,np.argmin(abs(e+q/6))]
    assert np.linalg.norm((action(g2[-1])+Yop/6)@u)<1e-8
    Higgs[q]=(u[:27],np.einsum('a,aij->ij',u[54:132],T))
def ds(t):return np.kron(np.eye(5),t) if False else np.block([[np.kron(np.eye(4),t),np.zeros((108,27))],[np.zeros((27,108)),-t.T]])
Y6=ds(Y);T3=ds(g2[-1]);C3a=ds(g3[-2]);C3b=ds(g3[-1])
raiseop=ds(g2[0])+1j*ds(g2[1])
slm=lambda i:slice(27*i,27*(i+1))
y=np.diag([.08,.32,1.1]).astype(complex)
aa=np.array([.24,.37j,.65]);bb=np.array([.15+.17j,.49,.73j])
def mass(hh,AA,heavy,neutral=False):
    Hh=np.einsum('a,aij->ij',hh,H);B=np.zeros((135,135),complex)
    B[:81,:81]=np.kron(y,Hh)
    for i in range(3):
        B[slm(3),slm(i)]=bb[i]*Hh;B[slm(i),slm(3)]=bb[i]*Hh.T
        B[slm(4),slm(i)]=aa[i]*AA;B[slm(i),slm(4)]=aa[i]*AA.T
    B[slm(4),slm(3)]=heavy*np.eye(27);B[slm(3),slm(4)]=heavy*np.eye(27)
    if neutral:
        for i in range(4):B[slm(i),slm(i)]+=np.outer(v0,v0)
    return B
def simultaneous_subspace(K,ops):
    for op,v in ops:
        e,U=eigh(K.conj().T@op@K);K=K@U[:,abs(e-v)<1e-7]
    return K
rows=[]
for heavy in [4.,10.,30.,100.]:
    B=mass(v0,A,heavy,True);K=null_space(B)
    assert K.shape[1]==47,(heavy,K.shape)
    # choose one color weight of Q doublet and dual weight of antiquarks
    qu=simultaneous_subspace(K,[(Y6,1),(T3,.5)])
    e,U=eigh(qu.conj().T@C3a@qu);qcol=float(max(e));qu=qu@U[:,abs(e-qcol)<1e-7]
    e,U=eigh(qu.conj().T@C3b@qu);bcol=float(max(e));qu=qu@U[:,abs(e-bcol)<1e-7]
    assert qu.shape[1]==3
    qd=raiseop.conj().T@qu
    if np.linalg.norm(qd.conj().T@qd-np.eye(3))>1e-7:qd=raiseop@qu
    assert np.linalg.norm(qd.conj().T@qd-np.eye(3))<1e-7
    assert np.linalg.norm(T3@qd+.5*qd)<1e-7
    up=simultaneous_subspace(K,[(Y6,-4),(C3a,-qcol),(C3b,-bcol)])
    dn=simultaneous_subspace(K,[(Y6,2),(C3a,-qcol),(C3b,-bcol)])
    le=simultaneous_subspace(K,[(Y6,-3),(T3,-.5)])
    ec=simultaneous_subspace(K,[(Y6,6)])
    assert all(Z.shape[1]==3 for Z in [up,dn,le,ec])
    Uu=mass(*Higgs[3],0.);Ud=mass(*Higgs[-3],0.)
    Mu=qu.T@Uu@up;Md=qd.T@Ud@dn;Me=le.T@Ud@ec
    a,su,_=np.linalg.svd(Mu);b,sd,_=np.linalg.svd(Md);se=np.linalg.svd(Me,compute_uv=False)
    CK=a.conj().T@b;Jc=float((CK[0,0]*CK[1,1]*CK[0,1].conj()*CK[1,0].conj()).imag)
    row=dict(heavy=heavy,massless=int(K.shape[1]),up=su.tolist(),down=sd.tolist(),lepton=se.tolist(),CKM_abs=abs(CK).tolist(),Jarlskog=Jc,unitarity=float(np.linalg.norm(CK.conj().T@CK-np.eye(3))),down_lepton_relative=float(np.linalg.norm(sd-se)/np.linalg.norm(sd)))
    rows.append(row);print(json.dumps(row),flush=True)
out=dict(rows=rows,b0=3,scope='One extra vectorlike 27 pair in one-pair effective vacuum, renormalizable matter-sector mediation at chosen complex flavor coefficients. Exact full 135D holomorphic mass matrix and canonical low-space projection. Neutral singlet mediator terms implemented as rank-one effective masses on three matter plus X; two sterile directions survive. No fit to measured masses/CKM, no complete UV generation of Higgs/adjoint potential.')
print(json.dumps(out),flush=True)
(root/'data/toe_20261201e_vectorlike_flavor.json').write_text(json.dumps(out,indent=2)+'\n')
