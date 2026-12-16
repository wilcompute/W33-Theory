"""Independent OpenQASM 2 parser and density-matrix replay including reset."""
import qiskit,json,numpy as np
from qiskit.quantum_info import DensityMatrix,Kraus
from pathlib import Path
root=Path(__file__).parent

def noisy(qc,p):
    rho=DensityMatrix.from_int(0,2**4)
    for step in qc.data:
        ids=[qc.find_bit(q).index for q in step.qubits]
        rho=rho.evolve(step.operation,qargs=ids)
        if step.operation.name=='reset' or not p:continue
        d=2**len(ids)
        errors=[np.sqrt(1-p)*np.eye(d)]
        for r in range(d):
            for s in range(d):
                K=np.zeros((d,d));K[r,s]=np.sqrt(p/d)
                errors.append(K)
        rho=rho.evolve(Kraus(errors),qargs=ids)
    return rho.probabilities([2,1]).tolist()

def run():
    data={'version':qiskit.__version__}
    ref=json.loads((root/'toe_20261216_exchange_demo.json').read_text())
    for name in ['raw','lifted','lifted_fault']:
        raw=qiskit.qasm2.load(str(root/f'toe_20261216_{name}.qasm'))
        qc=raw.remove_final_measurements(inplace=False)
        probs=noisy(qc,0)
        target=ref[name.split('_')[0]]['tests'][int('fault' in name)]['prob_ab']
        assert np.max(np.abs(np.array(target)-probs))<1e-11
        data[name]=dict(ideal_ab=probs,depth=qc.depth(),operations=dict(qc.count_ops()),
                  depolarization={str(p):noisy(qc,p) for p in [.001,.005,.01]})
    return data
if __name__=='__main__':
    result=run()
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
