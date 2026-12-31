"""Dimerized exchange domain wall: declared phase compensation vs bare swap."""
import numpy as np,json
from scipy.linalg import schur
def L(a,shift,bare=False):
    N=len(a);U=np.zeros((2*N,2*N),complex)
    for j,t in enumerate(a):
        idx=[(2*j+shift)%(2*N),(2*j+shift+1)%(2*N)]
        H=np.array([[np.cos(t),1j*np.sin(t)],[1j*np.sin(t),np.cos(t)]])
        U[np.ix_(idx,idx)]=H*(np.exp(-1j*t) if bare else 1)
    return U
def pred(a,b,j0):
    N=len(a);z=np.zeros(2*N,complex);z[2*j0]=1.
    for j in range(j0,N-1):
        z[2*(j+1)]=-np.sin(a[j]/2)/np.cos(a[j+1]/2)/np.tan(b[j]/2)*z[2*j]
    for j in range(j0-1,-1,-1):
        z[2*j]=-np.cos(a[j+1]/2)*np.tan(b[j]/2)/np.sin(a[j]/2)*z[2*(j+1)]
    return z/np.linalg.norm(z)
def main():
    cases=[]
    for A,B in [(.35,1.05),(.5,.8),(.6,1.2),(.2,1.35)]:
        for half in [8,16,32,64]:
            # strong a on left, weak a on right, b complementary
            a=np.repeat([B,A],half);b=np.repeat([A,B],half);N=len(a)
            H=L(a/2,0);V=H@L(b,1)@H
            H0=L(a/2,0,True);W=np.exp(1j*(A+B))*H0@L(b,1,True)@H0
            G=np.diag(np.tile([1,-1],N))
            ch=float(np.linalg.norm(G@V@G-V.conj().T,ord=2))
            barech=float(np.linalg.norm(G@W@G-W.conj().T,ord=2))
            z=pred(a,b,half)
            r=float(np.linalg.norm((V-np.eye(2*N))@z))
            br=float(np.linalg.norm((W-np.eye(2*N))@z))
            # defect localized phase: norm of exact bare eigenphases in bulk gap
            E,U=schur(W,output='complex');ph=np.angle(np.diag(E));gap=B-A
            sel=np.where(abs(ph)<gap-1e-6)[0]
            eig=[{'phase':float(ph[k]),'IPR':float(np.sum(abs(U[:,k])**4)),'overlap_with_compensated':float(abs(np.vdot(z,U[:,k]))**2)} for k in sel]
            p=np.angle(np.diag(schur(V,output='complex')[0]));small=np.sort(abs(p))[:2]
            assert ch<1e-12
            # compensated approximate zero mode exponentially localized, defect modes opposite ends
            decay=np.tan(A/2)/np.tan(B/2)
            assert r < 6*decay**(half-1)+1e-14
            # exact bound for bare operator commutator via two layers defect phase
            assert barech>1e-3
            imag=np.cos(a[half]/2)**2*np.cos(b[half-1])*np.sin(b[half]-b[half-1])
            assert abs(W[2*half,2*half].imag-imag)<1e-13 and abs(imag)>1e-3
            # bare operator still has polarized uniform exact bare eigenvalue one (centered phase A+B)
            assert np.linalg.norm(W@np.ones(2*N)/np.sqrt(2*N)-np.exp(1j*(A+B))*np.ones(2*N)/np.sqrt(2*N))<1e-12
            cases.append({'a':A,'b':B,'half':half,'decay':decay,'compensated_chiral_residual':ch,'bare_chiral_residual':barech,'bare_interface_diagonal_imaginary':float(imag),'predicted_mode_residual':r,'bare_residual_same_mode':br,'compensated_min_abs_phases':small.tolist(),'bare_gap_eigenstates':eig,'bare_min_abs_phase':float(np.min(abs(ph)))})
    assert all(r['predicted_mode_residual']<1e-7 for r in cases if r['half']==64)
    print(json.dumps({'status':'pass','cases':cases},indent=2))
if __name__=='__main__':main()
