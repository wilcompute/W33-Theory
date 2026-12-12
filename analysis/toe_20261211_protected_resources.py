"""Protected physical E8 swap pulses and common nearest-neighbor oracle resource model."""
import numpy as np
from math import pi,ceil,sqrt
from itertools import product
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json

def leakage():
    # P projects register adjoint sectors, selected rest irreps/copies preserved by S.
    # S^2=I, so every eigenvector of PSP generates an exact at-most-2D S,R block.
    c=[1,.5,.2,-1/30,0];sign=[1,-1,1,1,-1]
    es=[s*z for x,s in zip(c,sign) for z in (1,-x,-x,x*x-x/2)]
    rows=[];I=np.eye(2);R=np.diag([1,-1]);T=900*pi
    for h in (.2,.05,.01,.002):
        n=ceil(T/h);dt=T/n;err=[];leak=[]
        for a in es:
            S=np.array([[a,sqrt(max(0,1-a*a))],[sqrt(max(0,1-a*a)),-a]])
            assert np.allclose(S@S,I)
            U=lambda x:np.cos(x)*I-1j*np.sin(x)*S
            step=U(dt/4)@R@U(dt/2)@R@U(dt/4)
            V=np.linalg.matrix_power(step,n);want=np.array([np.exp(-1j*T*a),0])
            err.append(float(np.linalg.norm(V[:,0]-want)));leak.append(float(abs(V[1,0])**2))
        rows.append(dict(step=dt,repetitions=n,max_state_error=max(err),max_leakage=max(leak)))
    # Compute actual primitive evolution durations for the exact 22-pulse recipe.
    # O_C: 2 angle pi/8, 4 angle pi/2; D contains two more R_C (4 pulses).
    tc=480*(17*pi/4);ts=1800*(17*pi/4+pi/1800);total=tc+ts
    # h<=1 Taylor tail bound 2 sum_{k>=3}h^k/k! <= h^3.
    # With reflection step, global operator error <= total physical time*h^2.
    step=sqrt(.01/total);N=ceil(total/step)+22
    # Two register reflections, each R=2P-I, not product of independent signs:
    # use coherent AND of both Casimir phase flags, then uncompute.
    return dict(physical_swap_projected_eigenvalues=es,max_unprotected_leakage=1.,
        single_swap_reflection_test_duration=T,scan=rows,Casimir_duration=tc,swap_duration=ts,total_duration=total,
        sufficient_step_for_operator_error_1percent=step,reflection_steps_upper=N,coherent_global_filter_calls_upper=2*N,
        scope='unit-norm physical generators, exact block compression for swap; conservative bound for Casimir, ideal instantaneous reflections/local gates; no actual E8 eight-carrier hardware simulation')

def route():
    r=Path(__file__).resolve().parents[1]/'data'
    if not r.exists():r=Path('C:/Repos/Theory of Everything/data')
    w=json.loads((r/'toe_20261211_witt_golay_cubic_results.json').read_text())
    z=json.loads((r/'toe_20261211_echo_baryon_degree_results.json').read_text())
    def cx(c,a,b,n=1):c[tuple(sorted((a,b)))]+=n
    def ccx(c,a,b,t):
        # Standard exact six-CNOT Toffoli; 2 per pair (ignoring one-qubit rotations).
        cx(c,a,b,2);cx(c,a,t,2);cx(c,b,t,2)
    W=Counter()
    for p,ls in w['witt']['pair_groups'].items():
        a,b=[i for i in range(11) if int(p)>>i&1];ccx(W,a,b,11);ccx(W,a,b,11)
        for q in ls:ccx(W,11,int(q).bit_length()-1,12)
    W={k:2*v for k,v in W.items()}
    assert sum(W.values())==1188
    Q=Counter()
    for a,b in w['golay']['CNOT_pairs']:cx(Q,a,b,2)
    piv=w['golay']['pivot_positions'];non=sorted(set(range(24))-set(piv))
    # Zero-phase 12 controls: compute first 11 in ten scratch bits, CP with 12th.
    ccx(Q,non[0],non[1],24)
    for j in range(2,11):ccx(Q,24+j-2,non[j],24+j-1)
    # Double the AND ladder and keep CP separate.
    Q2=Counter()
    for a,b in w['golay']['CNOT_pairs']:cx(Q2,a,b,2)
    for k,v in Q.items():Q2[k]=Q2.get(k,0)+2*(v-Q2.get(k,0))
    cx(Q2,33,non[11],2);assert sum(Q2.values())==290
    A=Counter()
    for m in z['geometry']['W33_lines']:
        a,b,c,d=[i for i in range(40) if m>>i&1]
        for _ in range(2):ccx(A,a,b,40);ccx(A,40,c,41)
        cx(A,41,d,2)
    assert sum(A.values())==1040
    rng=np.random.default_rng(122)
    out=[]
    for name,C,n in [('Witt',W,13),('W33',A,42),('Golay',Q2,34)]:
        edges=np.array(list(C));weights=np.array(list(C.values()))
        def cost(p):
            return int(np.sum(weights*(1+6*(abs(p[edges[:,0]]-p[edges[:,1]])-1))))
        p=np.arange(n);initial=cost(p);best=initial;b=p.copy()
        for j in range(20000):
            a,k=rng.choice(n,2,replace=False);old=cost(p);p[a],p[k]=p[k],p[a];v=cost(p)
            temp=max(1,100*(1-j/20000))
            if v>old and rng.random()>np.exp((old-v)/temp):p[a],p[k]=p[k],p[a]
            elif v<best:best=v;b=p.copy()
        assert cost(b)==best
        out.append(dict(name=name,all_to_all_CNOT=sum(C.values()),natural_line_CNOT=initial,optimized_line_CNOT=best,physical_positions=b.tolist(),qubits=n))
    return out
if __name__=='__main__':print(json.dumps(dict(leakage=leakage(),routing=route()),indent=2,default=int))
