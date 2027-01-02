"""Operational clock-memory witness and coherence indistinguishability.
Run python process_clock.py. Requires NumPy and clock_memory.py in same directory.
"""
from pathlib import Path
import json, math
import numpy as np
from clock_memory import one,spectral,companion,ptrace_clock,trace_distance,frob

def random_unitary(rng):
    Q,_=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
    return Q

def adaptive_process(q,k,steps,seed):
    # Generate a tree of arbitrary two-outcome instruments on the payload,
    # including adaptive choices based on the prior observed outcome string.
    # Weak projective effects in independent input/output frames.
    rng=np.random.default_rng(seed)
    U=one(k,.6); C=companion(U,q)
    clock=np.ones(q,complex)/math.sqrt(q)
    psi=random_unitary(rng)[:,0];rho=np.outer(psi,psi.conj())
    branches=[(np.kron(np.outer(clock,clock.conj()),rho),np.kron(np.eye(q)/q,rho))]
    for _ in range(steps):
        nxt=[]
        for A,B in branches:
            A=C@A@C.conj().T;B=C@B@C.conj().T
            L=random_unitary(rng);R0=random_unitary(rng);R1=random_unitary(rng)
            a,b=rng.uniform(.04,.96,2)
            K=[R0@np.diag([math.sqrt(a),math.sqrt(b)])@L,
               R1@np.diag([math.sqrt(1-a),math.sqrt(1-b)])@L]
            assert frob(sum((kk.conj().T@kk for kk in K))-np.eye(2))<1e-12
            for kk in K:
                M=np.kron(np.eye(q),kk)
                nxt.append((M@A@M.conj().T,M@B@M.conj().T))
        branches=nxt
    maxres=max(frob(ptrace_clock(A,q)-ptrace_clock(B,q)) for A,B in branches)
    probres=max(abs(np.trace(A)-np.trace(B)) for A,B in branches)
    assert maxres<1e-12 and probres<1e-12
    return dict(q=q,k=k,steps=steps,branches=len(branches),max_unnormalized_payload_difference=maxres,max_transcript_probability_difference=float(probres))

def transcript(q):
    # At k=pi/2, the two eigenvalues of U are opposite. A transverse
    # superposition and its evolved image are orthogonal. Resetting
    # the payload to psi between ticks reads each wrap event exactly.
    k=np.pi/2;U=one(k,.6);C=companion(U,q)
    EE,P,M=spectral(k,.6)
    _,v=np.linalg.eigh(P);_,w=np.linalg.eigh(M);psi=(v[:,-1]+w[:,-1])/math.sqrt(2)
    phi=U@psi;assert abs(np.vdot(psi,phi))<1e-12
    # The clock after a full q-tick wrap schedule is the starting label,
    # and each individual wrap event can be measured with the fresh payload.
    words=[];prob_error=0.
    for phase in range(q):
        clock=np.eye(q,dtype=complex)[:,phase];rhoC=np.outer(clock,clock.conj());word=[]
        for j in range(2*q):
            state=C@np.kron(rhoC,np.outer(psi,psi.conj()))@C.conj().T
            pro=float(np.real(np.vdot(phi,ptrace_clock(state,q)@phi)))
            bit=int(pro>.5);prob_error=max(prob_error,abs(pro-bit))
            # Deterministic on a phase basis vector. Trace payload and reset.
            rhoC=np.trace(state.reshape(q,2,q,2),axis1=1,axis2=3)
            word.append(bit)
        assert word[:q]==word[q:] and sum(word[:q])==1
        words.append(word[:q])
    assert len(set(map(tuple,words)))==q and prob_error<1e-12
    return dict(q=q,distinct_repeating_words=len(words),words=words,
                transcript_mutual_information_bits=math.log2(q),
                predictive_memory_dimension_lower_bound=q,max_event_probability_error=prob_error)

def eraser(q):
    U=one(np.pi/2,.6);C=companion(U,q)
    _,P,M=spectral(np.pi/2,.6);_,v=np.linalg.eigh(P);_,w=np.linalg.eigh(M)
    psi=(v[:,-1]+w[:,-1])/math.sqrt(2);rho=np.outer(psi,psi.conj())
    clock=np.ones(q,complex)/math.sqrt(q)
    A=C@np.kron(np.outer(clock,clock.conj()),rho)@C.conj().T
    B=C@np.kron(np.eye(q)/q,rho)@C.conj().T
    assert frob(ptrace_clock(A,q)-ptrace_clock(B,q))<1e-12
    H=np.eye(q,dtype=complex);H[:2,:2]=np.array([[1,1],[1,-1]])/math.sqrt(2)
    V=np.kron(H,np.eye(2));AA=(V@A@V.conj().T)[:2,:2];BB=(V@B@V.conj().T)[:2,:2]
    pa=float(np.trace(AA).real);pb=float(np.trace(BB).real)
    d=trace_distance(AA/pa,BB/pb)
    assert abs(pa-1/q)<1e-12 and abs(pb-1/q)<1e-12 and abs(d-.5)<1e-12
    return dict(q=q,clock_eraser_postselection_probability=pa,conditional_trace_distance=d)

def main():
    ad=[adaptive_process(q,k,s,4125+i) for i,(q,k,s) in enumerate(
         [(q,k,s) for q in (2,3,5,7) for k in (0.,.61,np.pi/2) for s in (4,7)])]
    tr=[transcript(q) for q in range(2,17)]
    er=[eraser(q) for q in range(2,17)]
    out=dict(adaptive=ad,transcripts=tr,clock_erasers=er,
        scope="Canonical cyclic clock with hidden phase; full payload multi-time process is blind to initial clock coherence. Repeating one-hot wrap transcript forces memory dimension q in any exact resettable simulator with no external memory. Clock control distinguishes coherence; this is not evidence all photons are one.")
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print('PASS',len(ad),sum(r['branches'] for r in ad),len(tr),len(er))
if __name__=='__main__':main()
