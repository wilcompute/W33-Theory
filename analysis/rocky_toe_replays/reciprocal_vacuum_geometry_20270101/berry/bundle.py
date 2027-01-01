"""Wilczek-Zee curvature of native charge-four doublet; sevenfold lift."""
import itertools as it,json
from pathlib import Path
import numpy as np
from scipy.linalg import hadamard,expm
from cayley_u1 import matrices
from orbit import ext,lie,cd,sign
from fractions import Fraction

def main():
    _,H,num,_,_=matrices()
    A=hadamard(8)/np.sqrt(8)
    rows=list(it.combinations(range(8),4)); masks=[sum(1<<(7-i) for i in s) for s in rows]
    C=ext(A,4); H=C.T@H[np.ix_(masks,masks)]@C
    assert cd(H,np.rint(H.real))<1e-12
    H=np.rint(H.real).astype(int)
    cols=[]
    for use in (True,False):
        sel=[i for i,s in enumerate(rows) if (0 in s)==use]
        w,v=np.linalg.eigh(H[np.ix_(sel,sel)])
        assert abs(w[0]+24)<1e-12 and w[1]>-24
        col=np.zeros(70,int);col[sel]=np.rint(v[:,0]*np.sqrt(28)).astype(int)
        assert col@col==28 and np.array_equal(H@col,-24*col)
        cols.append(col)
    B=np.array(cols).T
    assert np.array_equal(B.T@B,28*np.eye(2))
    # Complete 64 one-body matrix projection with integer data.
    expectations={}
    for i,j in it.product(range(8),repeat=2):
        E=np.zeros((8,8),int);E[i,j]=1;P=B.T@lie(E,4)@B
        expected=np.diag([28,0]) if i==j==0 else (np.diag([12,16]) if i==j else np.zeros((2,2),int))
        assert np.array_equal(P,expected)
        expectations[i,j]=P
    # For any traceless anti-Hermitian generator, projected connection i(a0-mean a).
    # Check all 63 su8 generators and all 1953 curvature components against
    # projected one-body commutators; no off-diagonal transitions.
    basis=[]
    for i,j in it.combinations(range(8),2):
        E=np.zeros((8,8),complex);E[i,j]=1
        basis.extend([E-E.T,1j*(E+E.T)])
    for i in range(1,8):
        d=np.zeros(8);d[:i]=1;d[i]=-i;basis.append(1j*np.diag(d))
    V=B/np.sqrt(28); vecs=[lie(x,4)@V for x in basis]; proj=[V.T@x for x in vecs]
    curv=np.zeros((63,63,2,2),complex);max_res=0
    for i,j in it.combinations(range(63),2):
        # Curvature of projected frame using dV^dagger(1-P) wedge dV.
        X=vecs[i]-V@proj[i];Y=vecs[j]-V@proj[j]
        F=X.conj().T@Y-Y.conj().T@X
        br=basis[i]@basis[j]-basis[j]@basis[i]
        # anti-Hermitian generator commutator, traceless.
        expected=-br[0,0]*np.diag([4/7,-4/7])
        max_res=max(max_res,cd(F,expected));curv[i,j]=F;curv[j,i]=-F
    assert max_res<1e-12
    assert np.linalg.matrix_rank(curv[:,:,0,0],tol=1e-9)==14
    # Closed SU2 meridian -> latitude circle -> reverse meridian in (0,1)
    # U(theta,phi)=[[cos theta,-sin theta exp(-i phi)],[sin theta exp(i phi),cos theta]].
    # Gauge-invariant Wilson overlaps of exact instantaneous eigenvectors.
    loop=[]
    def U(theta,phi):
        W=np.eye(8,dtype=complex);s=np.sin(theta);c=np.cos(theta)
        W[:2,:2]=[[c,-s*np.exp(-1j*phi)],[s*np.exp(1j*phi),c]]
        return W
    # sparse exterior update special SU2 avoids expensive determinant enumeration
    def R(theta,phi):
        W=U(theta,phi)
        out=np.eye(70,dtype=complex)
        index={s:i for i,s in enumerate(rows)}
        for j,s in enumerate(rows):
            if (0 in s)==(1 in s):continue
            i=0 if 0 in s else 1;k=1-i
            t=tuple(sorted([k if z==i else z for z in s]))
            out[j,j]=W[i,i];out[index[t],j]=W[k,i]
        return out
    for theta in (0.2,0.5,0.8,1.0):
        paths=[(t,0)for t in np.linspace(0,theta,10)]+[(theta,p)for p in np.linspace(0,2*np.pi,257)[1:]]+[(t,2*np.pi)for t in np.linspace(theta,0,10)[1:]]
        phases=np.eye(2,dtype=complex)
        old=V
        # polar overlap unitaries implement discrete parallel transport.
        for a,b in paths:
            new=R(a,b)@V
            M=new.conj().T@old
            u,s,vh=np.linalg.svd(M)
            phases=(u@vh)@phases
            old=new
        target=np.diag(np.exp(-1j*2*np.pi*np.sin(theta)**2*np.array([4/7,-4/7])))
        err=cd(phases,target)
        assert err<.001
        loop.append({'theta':theta,'wilson_phase':[float(x)for x in np.angle(np.diag(phases))],'residual':err})
    # Explicit generator of pi2(total orbit): disk filling the stabilizer
    # loop diag(exp(-7i phi),exp(i phi),...,exp(i phi)).
    # Seven SU(2) discs multiply; all columns at r=0 independent of phi.
    # At r=1 the ground projectors are constant, with nontrivial line winding.
    # A discrete Berry-flux calculation uses native 70D charge-four vectors,
    # not the stabilizer character formula alone.
    index={s:i for i,s in enumerate(rows)}
    pair_indices={}
    for k in range(1,8):
        singles=[(j,s) for j,s in enumerate(rows) if 0 in s and k not in s]
        source=[];dest=[];sgn=[]
        for j,s in singles:
            t=[k if z==0 else z for z in s]
            source.append(j);dest.append(index[tuple(sorted(t))]);sgn.append(sign(t))
        both=[j for j,s in enumerate(rows) if 0 in s and k in s]
        pair_indices[k]=(np.array(source),np.array(dest),np.array(sgn),np.array(both))
    def filled_disk(r,phi):
        work=V.astype(complex).copy();n=np.eye(8,dtype=complex)[:,0]
        a=r*np.exp(-1j*phi); b=np.sqrt(max(0,1-r*r))
        for k in range(1,8):
            # determinant-one plane transform [[a,-b],[b,a*]]
            src,dst,sgn,both=pair_indices[k]
            u=work[src].copy();v=work[dst].copy()
            work[src]=a*u-b*sgn[:,None]*v
            work[dst]=b*sgn[:,None]*u+a.conjugate()*v
            x,y=n[0],n[k];n[0]=a*x-b*y;n[k]=b*x+a.conjugate()*y
        return n,work
    flux_results=[]
    for nr,nphi in ((17,96),(33,192)):
        coords=np.linspace(0,np.pi/2,nr)
        ns=np.empty((nr,nphi,8),complex); ws=np.empty((nr,nphi,70,2),complex)
        for i,t in enumerate(coords):
            for j,p in enumerate(np.arange(nphi)*2*np.pi/nphi):
                ns[i,j],ws[i,j]=filled_disk(np.sin(t),p)
        # Orient each cell radial then angular.
        def flux(arr):
            angular=np.sum(arr.conj()*np.roll(arr,-1,axis=1),axis=2)
            radial=np.sum(arr[:-1].conj()*arr[1:],axis=2)
            b=radial*angular[1:]*np.roll(radial,-1,axis=1).conj()*angular[:-1].conj()
            f=np.angle(b)
            return (float(f.sum()/(2*np.pi)),float(np.min(np.abs(angular))),float(np.min(np.abs(radial))),float(np.max(np.abs(f))))
        cN=flux(ns); c1=flux(ws[:,:,:,0]);c2=flux(ws[:,:,:,1])
        assert np.allclose([cN[0],c1[0],c2[0]],[-7,-4,4],atol=1e-7)
        flux_results.append({'mesh':[nr,nphi],'carrier':cN,'ground1':c1,'ground2':c2})
    # Winding weights on a stabilizer loop V7=e^{i alpha} I7, U0=e^{-7i alpha}.
    # n-line winds -7; ground lines wind -4,+4 (in this convention).
    # Fibration to CP7, pullback of Hopf n-line is seventh multiple.
    data={'one_body_checks':64,'curvature_components':1953,'curvature_residual':max_res,
          'curvature_rank':14,'orbit_dimension':48,'orbit_stabilizer':'U1 x G2',
          'ground_charge':4,'berry_weights':[str(Fraction(4,7)),str(Fraction(-4,7))],
          'stabilizer_winding':{'carrier_line':-7,'ground_lines':[-4,4]},
          'Chern_magnitudes':[4,4],'determinant_line_trivial':True,'loop_controls':loop,'sphere_flux':flux_results}
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print('PASS:',data)
if __name__=='__main__':main()
