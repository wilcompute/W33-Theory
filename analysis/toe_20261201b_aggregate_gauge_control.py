"""Aggregate hopping control: compare simultaneous equal drive to separately tuned onsite coupling."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201_split_code_square_gauge_phase.py'
s=f.read_text().split('rows=[]')[0]
exec(compile(s,str(f),'exec'))
# J is sum of all16 matched hopping coefficients; magnetic ratio K/J supplied for controlled comparison.
rows=[]
for scale in [1,1.3524988013104906,1.5593492062253487,1.9646568890601783]:
    K=3.;g=(96/91)*scale**3;h=.05*K;diag=-2*K*flux-2*link
    def apply(x):return diag*x-h*x[P].sum(0)-g*x[S].sum(0)
    op=LinearOperator((N,N),matvec=apply,dtype=float)
    ev,U=eigsh(op,k=12,which='SA',tol=1e-10,ncv=60);idx=np.argsort(ev);ev=ev[idx];U=U[:,idx]
    res=max(np.linalg.norm(apply(U[:,i])-ev[i]*U[:,i]) for i in range(len(ev)))
    row=dict(scale=scale,gOverJ=g,KOverJ=K,hOverK=.05,levels=(ev-ev[0]).tolist(),spread=float(ev[8]-ev[0]),gap=float(ev[9]-ev[8]),residual=float(res))
    rows.append(row);print(json.dumps(row),flush=True)
(root/'data/toe_20261201b_aggregate_gauge_control.json').write_text(json.dumps(dict(rows=rows,scope='Effective 2x2 square periodic Z3 gauge-Higgs Hamiltonian; K/J and electric h supplied, aggregate leading hopping coefficient from optimized equal positive drives. No full microscopic gauge simulation or thermodynamic phase claim.'),indent=2)+'\n')
