"""Native metric erasure algebra, transparent logical generators and exact loss law."""
import numpy as np,itertools as it,json
from scipy.linalg import eigh
from pathlib import Path
src=Path(__file__).with_name('toe_20261213_H27_quantum_links_metric.py').read_text()
exec(src.split('# Native exact single-erasure recovery')[1].split('rows=[]')[0].split('\n',1)[1])
E=enc.reshape(4096,2);assert np.linalg.norm(E.T@E-np.eye(2))<1e-12
X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1])
rows=[]
for count in [1,2,3]:
 for erased in it.combinations(range(4),count):
  keep=tuple(i for i in range(4) if i not in erased)
  A=enc.transpose(*erased,*keep,4).reshape(8**count,8**(4-count),2)
  R=np.einsum('epl,fpm->eflm',A,A.conj())
  diff=np.linalg.norm(R[:,:,0,0]-R[:,:,1,1]);cross=np.linalg.norm(R[:,:,0,1])
  correct=diff<1e-10 and cross<1e-10
  trace=float(np.sum(abs(eigh(R[:,:,0,0]-R[:,:,1,1],eigvals_only=True)))/2)
  rows.append(dict(erased=erased,correctable=bool(correct),KL_diagonal_difference=float(diff),KL_offdiagonal=float(cross),environment_trace_distance=trace))
  if count==1:
   W=A.transpose(1,2,0).reshape(512,16)*np.sqrt(8)
   for O in [X,Z]:
    L=W@np.kron(O,np.eye(8))@W.T
    # transparent: on each erasure Kraus branch, surviving operator acts
    # exactly as original logical generator, not merely after recovery.
    assert max(np.linalg.norm(L@a-a@O) for a in A)<1e-12
   assert np.linalg.norm(W.T@W-np.eye(16))<1e-12
# Weight-two exact Z exists for same partition; no X on either pair,
# since its complement perfectly distinguishes logical basis states.
A=enc.reshape(64,64,2)
R0=A[:,:,0]@A[:,:,0].T;R1=A[:,:,1]@A[:,:,1].T
assert np.linalg.norm(R0@R1)<1e-12
P0=R0;P1=8*R1
L=P0-P1
assert np.linalg.norm(L@A[:,:,0]-A[:,:,0])<1e-12 and np.linalg.norm(L@A[:,:,1]+A[:,:,1])<1e-12
# Joint loss independent flags across two blocks. Use every correctable
# erasure subset, including empty subset. Exact block survival polynomial.
counts=[1]+[sum(r['correctable'] and len(r['erased'])==k for r in rows) for k in [1,2,3]]+[0]
assert counts[1]==4
prob=[]
for p in [.001,.01,.05,.1,.2]:
 success=sum(n*p**k*(1-p)**(4-k) for k,n in enumerate(counts))
 prob.append(dict(p=p,one_block_success=success,two_block_success=success**2))
out=dict(erasure_rows=rows,correctable_subsets_by_size=counts,success_rows=prob,transparent_single_erasure_XZ=True,weight_two_Z_on_12=True,scope='Exact numerical KL and surviving-generator intertwining for native four octit metric code, all erased subsets through size3. Flagged adaptive Hamiltonian support and ideal logical gates, not local physical synthesis or autonomous noisy recovery; independent erasure model.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_metric_erasure_transparency.json').write_text(json.dumps(out,indent=2))
