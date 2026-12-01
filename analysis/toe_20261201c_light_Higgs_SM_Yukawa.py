"""Minimal portal degree search, exact SM Casimir and light-Higgs Yukawa audit."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201c_light_Higgs_pencil.py'
exec(compile(f.read_text().split('# determinant pencil')[0],str(f),'exec'))
from scipy.linalg import eig,null_space,eigh
def rootmat(i,j):
    r=np.zeros(8,dtype=int);r[i]=2;r[j]=-2
    Q=np.zeros((27,27))
    for k,w in enumerate(W0):
        a=idx.get(tuple(w+r))
        if a is not None:Q[a,k]=eps(r,w)
    return Q
# W overwritten by q=-3 basis in imported script. Reload signed root weights.
W0=np.array(C['weights'])
def gens(indices):
    out=[]
    for i in indices:
        for j in indices:
            if i>=j:continue
            E=rootmat(i,j);out.extend([(E+E.T)/2,1j*(E-E.T)/2])
    out.append(np.diag((W0[:,indices[0]]-W0[:,indices[1]])/4))
    if len(indices)==3:out.append(np.diag((W0[:,0]+W0[:,1]-2*W0[:,2])/(4*np.sqrt(3))))
    return out
def action(t):
    D=np.zeros((n-81,n-81),complex)
    for i in range(3,7):
        s=slice(sl(i).start-81,sl(i).stop-81);D[s,s]=t if i in [3,5] else -t.T
    s=slice(sl(7).start-81,sl(7).stop-81)
    D[s,s]=np.einsum('aij,bij->ab',T.conj(),np.array([t@u-u@t for u in T]))/3
    return D
# Here A and h from original vacuum; validate SU2 and SU3 generators stabilize them.
g2=gens([3,4]);g3=gens([0,1,2])
assert max(np.linalg.norm(t@v)+np.linalg.norm(t@A-A@t) for t in g2+g3 for v in h)<1e-9
cas2=sum(action(t)@action(t) for t in g2);cas3=sum(action(t)@action(t) for t in g3)
Y0=U.T@Mbase[81:,81:]@W
rows=[];selected=None
for pwr in [0,1,2,3,4,10]:
    p0=np.linalg.matrix_power(A,pwr) if pwr<10 else p
    D=portal(0,p0)
    vals=eig(-Y0,U.T@D[81:,81:]@W,right=False)
    for v in vals:
        if not np.isfinite(v) or abs(v.imag)>1e-7 or abs(v.real)>1e5:continue
        if any(a['pwr']==pwr and abs(a['coefficient']-v.real)<1e-6 for a in rows):continue
        M=Mbase+v.real*D
        N=null_space(M[81:,81:],rcond=1e-9);F=N@null_space(V[81:].conj().T@N,rcond=1e-9)
        row=dict(pwr=pwr,degree=pwr+4,coefficient=float(v.real),null=F.shape[1])
        if F.shape[1]==4:
            c2=np.linalg.eigvalsh(F.conj().T@cas2@F);c3=np.linalg.eigvalsh(F.conj().T@cas3@F)
            row.update(SU2Casimir=c2.tolist(),SU3Casimir=c3.tolist())
            if max(abs(c2-.75))<1e-7 and max(abs(c3))<1e-7:
                row['valid']=True;selected=(M.copy(),F.copy(),row)
        rows.append(row);print(json.dumps(row),flush=True)
    if selected:break
assert selected is not None
M,F,row=selected
# Qelectric = T3 + Y. Isolate neutral directions in Higgs doublets +/- hypercharge.
Yop=action(A);T3=action(g2[-1]);Higgs=[]
for q in [-3,3]:
    e,uu=eigh(F.conj().T@Yop@F);L=F@uu[:,abs(e-q)<1e-7]
    ev,uu=eigh(L.conj().T@T3@L);v=(L@uu[:,np.argmin(abs(ev+q/6))])
    assert np.linalg.norm((T3+Yop/6)@v)<1e-7
    Higgs.append(v)
# physical light H components, exact SM charge sector pairings of massless matter
em=np.diag(g2[-1]+A/6).real;matter=[]
for i in range(3):
    k=i//2;hid=3+2*k;part=slice(sl(hid).start-81,sl(hid).stop-81)
    old=M[sl(i),sl(i)];ids=np.where(np.linalg.norm(old,axis=0)<1e-9)[0]
    assert len(ids)==17
    a0=[]
    for q,v in zip([-3,3],Higgs):
        hv=v[part];Yuk=np.einsum('a,aij->ij',hv,H)*x[k];Yuk=Yuk[np.ix_(ids,ids)]
        blocks={}
        for c in [0,1/3,2/3,1]:
            ia=np.where(abs(em[ids]-c)<1e-8)[0];ib=np.where(abs(em[ids]+c)<1e-8)[0]
            B=Yuk[np.ix_(ia,ib)]
            blocks[str(c)]=dict(rank=int(np.linalg.matrix_rank(B,tol=1e-8)),singular_values=np.linalg.svd(B,compute_uv=False).tolist())
        a0.append(dict(q=q,H_component_norm=float(np.linalg.norm(hv)),blocks=blocks))
    matter.append(dict(family=i,neutral_Higgs_Yukawa=a0))
out=dict(rows=rows,chosen=row,matter=matter,scope='One light pair is tuned within supplied F-flat EFT portals; explicit SU2/SU3 Casimir check. Yukawa audit uses original restricted flavor superpotential and neutral components, no realistic CKM or physical mass prediction. No UV completion or naturalness proof.')
print(json.dumps(out),flush=True)
(root/'data/toe_20261201c_light_Higgs_SM_Yukawa.json').write_text(json.dumps(out,indent=2)+'\n')
