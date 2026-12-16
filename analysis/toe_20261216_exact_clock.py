"""Finite revival and autonomous history clock. Dimensionless units, hbar=1."""
from itertools import combinations
import numpy as np
from scipy.linalg import expm,null_space
from scipy.sparse import bmat,csr_matrix
from scipy.sparse.linalg import expm_multiply
from pathlib import Path
import json

def clock(gates,Z):
    m,r=Z.shape
    N=len(gates)
    blocks=[[None]*(N+1) for _ in range(N+1)]
    for j,G in enumerate(gates):
        blocks[j+1][j]=csr_matrix(np.sqrt((j+1)*(N-j))*G)
        blocks[j][j+1]=blocks[j+1][j].getH()
    H=bmat(blocks,format='csr')
    init=np.zeros(((N+1)*m,r),complex)
    init[:m]=Z
    W=Z
    for G in gates:W=G@W
    target=np.zeros_like(init)
    target[-m:]=(-1j)**N*W
    Y=expm_multiply(-.5j*np.pi*H,init)
    err=np.linalg.norm(Y-target)
    assert err<1e-10
    return float(err)

def experiment():
    E=list(combinations(range(4),2))*2
    B=np.array([[int(a==j)-int(b==j) for a,b in E] for j in range(4)])
    H=B.T@B
    P=np.eye(12)-H/8
    Z=null_space(B)
    assert np.array_equal(P@P,P)
    # Delete a spanning tree. Nine independent projected edge vectors remain.
    pins=list(range(3,12))
    R=P[:,pins]
    assert abs(np.linalg.det(R.T@R)-1/128)<1e-12
    assert np.all(np.linalg.matrix_power((R.T@R!=0).astype(int),8)>0)
    u=4
    T=2*np.pi/np.sqrt(48)
    z=-np.exp(-6j*T)
    gates=[]
    errors=[]
    for i in pins:
        F=np.diag(np.eye(12)[i])
        U=expm(-1j*T*(H+u*F))
        G=np.eye(12)+(z-1)*np.outer(P[:,i],P[:,i])/P[i,i]
        errors.append(float(np.linalg.norm((U-G)@Z)))
        gates.append(G)
    assert max(errors)<1e-12
    e=clock(gates,Z)
    gates_comm=gates[0]@gates[1]-gates[1]@gates[0]
    # Compare autonomous operation with the original two phase knobs.
    mask=np.array([1,1,0,-1,0,0])
    B=B[:,:6]
    Z=null_space(B)
    H=B.T@B
    D=np.diag(mask)
    F=np.diag([1,0,0,0,0,0])
    steps=[D,F,-D,-F]
    ideal=Z.copy()
    for S in steps:
        ideal=Z@expm(-1j*Z.T@S@Z)@Z.T@ideal
    runs=[]
    for L in [4,8,16,32,64]:
        phase=np.zeros(6)
        W=Z
        gates=[]
        for S in steps:
            for _ in range(L):
                q=np.exp(1j*(phase+np.diag(S)/(2*L)))
                G=(q[:,None]*expm(-1j*H/2))*q.conj()
                W=G@W
                gates.append(G)
                phase+=np.diag(S)/L
        runs.append([L,float(np.linalg.norm(W-ideal)),float(np.linalg.norm(B@W)/2),clock(gates,Z)])
    return dict(revival_time=float(T),phase=[float(z.real),float(z.imag)],
                worst_error=max(errors),nine_gate_clock=e,
                commutator=float(np.linalg.norm(gates_comm)),
                square_columns=['steps_per_side','ideal_error','final_leakage','clock_error'],square=runs)
if __name__=='__main__':
    result=experiment()
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
