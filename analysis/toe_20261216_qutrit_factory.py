"""Five active parity wires, one recycled injection ancilla, leakage-aware density simulation."""
import numpy as np
import json
from pathlib import Path

def sequence():
    return json.loads(Path(__file__).with_name('toe_20261216_burst_factory.json').read_text())['toggles']

def circuit(seq):
    lines=['OPENQASM 2.0;','include "qelib1.inc";','qreg q[6];','creg m[1];','creg check[4];']
    lines += [f'h q[{i}];' for i in range(5)]
    for g,ctrl in enumerate(seq):
        lines.extend(f'cx q[{i}],q[4];' for i in ctrl)
        if g<15:
            lines+=['reset q[5];','h q[5];','tdg q[5];','cx q[4],q[5];',
                    'measure q[5] -> m[0];','if(m==1) sdg q[4];']
    for i in range(4):
        lines.extend([f'h q[{i}];',f'measure q[{i}] -> check[{i}];'])
    return '\n'.join(lines)+'\n'

D=3**5
indices=np.arange(D)
digits=np.array([indices//3**i%3 for i in range(5)])
def swap(i):return indices+3**i*((digits[i]==0)*1-(digits[i]==1)*1)
def outer(u):return np.outer(u,u.conj())
def leak(r,i,p):
    if p==0:return r
    lo=np.flatnonzero(digits[i]==1)
    hi=lo+3**i
    L=np.ones(D)
    L[lo]=np.sqrt(1-p)
    s=r*outer(L)
    s[np.ix_(hi,hi)]+=p*r[np.ix_(lo,lo)]
    return s

def simulate(seq,p,g,l,b):
    # p independent phase error per magic input. g Pauli error per
    # toggle, measurement and injection feedforward bit flip rate b.
    r=outer(np.all(digits<2,axis=0).astype(float))/32
    X=swap(4)
    Z=1.-2*(digits[4]==1)
    T=np.exp(-1j*np.pi*(digits[4]==1)/4)
    # Wrong conditional S dagger leaves one of S,S dagger equiprobably.
    diag=outer(T)*((1-p)+p*outer(Z))*((1-b)+b*outer(T**2).real)
    for slot,group in enumerate(seq):
        for i in group:
            idx=np.where(digits[i]==1,X,indices)
            r=r[np.ix_(idx,idx)]
            if g:
                # Uniform over 15 nonidentity Pauli pairs. X and Z fix |2>.
                s=r
                for j in [i,4]:
                    x=swap(j)
                    z=1.-2*(digits[j]==1)
                    s=(s+s[np.ix_(x,x)])*(1+outer(z))
                r=(1-g)*r+g*(s-r)/15
            for j in (i,4):r=leak(r,j,l)
        if slot<15:
            r=leak(r*diag,4,l)
    assert abs(np.trace(r)-1)<1e-10
    # X readout with bit flips. Leaked checks give a random bit if unflagged.
    ans={}
    target=np.array([1,np.exp(1j*np.pi/4),0])/np.sqrt(2)
    for flag in [False,True]:
        E=np.array([[.5,.5-b,0],[.5-b,.5,0],[0,0,0 if flag else .5]])
        A=E
        for _ in range(3):A=np.kron(A,E)
        rho=np.einsum('aibj,ji->ab',r.reshape(3,81,3,81),A)
        acc=np.trace(rho).real-(rho[2,2].real if flag else 0)
        fidelity=np.vdot(target,rho@target).real/acc
        ans['heralded' if flag else 'bare']=[float(acc),float(1-fidelity),float(rho[2,2].real)]
    return ans

def run():
    seq=sequence()
    qasm=circuit(seq)
    assert qasm.count('cx ')==35 and qasm.count('if(')==15
    Path(__file__).with_suffix('.qasm').write_text(qasm)
    scenarios=[(0,0,0,0),(.01,0,0,0),(.01,.0001,0,.0001),(.01,.0001,.0001,.0001),(.01,.001,.001,.001)]
    out={str(x):simulate(seq,*x) for x in scenarios}
    assert abs(out[str(scenarios[0])]['bare'][1])<1e-12
    assert abs(out[str(scenarios[1])]['bare'][1]-3.608768396532329e-5)<1e-12
    return out
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
