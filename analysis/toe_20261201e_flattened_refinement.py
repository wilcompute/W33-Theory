"""Spectral-flattened 4D refinement: endpoint angles, gap and obstruction to naive time-mass detour."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2';os.environ['OMP_NUM_THREADS']='2'
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201d_native_Bloch_refinement.py'
# reuse exact native matrices without repeating path search
src=f.read_text();exec(compile(src.split('# Exact transport paths')[0]+src[src.index('def mats('):src.index('rows=[]')],str(f),'exec'))
from scipy.linalg import eigh,svdvals,eigvalsh
from scipy.optimize import minimize
R=np.kron(np.eye(160),1j*g[3]@g5)
rows=[]
for ax in range(3):
    for k,omega in [(np.zeros(3),0.),(np.eye(3)[ax]*np.pi,0.),(np.eye(3)[ax]*np.pi,.2),(np.eye(3)[ax]*np.pi,-.2),(np.eye(3)[ax]*np.pi,np.pi),(np.array([.7,-1.2,2.1]),.6)]:
        A,B=mats(ax,k,omega);ea,U=eigh(A,check_finite=False);eb,V=eigh(B,check_finite=False)
        na=int(sum(ea>0));nb=int(sum(eb>0));assert na==nb==320
        s=float(min(svdvals(U[:,ea>0].conj().T@V[:,eb>0],check_finite=False)))
        AA=(U*np.sign(ea))@U.conj().T;BB=(V*np.sign(eb))@V.conj().T
        ev=eigvalsh((AA+BB)/2,subset_by_index=[319,320],check_finite=False);gap=float(min(abs(ev)));assert abs(s-gap)<1e-9
        row=dict(axis=ax,k=k.tolist(),omega=omega,endpoint_gap=float(min(min(abs(ea)),min(abs(eb)))),principal_overlap=s,flattened_mid_gap=gap)
        rows.append(row);print(json.dumps(row),flush=True)
# Search for failure of the constant static detour when temporal frequency is allowed.
def detgap(x):
    t,w=x;A,B=mats(0,np.array([np.pi,0,0]),w);H=(1-t)*A+t*B+.5*np.sin(np.pi*t)*R
    e=eigvalsh(H,subset_by_index=[318,321],check_finite=False);return float(min(abs(e)))
x=minimize(detgap,[.58,.45],method='Nelder-Mead',options=dict(maxiter=65,xatol=1e-8,fatol=1e-9))
out=dict(rows=rows,detour_search=dict(t=float(x.x[0]),omega=float(x.x[1]),gap=float(x.fun),success=bool(x.success)),scope='Free full 4D Bloch samples. Exact principal-angle formula for interpolation of spectrally flattened Hermitian endpoints. Finite numerical samples only; no uniform global gap or interacting measure. Time detour minimization is local numerical search.')
print(json.dumps(out['detour_search']),flush=True)
(root/'data/toe_20261201e_flattened_refinement.json').write_text(json.dumps(out,indent=2)+'\n')
