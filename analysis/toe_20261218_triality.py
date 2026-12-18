"""Order-three local twists in the lifted five-state transport."""
from toe_20261218_spin_cover import M,rep,mul
import numpy as np,json
from pathlib import Path
e=tuple(range(5))
def cube(p):return mul(p,mul(p,p))
def modes(R):
    traces=[np.trace(np.linalg.matrix_power(R,n)) for n in range(3)]
    a=np.fft.fft(traces)/3
    assert np.allclose(a,a.real.round())
    return a.real.round().astype(int).tolist()
out=[]
for p in M:
    if p==e or cube(p)!=e:continue
    S=M[p]
    if np.trace(S@S@S).real<0:S=-S
    assert np.allclose(S@S@S,np.eye(4))
    V=rep(p)
    W=np.kron(S,S.conj())
    central=[q for q in M if mul(q,p)==mul(p,q)]
    normal=[q for q in M if mul(q,p) in (mul(p,q),mul(mul(p,p),q))]
    a=modes(S);b=modes(V)
    adj=(np.array(modes(W))-b-[1,0,0]).tolist()
    row=dict(spin=a,vector=b,adjoint=adj,centralizer=len(central),normalizer=len(normal))
    assert a==[2,1,1] and b==[1,2,2] and adj==[4,3,3]
    out.append(row)
assert len(out)==20 and all(t==out[0] for t in out)
print(out[0])
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(order_three=20,**out[0]),indent=2)+'\n')
from toe_20261218_spin_cover import g,P,H
Y=[];U=[]
for a in P:
    b=[i for i in e if i not in a]
    p=list(e)
    for i,j in zip(b,b[1:]+b[:1]):p[i]=j
    S=M[tuple(p)]
    if np.trace(S@S@S).real<0:S=-S
    Q=(np.eye(4)+S+S@S)/3
    n=np.einsum('ij,kji->k',Q,g).real/2
    assert np.allclose(2*Q,np.eye(4)+np.einsum('k,kij->ij',n,g))
    Y.append(n)
    U.append(np.linalg.eigh(Q)[1][:,-2:])
Y=np.array(Y)
assert np.allclose(9*Y@Y.T,H)
# Direct rotations in four complex modes. No postselection.
def drive(i,j):
    a=U[i]@U[i].conj().T
    b=U[j]@U[j].conj().T
    c=np.sqrt((1+Y[i]@Y[j])/2)
    T=(b@a+(np.eye(4)-b)@(np.eye(4)-a))/c
    assert np.allclose(T.conj().T@T,np.eye(4))
    assert np.allclose(T@U[i],U[j]@(U[j].conj().T@U[i])/c)
    return T
def mesh(Q):
    v=Q.copy()
    gates=[]
    for k in range(3):
        for j in range(3,k,-1):
            x,y=v[j-1:j+1,k]
            r=np.sqrt(abs(x)**2+abs(y)**2)
            if r<1e-12:continue
            G=np.array([[x.conjugate(),y.conjugate()],[-y,x]])/r
            v[j-1:j+1]=G@v[j-1:j+1]
            gates.append((j-1,G.conj().T))
    d=np.diag(v)
    T=np.diag(d)
    for j,g0 in gates[::-1]:T[j:j+2]=g0@T[j:j+2]
    assert np.allclose(T,Q)
    return dict(phases=np.angle(d).tolist(),couplers=[[j,a.real.tolist(),a.imag.tolist()] for j,a in gates[::-1]])
routes=[(0,4),(4,2),(2,0),(4,3),(3,0)]
def cycle(j):return drive(j,0)@drive(4,j)@drive(0,4)
A,B=[U[0].conj().T@cycle(j)@U[0] for j in [2,3]]
dark=(A@B-B@A)/2
assert np.allclose(dark.conj().T@dark,np.eye(2)/4)
report=dict(order_three=20,**out[0],dark=.25,frame=[U[0].real.tolist(),U[0].imag.tolist()],programs={str(e):mesh(drive(*e)) for e in routes})
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
