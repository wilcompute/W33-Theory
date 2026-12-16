"""Half-turn protocol. Exact paired reflections in the projected model.
Numerical test on the full 80-mode marked graph with finite pulse duration.
All times and amplitudes use unit hopping. No hardware parameter fitting.
"""
from pathlib import Path
import itertools as it
import json
import numpy as np
import sympy as sp
from toe_20261215_depth_and_exchange import read
from toe_20261215_minimal_control import graph_model
P=Path(__file__).parent

def projected():
    ctrl=read('minimal_control')
    metrics=read('hermitian_native_control')
    data=[]
    for key in ['metric_left','metric_right']:
        G=sp.Matrix(metrics[key]).inv()
        cs=[]
        for i in range(1,12):
            c=2*G[0,i]**2/(G[0,0]*G[i,i])-1
            assert (2*c).q!=1
            cs.append(c)
        c=cs[0]
        # Trace of conjugation by a two-plane rotation on exterior square.
        tr=sp.binomial(10,2)+1+20*c
        data.append(dict(side=key,angle_cosines_from_first=[str(u) for u in cs],
                         adjoint_trace_pair_0_4=str(tr)))
    assert data[0]['adjoint_trace_pair_0_4']!=data[1]['adjoint_trace_pair_0_4']
    return dict(pair_rotations=data,closed_even_word_group='SO(12) x SO(12)',
                closed_full_group='pairs in O(12) with equal determinant',
                controlled_edge_ids=ctrl['controlled_edges'])

def pulse_sim():
    E,A,controls,ids=graph_model()
    H=A[:40,40:].astype(float)
    U,s,Vh=np.linalg.svd(H,full_matrices=True)
    assert s[27]>.32 and s[28]<1e-12
    PL=U[:,28:]@U[:,28:].T
    PR=Vh[28:].T@Vh[28:]
    P0=np.block([[PL,np.zeros_like(PL)],[np.zeros_like(PL),PR]])
    Q=np.eye(80)-P0
    pseudo=np.linalg.pinv(H,rcond=1e-12)
    def gate(index,T,mode,steps):
        a,b=E[ids[index]];b-=40
        g=np.sqrt(PL[a,a]*PR[b,b])
        frame=np.zeros((80,2))
        frame[:40,0]=PL[:,a]/np.sqrt(PL[a,a])
        frame[40:,1]=PR[:,b]/np.sqrt(PR[b,b])
        assert np.linalg.norm(frame.T@frame-np.eye(2))<1e-12
        ideal=np.eye(80)-2*frame@frame.T
        if mode=='square':amps=np.array([np.pi/(g*T)])
        else:
            amps=(1-np.cos(2*np.pi*(np.arange(steps)+.5)/steps))*np.pi/(g*T)
            if mode=='corrected':amps=amps/(1-pseudo[b,a]*amps)
        dt=T/len(amps)
        # A is the real skew form of the full bipartite Hamiltonian.
        # Exact exponential of each piecewise constant segment via 40x40 SVD.
        # Second half of symmetric pulse is the same list in reverse order.
        J=np.ones(80);J[40:]=-1
        V=np.eye(80)
        n=1 if mode=='square' else len(amps)//2
        for h in amps[:n]:
            D=H.copy();D[a,b]+=h
            u,z,vh=np.linalg.svd(D)
            c=np.cos(z*dt);d=np.sin(z*dt)
            L=u.T@V[:40];R=vh@V[40:]
            V[:40]=u@(c[:,None]*L+d[:,None]*R)
            V[40:]=vh.T@(-d[:,None]*L+c[:,None]*R)
        if mode!='square':
            assert 2*n==len(amps)
            V=((J[:,None]*V.T)*J[None,:])@V
        assert np.linalg.norm(V.T@V-np.eye(80),2)<1e-9
        return V,ideal,float(max(amps)),float(g)
    def evaluate(V,ideal):
        return {'worst_final_leakage_probability':float(np.linalg.norm(Q@V@P0,2)**2),
                'worst_full_state_vector_error':float(np.linalg.norm((V-ideal)@P0,2)),
                'worst_projected_operator_error':float(np.linalg.norm(P0@(V-ideal)@P0,2))}
    rows=[]
    for T in [64,128,256,512]:
        for mode in ['square','smooth','corrected']:
            for steps in ([1] if mode=='square' else [T,2*T]):
                V,ideal,peak,g=gate(0,T,mode,steps)
                rows.append(dict(edge=ids[0],duration=T,mode=mode,steps=steps,peak_increment=peak,
                                 projected_strength=g,**evaluate(V,ideal)))
    per=[];products=[]
    for T in [128,256,512]:
        U=np.eye(80);target=U.copy()
        for j in range(12):
            V,I,peak,g=gate(j,T,'corrected',T)
            per.append(dict(edge=ids[j],duration=T,peak_increment=peak,projected_strength=g,**evaluate(V,I)))
            U=V@U;target=I@target
            if j in [1,11]:
                products.append(dict(edges=ids[:j+1],duration_each=T,steps_each=T,**evaluate(U,target)))
    return dict(spectral_gap=float(s[27]),profile_comparison=rows,individual_corrected=per,
                product_tests=products,
                assumptions='Unit uniform drift and coherent dynamics. Midpoint piecewise constant pulses. The corrected amplitude is a zero-energy Schur-complement prescription. Final leakage maximized over the input zero band. No optical loss, decoherence, disorder or duration optimization.')
if __name__=='__main__':
    results={'projected':projected(),'finite_simulation':pulse_sim()}
    (P/'toe_20261215_halfturn_control_results.json').write_text(json.dumps(results,indent=2)+'\n')
    print(results['finite_simulation']['product_tests'],flush=True)
