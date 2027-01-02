"""Direct linear ADM-symbol check of the same high-order compact-cone derivative.
Previous repo already establishes r=1 staggered tensor regulator. This tests
the family r>1, not nonlinear closure or derivation of ADM dynamics.
"""
from pathlib import Path
import json
import numpy as np
from packet_clock import rational_stencil,dispersion
def symbasis():
    out=[]
    for i in range(3):
        X=np.zeros((3,3));X[i,i]=1;out.append(X)
    for i,j in ((0,1),(0,2),(1,2)):
        X=np.zeros((3,3));X[i,j]=X[j,i]=1/np.sqrt(2);out.append(X)
    return np.array(out)
def main():
    S=symbasis();T=np.trace(S,axis1=1,axis2=2);A=np.eye(6)-.5*np.outer(T,T)
    Om=np.block([[np.zeros((6,6)),np.eye(6)],[-np.eye(6),np.zeros((6,6))]])
    rows=[]
    for r in range(1,6):
        a,_=rational_stencil(r)
        for L in (4,7,12):
            ki=2*np.pi*np.fft.fftfreq(L)
            K=np.stack(np.meshgrid(ki,ki,ki,indexing='ij'),axis=-1).reshape(-1,3)
            maxres=0.;maxfreq=0.;minred=1e99;count=0
            for k in K:
                d=2*dispersion(k/2,a);q=float(d@d)
                if q<1e-20:continue
                # M p = p d; C h = dᵀ h d − q tr h.
                md=np.einsum('aij,j->ia',S,d);cd=d@md-q*T
                # Fierz-Pauli potential q||h||²−2||h d||²
                # +2(tr h)dᵀh d−q(tr h)².
                u=d@md
                B=q*np.eye(6)-2*md.T@md+np.outer(T,u)+np.outer(u,T)-q*np.outer(T,T)
                H=np.block([[B,np.zeros((6,6))],[np.zeros((6,6)),A]])
                D=np.vstack((np.column_stack((cd[None,:],np.zeros((1,6)))),
                             np.column_stack((np.zeros((3,6)),md))))
                PB=D@Om@D.T
                assert np.linalg.matrix_rank(D,tol=1e-10)==4
                # exact preservation Cdot=d_i M_i; Mdot=0
                need=np.zeros((4,12));need[0,6:]=d@md
                rr=max(float(np.max(abs(PB))),float(np.max(abs(D@Om@H-need))),
                       float(np.max(abs(B@md.T))))
                # TT kernel of divergence and trace has dimension two.
                _,s,Vh=np.linalg.svd(np.vstack((md,T)))
                assert np.sum(s>1e-10)==4
                W=Vh[4:].T
                Ktt=W.T@A@W;Vtt=W.T@B@W
                assert np.max(abs(Ktt-np.eye(2)))<1e-11
                assert np.max(abs(Vtt-q*np.eye(2)))<1e-11
                ev=np.linalg.eigvalsh(Ktt@Vtt)
                f=float(np.max(abs(np.sqrt(ev)-np.sqrt(q))))
                maxres=max(maxres,rr);maxfreq=max(maxfreq,f);minred=min(minred,float(min(ev)));count+=1
            assert maxres<1e-10 and maxfreq<1e-10
            rows.append(dict(r=r,L=L,modes=count,constraint_rank=4,Poisson_rank=0,physical_pairs=2,maximum_closure_residual=maxres,maximum_TT_frequency_error=maxfreq,minimum_physical_frequency_squared=minred))
    out=dict(cases=rows,total_nonzero_modes=sum(r['modes']for r in rows),scope='Linear vacuum ADM comparator with staggered derivative substitution; supplied canonical fields, kinetic/potential and constraints. No nonlinear constraint closure, stress universality, interacting gravitational dynamics or derived Newton constant.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('TT nonzero modes',out['total_nonzero_modes'],'maxres',max(r['maximum_closure_residual']for r in rows))
if __name__=='__main__':main()
