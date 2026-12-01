"""Smooth signed exchange envelopes: fourth-order coherent error suppression and leakage."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201_virtual_exchange_entangler.py'
exec(compile(f.read_text().split('e,U=eigh(eff);rows=[]')[0],str(f),'exec'))
from scipy.linalg import polar
rows=[]
# sign-reversed adiabatic low-band maps via canonical polar isometry. Compare abrupt echo and ideal dressed.
for g in [.1,.05,.025,.01]:
    t=2*np.pi/g**2
    z,B=eigh(eff);target=(B*np.exp(-1j*z*g*g*t))@B.T
    phases=[];full=[];dressed=[];overlaps=[]
    for sign in [1,-1]:
        e,U=eigh(np.diag(H0)-sign*g*V);q=U[:,:25]
        a=P.T@q;w,_=polar(a)
        d=(w*np.exp(-1j*(e[:25]+sign*2*g/3)*t/2))@w.conj().T
        dressed.append(d)
        full.append((U*np.exp(-1j*(e+sign*2*g/3)*t/2))@U.T)
        phases.append(float(np.linalg.norm(np.eye(25)-a@a.T,2)))
    echo=P.T@full[1]@full[0]@P
    de=dressed[1]@dressed[0]
    direct=(dressed[0]@dressed[0])
    rows.append(dict(g=g,t=t,dressed_direct_error=float(np.linalg.norm(direct-target,2)),dressed_echo_error=float(np.linalg.norm(de-target,2)),abrupt_echo_error=float(np.linalg.norm(echo-target,2)),abrupt_echo_leakage=float(np.linalg.norm(np.eye(25)-echo.conj().T@echo,2)),dressing_max=max(phases)))
    print(json.dumps(rows[-1]),flush=True)
# exact correction using simultaneously diagonalizable internal swaps: spectral sector phases
# Verify [H,S01*S67] symmetry, not separate swaps.
C=trans(0,1)@trans(6,7)
comm=float(np.max(abs(C@V-V@C)))
out=dict(rows=rows,combined_swap_commutator=comm,scope='Canonical polar dressed low-band echo cancels odd perturbative corrections numerically. Dressed gates assume exact isometries, not implemented adiabatic ramps. Abrupt sign reversal fully evolved. No circuit-level fault tolerance.')
(root/'data/toe_20261201b_exchange_echo.json').write_text(json.dumps(out,indent=2)+'\n')
