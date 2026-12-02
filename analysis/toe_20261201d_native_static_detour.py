"""Exact static-slice chiral-refinement gap detour using local anticommuting mass."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201d_native_Bloch_refinement.py'
exec(compile(f.read_text().split('rows=[]')[0],str(f),'exec'))
from scipy.linalg import eigvalsh
R=np.kron(np.eye(160),1j*g[3]@g5)
assert np.linalg.norm(R@R-np.eye(640),ord=np.inf)<1e-10
rows=[];eta=.5
for ax in range(3):
    for k in [np.zeros(3),np.eye(3)[ax]*np.pi/2,np.eye(3)[ax]*np.pi,np.ones(3)*np.pi,np.array([.7,-1.2,2.1])]:
        A,B=mats(ax,k,0.)
        assert max(np.linalg.norm(R@A+A@R,ord=np.inf),np.linalg.norm(R@B+B@R,ord=np.inf))<1e-9
        def gap(H):
            x=eigvalsh(H,subset_by_index=[319,320],check_finite=False);return float(min(abs(x)))
        ga,gb=gap(A),gap(B);a=min(ga,gb);M=float(max(abs(eigvalsh(A-B))))
        delta=min(.25,a/(2*max(M,1e-12)));bound=min(a/2,eta*np.sin(np.pi*delta))
        vals=[]
        for t in [0.,.125,.25,.375,.5,.5785,.5797688,.625,.75,.875,1.]:
            H=(1-t)*A+t*B;h=eta*np.sin(np.pi*t);x=gap(H);y=gap(H+h*R)
            assert abs(y-np.hypot(x,h))<1e-8
            vals.append(dict(t=t,raw=x,detour=y))
        row=dict(axis=ax,k=k.tolist(),endpoint_min=a,delta=delta,conditional_gap_bound=float(bound),sample_min=float(min(x['detour'] for x in vals)),values=vals)
        rows.append(row);print(json.dumps({k:v for k,v in row.items() if k!='values'}),flush=True)
out=dict(rows=rows,scope='Exact static anticommuting-mass detour gap formula H_detour²=H_linear²+eta² sin²(pi t)I. Conditional on endpoints gapped, finite range and gauge covariant for static spatial gauge fields. Breaks anticommutation with R during path; not a smooth all-frequency 4D refinement, not a local chiral measure theorem or global anomaly proof.')
(root/'data/toe_20261201d_native_static_detour.json').write_text(json.dumps(out,indent=2)+'\n')
