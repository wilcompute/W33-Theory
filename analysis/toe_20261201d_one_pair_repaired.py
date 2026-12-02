"""Lift single-pair residual modulus and certify Higgs reps, matter Yukawas and seesaw rank."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201d_one_pair_vacuum.py'
src=f.read_text().split('rows=[]')[0]
exec(compile(src,str(f),'exec'))
# Neutral meson moment Hbar A H is zero; its square is F-flat and fixes relative orientation.
z=np.zeros(n,complex);z[sl(3)]=A.T@v0;z[sl(4)]=A@v0;z[sl(5)]=np.einsum('i,aij,j->a',v0,T,v0)
assert abs(v0@A@v0)<1e-10 and np.max(abs(z@V))<1e-10
M+=np.outer(z,z)
assert np.linalg.matrix_rank(M+portal,tol=1e-8)==98
# Hypercharge sectors and explicit unbroken SU3/SU2 Casimirs.
from scipy.linalg import null_space,eigh,eig
Z=null_space(V[81:].conj().T)
def action(t):
    Q=np.zeros((n-81,n-81),complex)
    for i in [3,4]:
        a=slice(sl(i).start-81,sl(i).stop-81);Q[a,a]=t if i==3 else -t.T
    a=slice(sl(5).start-81,sl(5).stop-81)
    Q[a,a]=np.einsum('aij,bij->ab',T.conj(),np.array([t@u-u@t for u in T]))/3
    return Q
def rootmat(i,j):
    r=np.zeros(8,dtype=int);r[i]=2;r[j]=-2;Q=np.zeros((27,27))
    for k,w in enumerate(W):
        a=idx.get(tuple(w+r))
        if a is not None:Q[a,k]=eps(r,w)
    return Q
def gens(indices):
    out=[]
    for i in indices:
        for j in indices:
            if i>=j:continue
            E=rootmat(i,j);out.extend([(E+E.T)/2,1j*(E-E.T)/2])
    out.append(np.diag((W[:,indices[0]]-W[:,indices[1]])/4))
    if len(indices)==3:out.append(np.diag((W[:,0]+W[:,1]-2*W[:,2])/(4*np.sqrt(3))))
    return out
g2=gens([3,4]);g3=gens([0,1,2])
assert max(np.linalg.norm(t@v0)+np.linalg.norm(t@A-A@t) for t in g2+g3)<1e-8
cas2=sum(action(t)@action(t) for t in g2);cas3=sum(action(t)@action(t) for t in g3);Yop=action(Y)
e,U=eigh(Z.conj().T@Yop@Z);P=Z@U[:,abs(e-3)<1e-8];Q=Z@U[:,abs(e+3)<1e-8]
vals=eig(-P.T@M[81:,81:]@Q,P.T@portal[81:,81:]@Q,right=False);rows=[]
for k in vals:
    if not np.isfinite(k) or abs(k.imag)>1e-8:continue
    k=float(k.real)
    if any(abs(k-r['portal'])<1e-8 for r in rows):continue
    B=M+k*portal;rank=int(np.linalg.matrix_rank(B,tol=1e-8))
    row=dict(portal=k,physical_null=n-rank-gr,higgs_null=n-81-(rank-30)-gr)
    if row['higgs_null']==4:
        N=null_space(B[81:,81:]);F=N@null_space(V[81:].conj().T@N)
        c2=np.linalg.eigvalsh(F.conj().T@cas2@F);c3=np.linalg.eigvalsh(F.conj().T@cas3@F)
        row.update(weak=c2.tolist(),color=c3.tolist(),hypercharge=np.linalg.eigvalsh(F.conj().T@Yop@F).tolist())
        if max(abs(c2-.75))<1e-8 and max(abs(c3))<1e-8:
            # one pair H, Hbar: light Yukawa contraction projected to actual matter nullspace.
            T3=action(g2[-1]);qmat=g2[-1]+Y/6;K=null_space(H0);qe,qu=eigh(K.conj().T@qmat@K);K=K@qu
            yy=[]
            for q in [-3,3]:
                ev,U=eigh(F.conj().T@Yop@F);L=F@U[:,abs(ev-q)<1e-8]
                ev,U=eigh(L.conj().T@T3@L);u=L@U[:,np.argmin(abs(ev+q/6))]
                v=u[:27];m0=K.T@np.einsum('a,aij->ij',v,H)@K
                blocks={}
                for c in [0,1/3,2/3,1]:
                    X=m0[np.ix_(abs(qe-c)<1e-8,abs(qe+c)<1e-8)]
                    blocks[str(c)]=np.linalg.svd(X,compute_uv=False).tolist()
                yy.append(dict(q=q,H_norm=float(np.linalg.norm(v)),blocks=blocks))
            row['Yukawas']=yy
            # Two independent neutral covectors v0 and A v0; only first accessible directly via renormalizable singlet.
            C=np.column_stack([v0,A@v0]);assert np.linalg.matrix_rank(C)==2
            B2=B.copy()
            for i in range(3):B2[sl(i),sl(i)]+=C@C.T
            Rk=int(np.linalg.matrix_rank(B2,tol=1e-8));row['after_two_neutral_mass_terms']=n-Rk-gr
            Fr=B2.conj().T@B2;Fr=np.block([[Fr.real,-Fr.imag],[Fr.imag,Fr.real]]);VV=np.r_[V.real,V.imag].T*np.sqrt(2)
            eigs=np.linalg.eigvalsh(Fr+VV.T@VV);row['scalar_inertia']=[int(sum(eigs>1e-8)),int(sum(abs(eigs)<1e-8)),int(sum(eigs<-1e-8))]
    rows.append(row);print(json.dumps(row),flush=True)
out=dict(generic_rank=98,generic_physical_null=51,neutral_eigenvalues=[float(l1),float(l2)],rows=rows,scope='Supplied higher-degree effective single-Higgs-pair superpotential, meson-moment-square lifts last modulus, tuned portal gives light doublets when verified. Second neutral mass covector AH requires higher-dimensional mediator. No UV generation of primitive adjoint potential, naturalness or predicted flavor parameters.')
(root/'data/toe_20261201d_one_pair_repaired.json').write_text(json.dumps(out,indent=2)+'\n')
