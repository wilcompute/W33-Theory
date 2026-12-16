"""Compile the fixed E8 braid witness to four physical qubits and replay emitted gates."""
from pathlib import Path
from itertools import product
from collections import deque
import json, numpy as np
from scipy.linalg import expm
from toe_20261216_braid_phase import P,W
root=Path(__file__).resolve().parent
def braid(lifted,word):
    xs=[(0,1),(0,1),(1,1)]
    phase=0
    for j in word:
        (a,k),(b,l)=xs[j:j+2]
        if lifted:
            from toe_20261216_adjoint_switch import dot
            p=(P[a,b]-k*dot[a,b])%4
            assert p%2==0
        else:
            p=P[a,b]
        xs[j:j+2]=[(int(W[a,b]),int((l+p)%4) if lifted else l),(a,k)]
        phase=(phase+int(p))%4
    return xs,phase

def decoder(lost):
    # Encoding rows represent linear functions of (t,a,b).
    live=[i for i in range(4) if i!=lost]
    E=[1,3,5,7]
    initial=tuple(E[i] for i in live)
    goal=(2,4,E[lost])
    q=deque([(initial,[])])
    seen={initial}
    while q:
        v,ops=q.popleft()
        if v==goal:return live,ops
        for i,j in product(range(3),repeat=2):
            if i==j:continue
            w=list(v);w[j]^=v[i];w=tuple(w)
            if w not in seen:
                q.append((w,ops+[('cx',live[i],live[j])]))
                seen.add(w)
    raise AssertionError

def rotation(word,t):
    before=[];after=[];links=[]
    for k,x in word:
        if x=='Y':
            before.append(('sdg',k));after.insert(0,('s',k))
        if x!='Z':
            before.append(('h',k));after.insert(0,('h',k))
        if k!=word[-1][0]:links.append(('cx',k,word[-1][0]))
    return before+links+[('rz',word[-1][0],float(t))]+links[::-1]+after

def half(flux,encoded,A=1,B=2):
    X=[(1,'X'),(3,'X')] if encoded else [(A,'X')]
    Y=[(2,'X'),(3,'X')] if encoded else [(B,'X')]
    T=[(0,'Z'),(1,'Y'),(2,'X')] if encoded else [(A,'Y'),(B,'X')]
    if flux==0:return rotation(X,np.pi/2)+rotation(Y,np.pi/2)
    assert flux==2
    return rotation(T,np.pi/4)+rotation(X,np.pi/np.sqrt(2))+rotation(T,-np.pi/4)

def emit(ops,read):
    lines=['OPENQASM 2.0;','include "qelib1.inc";','qreg q[4];','creg c[2];']
    for g in ops:
        h,i=g[:2]
        if h=='cx':line=f'cx q[{i}],q[{g[2]}];'
        elif h=='rz':line=f'rz({g[2]:.17f}) q[{i}];'
        else:line=f'{h} q[{i}];'
        lines.append(line)
    for j,i in enumerate(read):lines.append(f'measure q[{i}] -> c[{j}];')
    return '\n'.join(lines)+'\n'

def simulate(ops,read):
    def kron(a,b):return np.kron(a,b)
    eye=np.eye(2)
    def embed(U,i):return kron(kron(np.eye(2**i),U),np.eye(2**(3-i)))
    G={'s':np.diag([1,1j]),'sdg':np.diag([1,-1j]),'z':np.diag([1,-1]),'h':np.array([[1,1],[1,-1]])/np.sqrt(2)}
    E=np.eye(16)
    D=E[:,[0]]@E[[0],:]
    for g in ops:
        h,i=g[:2]
        if h=='reset':
            F=embed(np.diag([1,0]),i);K=embed(np.array([[0,1],[0,0]]),i)
            D=F@D@F.T+K@D@K.T
            continue
        if h=='cx':
            R=embed(np.diag([0,1]),i)
            U=E-R+R@embed(eye[::-1],g[2])
        elif h=='rz':U=embed(np.diag(np.exp(1j*g[2]*np.array([-.5,.5]))),i)
        else:U=embed(G[h],i)
        D=U@D@U.conj().T
    order=list(read)+[x for x in range(4) if x not in read]
    B=D.reshape([2]*8).transpose(order+[x+4 for x in order]).reshape(4,4,4,4)
    return np.trace(B,axis1=1,axis2=3)

def run():
    data={}
    for lifted in [False,True]:
        x,a=braid(lifted,[0,1,0]);y,b=braid(lifted,[1,0,1])
        assert x==y
        flux=(a-b)%4
        name='lifted' if lifted else 'raw'
        H=np.kron(np.eye(2)[::-1],np.eye(2))+np.kron(np.diag([1,(-1)**(flux//2)]),np.eye(2)[::-1])
        J=expm(-.25j*np.pi*H)
        data[name]=dict(output=x,phases=[a,b],flux=flux,tests=[])
        for lost in range(4):
            live,decode=decoder(lost)
            for bad in [False,True]:
                ops=[('h',0),('cx',0,1),('cx',0,2),('cx',0,3)]+half(flux,True)
                if bad:ops+=[('z',0),('z',1)]
                ops+=[('reset',lost)]+decode+half(flux,False,*live[:2])
                D=simulate(ops,live[:2])
                ideal=J@(np.diag([1,1,-1,-1]) if bad else np.eye(4))@J[:,0]
                err=float(np.linalg.norm(D-np.outer(ideal,ideal.conj())))
                assert err<1e-12
                prob=D.diagonal().real.tolist()
                data[name]['tests'].append(dict(lost=lost,double=bad,prob_ab=prob,error=err))
                if lost==0 and (not bad or lifted):
                    suffix='_fault' if bad else ''
                    (root/f'toe_20261216_{name}{suffix}.qasm').write_text(emit(ops,live[:2]))
    return data
if __name__=='__main__':
    data=run()
    print([(k,v['phases'],[x['prob_ab'] for x in v['tests'][:2]]) for k,v in data.items()])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
