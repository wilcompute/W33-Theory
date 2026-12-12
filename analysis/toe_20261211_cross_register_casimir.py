"""Cross-register Casimir entangling theorem and explicit SU2 Zeno/echo control."""
from fractions import Fraction as F
from collections import Counter
from math import prod,pi
import numpy as np
import sympy as sp
from scipy.linalg import eigh,expm
from functools import reduce
from toe_20261211_e6_projective_optimal_codes import cartan,orbit,tensor

def exceptional(n):
    C=cartan(n);Ci=sp.Matrix(C).inv()
    roots=orbit(tuple(C[0]),C);positive=[]
    for w in roots:
        x=(sp.Matrix(1,n,w)*Ci)
        if all(a>=0 for a in x):positive.append(tuple(map(int,x)))
    assert len(positive)=={6:36,8:120}[n]
    def dim(w):return prod(F(sum(a*(b+1) for a,b in zip(x,w)),sum(x)) for x in positive)
    def cas(w):
        a=sp.Matrix(1,n,w);b=sp.Matrix([x+2 for x in w]);return F((a*Ci*b)[0])/2
    adj=next(x for x in roots if min(x)>=0)
    if n==6:
        w=(1,0,0,0,0,0);W=Counter({a:1 for a in orbit(w,C)})
    else:
        w=adj;W=Counter({a:1 for a in roots});W[(0,)*n]=n
    assert dim(w)=={6:27,8:248}[n]
    R={w:1};R3=tensor(tensor(R,W,C),W,C)
    dual=next(x for x in orbit(tuple(-x for x in w),C) if min(x)>=0)
    # In E6 minuscule orbit; E8 adjoint orbit (zero weights not highest).
    channels=tensor({dual:1},W,C);assert channels[adj]==1
    CR=cas(w);out=[]
    for v,m in channels.items():
        assert m==1
        out.append((int(dim(v)),int(R3[v]),1-cas(v)/(2*CR)))
    out.sort()
    assert sum(m for d,m,c in out)=={6:6,8:16}[n]
    amin=min(c for d,m,c in out);amax=max(c for d,m,c in out)
    k=F(1,2) if n==6 else F(1)
    # Cross-channel R x R chosen dual 27 or adjoint singlet.
    pair=tensor(R,W,C);fusion=dual if n==6 else (0,)*n
    assert pair[fusion]==1 and 1-cas(fusion)/(2*CR)==k
    phase_rate=k*(amax-amin)**2;time=pi/float(phase_rate)
    return dict(group='E'+str(n),logical_rep=int(dim(w)),Casimir=str(CR),local_charge_spectrum=[dict(channel=d,multiplicity=m,eigenvalue=str(c)) for d,m,c in out],
        joint_rep=int(dim(fusion)),normalized_cross_coefficient=str(-k),entangling_phase_rate=str(phase_rate),CZ_time=time,
        sufficient_Zeno_steps_for_operator_error_1e_3=int(np.ceil(time*time/(2e-3))))

def su2():
    I=np.eye(2);s=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    def pmat(n,i,m):return reduce(np.kron,[m if j==i else I for j in range(n)])
    def spinblock(n,sites):
        ts=[sum(pmat(n,i,a) for i in sites)/2 for a in s]
        return sum(x@x for x in ts)
    C=spinblock(3,range(3));P=(15/4*np.eye(8)-C)/3;assert np.allclose(P@P,P)
    Pall=np.kron(P,P);H=sum(pmat(6,2,a)@pmat(6,3,a) for a in s)/3
    C6=spinblock(6,range(6));vals,vec=eigh(C6);P0=vec[:,abs(vals)<1e-9]@vec[:,abs(vals)<1e-9].conj().T
    assert np.allclose(Pall@P0,P0@Pall)
    v,U=eigh(Pall@P0);W=U[:,v>.5];Hp=W.conj().T@H@W
    ev=np.linalg.eigvalsh(Hp);assert W.shape==(64,4) and np.allclose(ev,[-1,-1/9,1/3,1/3])
    t=9*pi/16;R=2*Pall-np.eye(64);Ugoal=W@expm(-1j*t*Hp);rows=[]
    for n in (4,16,64,256):
        E=expm(-1j*H*t/n);V=np.linalg.matrix_power(Pall@E@Pall,n)@W
        err=float(np.linalg.norm(V-Ugoal,2));failure=float(1-np.linalg.svd(V,compute_uv=False)[-1]**2)
        E2=expm(-1j*H*t/(2*n));V2=np.linalg.matrix_power(E2@R@E2@R,n)@W
        err2=float(np.linalg.norm(V2-Ugoal,2));leak=float(np.linalg.norm((np.eye(64)-Pall)@V2,2))
        assert err<=t*t/(2*n)+1e-12 and failure<=t*t/n+1e-12
        E4=expm(-1j*H*t/(4*n));V3=np.linalg.matrix_power(E4@R@E2@R@E4,n)@W
        err3=float(np.linalg.norm(V3-Ugoal,2));leak3=float(np.linalg.norm((np.eye(64)-Pall)@V3,2))
        rows.append(dict(steps=n,postselected_operator_error=err,worst_failure_probability=failure,echo_operator_error=err2,echo_leakage_amplitude=leak,symmetric_echo_operator_error=err3,symmetric_echo_leakage_amplitude=leak3))
    assert all(a['symmetric_echo_operator_error']/b['symmetric_echo_operator_error']>15 for a,b in zip(rows,rows[1:]))
    return dict(physical_spins=6,logical_multiplicity_dimension=4,projected_spectrum=ev.tolist(),CZ_time=t,controls=rows)
if __name__=='__main__':
    import json
    print(json.dumps(dict(exceptional=[exceptional(n) for n in (6,8)],SU2=su2()),indent=2))
