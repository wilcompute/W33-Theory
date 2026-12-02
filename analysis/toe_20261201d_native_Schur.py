"""Schur-complement refinement alternative and Brillouin boundary gap falsifier."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201d_native_Bloch_refinement.py'
exec(compile(f.read_text().split('rows=[]')[0],str(f),'exec'))
from scipy.linalg import eigh,solve
from scipy.optimize import minimize_scalar
rows=[]
def gap(H):
    n=H.shape[0];e=eigvalsh(H,subset_by_index=[n//2-1,n//2],check_finite=False)
    return float(min(abs(e))),bool(e[0]<0<e[1])
for ax in range(3):
    for k,om in [(np.zeros(3),0.),(np.eye(3)[ax]*np.pi/2,0.),(np.eye(3)[ax]*np.pi,0.),(np.array([.7,-1.2,2.1]),.6),(np.zeros(3),np.pi)]:
        H,B=mats(ax,k,om);A=H[:320,:320];C=H[:320,320:];D=H[320:,320:];dh,db=gap(D)
        row=dict(axis=ax,k=k.tolist(),omega=om,Dgap=dh,Dbalanced=db,finegap=gap(H)[0])
        if np.allclose(k,np.eye(3)[ax]*np.pi):
            z=minimize_scalar(lambda t:gap((1-t)*H+t*B)[0],bounds=(.45,.72),method='bounded',options=dict(xatol=1e-11))
            row.update(linear_min_gap=float(z.fun),linear_min_t=float(z.x))
        if dh>1e-8:
            E=solve(D,C.conj().T,assume_a='her');S=A-C@E;S=(S+S.conj().T)/2
            sg,sb=gap(S);L=np.eye(640,dtype=complex);L[:320,320:]=E.conj().T
            diag=np.block([[S,np.zeros_like(S)],[np.zeros_like(D),D]])
            assert np.linalg.norm(L@diag@L.conj().T-H,ord=np.inf)<1e-7
            # exact congruence path and simple lower bound via inverse triangular factor
            row.update(Sgap=sg,Sbalanced=sb,congruence_gap_bound=float(min(dh,sg)/(1+np.linalg.norm(E,2))**2))
            row['spectator_path_gaps']=[gap((1-t)*D+t*F)[0] for t in np.linspace(0,1,9)]
            row['coarse_difference_norm']=float(np.linalg.norm(S-B[:320,:320],2))
        rows.append(row);print(json.dumps(row),flush=True)
out=dict(rows=rows,scope='Free native doubled-cell Schur-complement homotopy. Exact congruence identity conditional on invertible D; S^-1 is compression of H^-1. No uniform all-momentum spectator flattening proof or equality of Schur operator to original coarse stencil. Boundary minimization is numerical.')
(root/'data/toe_20261201d_native_Schur.json').write_text(json.dumps(out,indent=2)+'\n')
