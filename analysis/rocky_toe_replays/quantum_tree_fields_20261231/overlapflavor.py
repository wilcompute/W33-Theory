"""Deterministic six-ray E6 spare-set and local tree overlap controls."""
import numpy as np,json
from itertools import product,combinations
from pathlib import Path
w=np.exp(2j*np.pi/3); r=np.arange(3)
rays=np.array([w**((p*r*r+k*r)%3)/np.sqrt(3) for p,k in product([1,2],range(3))])
def Y(h):
    a,b,c=h
    return np.array([[9*a,c,b],[c,9*b,a],[b,a,9*c]])
D=np.diag([1/256,1/16,1])
Dy=1/16
# Prior Pass13176 targets retained solely as held-out comparator.
target=np.array([7e-6,.0036,9.5e-4,.019,.013,.225,.041,.0037,3.e-5])
keys=['ut','ct','db','sb','bt','us','cb','ub','absJ']
def calc(up,down):
    U,s,_=np.linalg.svd(up);V,t,_=np.linalg.svd(down)
    if s[-1]<=1e-10*s[0] or t[-1]<=1e-10*t[0]:return None
    if min(np.abs(np.diff(s))/s[0])<1e-9 or min(np.abs(np.diff(t))/t[0])<1e-9:return None
    C=U[:,::-1].conj().T@V[:,::-1];J=np.imag(C[0,0]*C[1,1]*C[0,1].conj()*C[1,0].conj())
    row=np.array([s[2]/s[0],s[1]/s[0],t[2]/t[0],t[1]/t[0],t[0]/s[0],abs(C[0,1]),abs(C[1,2]),abs(C[0,2]),abs(J)])
    row[row<1e-12]=0.
    if abs(J)<1e-12:J=0.
    return row,J
def summary(arr):
    arr=np.array(arr)
    inside=(arr>=target/3)&(arr<=target*3)
    score=inside.sum(1)
    return dict(cases=len(arr),range=dict(zip(keys,np.array([arr.min(0),arr.max(0)]).T.tolist())),factor3_hist=np.bincount(score,minlength=10).tolist(),best_factor3=int(score.max()),positive_absJ=int((arr[:,-1]>1e-10).sum()),all9=int((score==9).sum()))
def ray_scan(coeff0,coeff1,label,allrays=rays,rhos=(1.,1/16,1/8)):
    # Three E6 27s with two 5bar slots per 5: same local cubic
    # tensor for all sectors, independent choices of the six actual rays.
    # Both supplied height scales (1/16 or 1/8) are fixed, not optimized.
    A=np.array([Y(h)*coeff0 for h in allrays])
    B=np.array([Y(h)*coeff1 for h in allrays])
    U=[D@a@D for a in A]
    rows=[]
    for rho in rhos:
        vals=[];js=[];degenerate=0;alignment=[];ind=[]
        for i,j in product(range(len(allrays)),repeat=2):
            H=np.concatenate([A[i]@D,rho*B[j]@D],axis=1)
            Q=np.linalg.qr(H.conj().T,mode='complete')[0][:,3:]
            assert np.max(abs(H@Q))<1e-13
            for k,l in product(range(len(allrays)),repeat=2):
                down=D@np.concatenate([A[k]@D,B[l]@D],axis=1)@Q/np.sqrt(2)
                if np.linalg.norm(down)<1e-12:
                    degenerate+=len(allrays);continue
                sv=np.linalg.svd(down,compute_uv=False)
                if sv[-1]<=1e-10*sv[0]:
                    degenerate+=len(allrays);continue
                for m,up in enumerate(U):
                    rez=calc(up,down)
                    if rez is None:degenerate+=1;continue
                    row,jv=rez;vals.append(row);js.append(jv);ind.append([i,j,k,l,m])
        ar=np.array(vals);base=summary(ar);base.update(rho=rho,zero_rank_deficient_or_degenerate=degenerate,sign_pos=int((np.array(js)>1e-10).sum()),sign_neg=int((np.array(js)<-1e-10).sum()))
        # nearest only diagnostic after enumeration, not proposed model
        d=np.linalg.norm(np.log(np.maximum(ar,1e-50)/target),axis=1)
        ix=np.flatnonzero(d<=d.min()+1e-7)[0]
        base.update(all9_indices=[ind[v] for v in np.flatnonzero(((ar>=target/3)&(ar<=target*3)).all(1))],all9_values=[dict(zip(keys,ar[v].tolist())) for v in np.flatnonzero(((ar>=target/3)&(ar<=target*3)).all(1))],nearest_indices=ind[ix],nearest_values=dict(zip(keys,ar[ix].tolist())),nearest_log_distance=float(d[ix]))
        rows.append(base)
    return dict(label=label,rows=rows)
# Fermionic tree state Gram computed with actual six edge coordinates.
V=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
edges=list(combinations(range(4),2)); E=np.array([V[i]-V[j] for i,j in edges]).T
star=[edges.index((0,i)) for i in (1,2,3)]
opp=[next(j for j,f in enumerate(edges) if not set(f)&set(edges[i])) for i in star]
U0=np.linalg.qr(E.T)[0]
def basis(e):
    z=np.ones(6);z[e]=2
    return np.linalg.qr((E*np.sqrt(z)).T)[0]
def h(e):
    z=np.ones(6);z[e]=2;B=E*np.sqrt(z)
    return -B.T@B
def step(e,t):
    s,U=np.linalg.eigh(h(e))
    return (U*np.exp(-1j*s*t))@U.T
def gram(A,B):
    return np.array([[np.linalg.det(a.conj().T@b) for b in B] for a in A])
def record(t,ordered):
    if ordered:
        # Coherent adjacent-edge ordered history, orientation set by offered 3-cycle.
        A=[step(star[(j+1)%3],t)@step(star[j],t)@U0 for j in range(3)]
        B=[step(opp[(j+1)%3],t)@step(opp[j],t)@U0 for j in range(3)]
    else:
        A=[step(j,t)@U0 for j in star];B=[step(j,t)@U0 for j in opp]
    return gram(A,A),gram(A,B)
def lepton_escape(A,B,allrays,choices,rho):
    # Reuse exact heavy nullspace and quark masses from passed finite hypotheses.
    X=np.array([Y(h)*A for h in allrays]);YB=np.array([Y(h)*B for h in allrays])
    pairs=list(product(range(len(allrays)),repeat=2))
    targetl=np.array([2.8e-4,.0588,1.6,.307/.693,.561/.439,.022,.0296])
    keyl=['etau','mutau','taub','t12','t23','s13','gap']
    out=[]
    for i,j,k,l,m in choices:
        H=np.concatenate([X[i]@D,rho*YB[j]@D],axis=1)
        Q=np.linalg.qr(H.conj().T,mode='complete')[0][:,3:]
        down=D@np.concatenate([X[k]@D,YB[l]@D],axis=1)@Q/np.sqrt(2)
        db=np.linalg.svd(down,compute_uv=False)[0]
        tables=np.array([(D@np.concatenate([X[a]@D,YB[b]@D],axis=1)@Q).T/np.sqrt(2) for a,b in pairs])
        U,s,_=np.linalg.svd(tables)
        vals=np.array([s[:,2]/s[:,0],s[:,1]/s[:,0],s[:,0]/db]).T
        # Separate right Majorana ray, same six+three finite set.
        neutr=[];spec=[];ind=[]
        for a,M in enumerate(X):
            Major=D@M@D
            mat=tables@np.linalg.solve(Major,tables.swapaxes(1,2))
            u,sn,_=np.linalg.svd(mat);neutr.extend(u);spec.extend(sn);ind.extend([(a,p) for p in pairs])
        neutr=np.array(neutr);spec=np.array(spec)**2
        P=abs(U[:,None,:,::-1].conj().swapaxes(-1,-2)@neutr[None,:,:,::-1])**2
        with np.errstate(divide='ignore',invalid='ignore'):
            obs=np.stack([P[:,:,0,1]/P[:,:,0,0],P[:,:,1,2]/P[:,:,2,2],P[:,:,0,2],np.broadcast_to((spec[:,1]-spec[:,2])/(spec[:,0]-spec[:,2]),P.shape[:2])],axis=-1)
        rr=np.concatenate([np.broadcast_to(vals[:,None,:],obs.shape[:2]+(3,)),obs],axis=2)
        valid=np.isfinite(rr).all(-1)
        valid &= (np.min(abs(np.diff(s,axis=1))/s[:,:1],axis=1)[:,None]>1e-9)&(np.min(abs(np.diff(spec,axis=1))/np.maximum(spec[:,:1],1e-300),axis=1)[None,:]>1e-9)
        matches=((rr>=targetl/3)&(rr<=targetl*3)).sum(-1)
        good=np.argwhere(valid&(matches==7))
        d=np.linalg.norm(np.log(np.maximum(rr,1e-50)/targetl),axis=-1)
        d[~valid]=np.inf
        t,p=np.argwhere(d<=d.min()+1e-7)[0]
        out.append(dict(quark_indices=[i,j,k,l,m],cases=int(valid.sum()),all7=len(good),best_factor3=int(matches[valid].max()),nearest_indices=[pairs[t],ind[p]],nearest_values=dict(zip(keyl,rr[t,p].tolist())),nearest_distance=float(d[t,p]),all7_indices=[[pairs[t],ind[p]] for t,p in good]))
    return out
def main():
    out=[]
    out.append(ray_scan(np.ones((3,3)),np.ones((3,3)),'bare six rays'))
    C0=gram([basis(i) for i in star],[basis(i) for i in star]);C1=gram([basis(i) for i in star],[basis(i) for i in opp])
    # Align arbitrary QR signs by overlap against common reference.
    bases=[basis(i) for i in range(6)]
    bases=[b@np.diag([np.sign(np.linalg.det(U0.T@b)),1,1]) for b in bases]
    C0=gram([bases[i] for i in star],[bases[i] for i in star]);C1=gram([bases[i] for i in star],[bases[i] for i in opp])
    assert np.ptp(np.diag(C0))<1e-12 and np.ptp(C0[~np.eye(3,dtype=bool)])<1e-12
    out.append(ray_scan(C0,C1,'static geometric overlap'))
    # One time derived from supplied unweighted gap16 (quarter-period).
    t=np.pi/32
    A,B=record(t,False)
    assert max(np.max(abs(A.imag)),np.max(abs(B.imag)))<1e-12
    out.append(ray_scan(A,B,'synchronous quench overlap'))
    A,B=record(t,True)
    Ar,Br=record(-t,True)
    assert np.max(abs(Ar-A.conj()))<1e-12 and np.max(abs(Br-B.conj()))<1e-12
    assert abs(np.imag(A[0,1]*A[1,2]*A[2,0]))>1e-8
    out.append(ray_scan(A,B,'ordered geometric record overlap'))
    # A distinct route: relax six-ray vacuum to coordinate rays (allow full
    # sparsity and family-selection zeros, which ordinary vacuum rejects).
    # Still a finite categorical search rather than fitting continuous heights.
    aa=np.vstack([rays,np.eye(3)])
    out.append(ray_scan(A,B,'ordered records + coordinate ray escape',aa,(1/16,1/8)))
    # Check the full reverse-history sign theorem independently on the original
    # 6-ray set; absolute data are invariant after conjugate relabeling.
    reverse=ray_scan(Ar,Br,'time-reversed ordered records',rays,(1/8,))
    assert np.allclose(reverse['rows'][0]['range']['absJ'],out[3]['rows'][2]['range']['absJ'],atol=1e-12)
    assert reverse['rows'][0]['sign_pos']==out[3]['rows'][2]['sign_neg']
    assert reverse['rows'][0]['sign_neg']==out[3]['rows'][2]['sign_pos']
    out.append(reverse)
    # Full conjugate ray set summed, hence equal signed nonzero J pairs
    for row in out:
        for r in row['rows']:
            print(row['label'],r['rho'],r['best_factor3'],r['all9'],r['nearest_log_distance'],r['sign_pos'],r['sign_neg'],flush=True)
    lep=lepton_escape(A,B,aa,out[4]['rows'][1]['all9_indices'],1/8)
    print('lepton_escape',[(l['all7'],l['best_factor3']) for l in lep])
    obj=dict(lepton_escape=lep,target=dict(zip(keys,target.tolist())),q=Dy,depth=[2,1,0],models=out,
       static_overlap_A=C0.tolist(),static_overlap_B=C1.tolist(),time=t,
       ordered_gram_A_real=A.real.tolist(),ordered_gram_A_imag=A.imag.tolist(),
       ordered_gram_B_real=B.real.tolist(),ordered_gram_B_imag=B.imag.tolist(),
       bargmann=dict(forward=float(np.angle(A[0,1]*A[1,2]*A[2,0])),reverse=float(np.angle(Ar[0,1]*Ar[1,2]*Ar[2,0]))))
    Path(__file__).with_suffix('.json').write_text(json.dumps(obj,indent=2)+'\n')
if __name__=='__main__':main()
