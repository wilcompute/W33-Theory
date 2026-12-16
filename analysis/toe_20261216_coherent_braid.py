"""Compile a four-qubit interferometer for an A2 braid. No relative phase oracle."""
import numpy as np,json
from pathlib import Path
from toe_20261216_braid_phase import P,W
import toe_20261216_adjoint_switch as e
root=Path(__file__).parent

def step(a,b,ctrl,target,lift):
    x=a if not ctrl else e.opp[a]
    y=b if not target else e.opp[b]
    if lift:
        p=int((P[a,b]-(1+2*ctrl)*e.dot[a,b])%4)
        return target^(p//2),p
    return int(W[x,y]!=min(W[x,y],e.opp[W[x,y]])),int(P[x,y])

def reference(inp,lift,order):
    bits=list(inp)
    labels=[0,0,1]
    phase=0
    for i in order:
        a,b=labels[i:i+2]
        z,p=step(a,b,bits[i],bits[i+1],lift)
        bits[i:i+2]=[z,bits[i]]
        labels[i:i+2]=[min(W[a,b],e.opp[W[a,b]]),a]
        phase+=p
    return labels,bits,phase%4

def compile_body(lift):
    # q[0] selects the order. q[1..3] store orientations or quadratures.
    g=['h q[0];']
    for branch,order in enumerate([[0,1,0],[1,0,1]]):
        if branch==0:g.append('x q[0];')
        lines=[0,0,1]
        for i in order:
            a,b=lines[i:i+2]
            j,k=i+1,i+2
            y=[step(a,b,u,0,lift)[0] for u in (0,1)]
            angles=[0]*8
            for u in range(2):
                for v in range(2):
                    d,p=step(a,b,u,v,lift)
                    assert d==y[u]^v
                    angles[1+2*u+4*v]=p
            # Walsh synthesis of a controlled diagonal, up to one global phase.
            for mask in range(1,8):
                c=sum((-1)**((x&mask).bit_count())*angles[x] for x in range(8))
                if c%16==0:continue
                qubits=[h for k0,h in enumerate([0,j,k]) if mask>>k0&1]
                t=qubits[-1]
                chain=[f'cx q[{h}],q[{t}];' for h in qubits[:-1]]
                g+=chain+[f'rz({-c*np.pi/8:.17f}) q[{t}];']+chain[::-1]
            if y[0]:g.append(f'cx q[0],q[{k}];')
            if y[1]!=y[0]:g.append(f'ccx q[0],q[{j}],q[{k}];')
            g.extend([f'cx q[{k}],q[{j}];',f'ccx q[0],q[{j}],q[{k}];',f'cx q[{k}],q[{j}];'])
            lines[i:i+2]=[min(W[a,b],e.opp[W[a,b]]),a]
        if branch==0:g.append('x q[0];')
    return g+['h q[0];']

def run():
    import qiskit
    from qiskit.quantum_info import Operator
    data={}
    for lift in [False,True]:
        name='sheet' if lift else 'orientation'
        stem=root/f'toe_20261216_{name}.qasm'
        src=['OPENQASM 2.0;','include "qelib1.inc";','qreg q[4];','creg c[1];']
        stem.write_text('\n'.join(src+compile_body(lift)+['measure q[0] -> c[0];'])+'\n')
        qc=qiskit.qasm2.load(str(stem)).remove_final_measurements(inplace=False)
        U=Operator(qc).data[:,::2]
        expected=np.zeros_like(U)
        for col in range(8):
            inp=[(col>>j)&1 for j in range(3)]
            for path,order in enumerate([[0,1,0],[1,0,1]]):
                labels,bits,p=reference(inp,lift,order)
                if not path:first=labels
                assert labels==first
                out=sum(x<<(k+1) for k,x in enumerate(bits))
                for h in range(2):expected[out+h,col]+=(1j**p)*(-1)**(h*path)/2
        phase=np.vdot(expected,U)/8
        err=float(np.linalg.norm(U-phase*expected))
        assert err<1e-10 and abs(abs(phase)-1)<1e-10
        probs=(abs(U[1::2])**2).sum(axis=0)
        assert abs(probs[0]-int(not lift))<1e-10
        data[name]=dict(error=err,p1=probs.tolist(),counts=dict(qc.count_ops()),depth=qc.depth())
    return data
if __name__=='__main__':
    d=run()
    print(d)
    Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=2)+'\n')
