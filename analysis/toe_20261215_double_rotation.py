"""One word with independent irrational rotations on both sides of W33.
All four roots are mixed E6/A2 glue vectors. Replay the stored projected
angles and calibrate each pulse in its exact cyclic subspace.
"""
import json,sys
from pathlib import Path
import numpy as np
from toe_20261215_compile_roots import (model,graph_model,read,iso,edges,construction,
                                        lift,solve,replay)
from toe_20261215_mirror_e8 import local,paths,roots
from toe_20261215_full_gate import pulse,amplitudes
P=Path(__file__).parent
def target_pair():
    W,_,l,r,g,ids,_=model()
    E,A,_,_=graph_model()
    H=np.zeros((40,40),int)
    for a,b in E:H[a,b-40]=1
    J=24*np.eye(40,dtype=int)+np.ones((40,40),int)
    Pl=J-4*H@H.T
    Pr=J-4*H.T@H
    R0,W0,_,_=local()
    maps=paths()
    left=[];right=[]
    for row in read('mirror_e8')['left_frames']:
        perm=np.argsort(maps[row['center']])
        x,y=roots(R0[:,perm],W0[:,perm],Pl[np.array(row['pencil'])])
        left.append((x[78],y[78]))
    _,_,D,_,R=construction()
    for ch in read('two_e8')['surviving_charts']:
        f=iso(edges(),E,ch['line'])
        x,y,_=lift(f,f.index(ch['point']),Pr,D,R)
        right.append((x[78],y[78]))
    target=np.eye(24)
    allroots=[]
    for i,(pair,k,d,num,den) in enumerate([(left,3,6,4,3),(right,2,1,-32,27)]):
        (x,y),(u,v)=pair
        assert x@v+y@u==0 and (x@u+k*(y@v))*den==num*d*72**2
        for a,b in pair:
            assert a@b==0 and a@a==d*72**2*4//3 and k*(b@b)==d*72**2*2//3
            t=np.zeros(80)
            t[40*i:40*i+40]=(a+np.sqrt(k)*b)/(72*np.sqrt(d))
            f=W.T@t
            assert np.linalg.norm(W@f-t)<1e-12
            allroots.append(t.tolist())
            target=(np.eye(24)-np.outer(f,f))@target
    assert np.linalg.norm(target.T@target-np.eye(24))<1e-12
    assert 9**2-1==16*5 and 729**2-217**2==32**2*473
    return W,target,l,r,g,ids,allroots

def schedule(optimize):
    W,target,l,r,g,ids,roots0=target_pair()
    path=P/'toe_20261215_double_rotation_results.json'
    if optimize:
        order=np.array([ids.index(i) for i in read('compile_roots')['edge_ids']])
        angles,n=solve(l,r,target,order,65132)
    else:
        old=json.loads(path.read_text())
        order=np.array([ids.index(i) for i in old['edge_ids']])
        angles=np.array(old['angles'])
        n=old['optimization_iterations']
    assert len(order)==len(angles)==480
    err=float(np.linalg.norm(replay(order,angles,l,r)-target,2))
    assert err<1e-8
    result=dict(target_root_indices=[78]*4,ambient_roots=roots0,inner_products=['4/3','-32/27'],
                rotation_cosines=['-1/9','-217/729'],sine_magnitudes=['4 sqrt(5)/9','32 sqrt(473)/729'],
                edge_ids=[ids[i] for i in order],angles=angles.tolist(),optimization_iterations=n,
                projected_spectral_error=err,
                scope='Ideal target has dense powers on a two-dimensional torus. Finite precision synthesis and finite time replay introduce errors.')
    print('double projected',err,max(abs(angles)),flush=True)
    if optimize:path.write_text(json.dumps(result,indent=2)+'\n')
    return W,target,g,ids,order,angles

def active(L,s,R,a,b):
    # Nonzero singular multiplets have a common coefficient frame. Only
    # endpoint components and their drift partners are needed. For the
    # zero sector the left and right projections are independent.
    rows=[];cols=[]
    for block in np.split(np.arange(28),np.where(np.abs(np.diff(s[:28]))>1e-9)[0]+1):
        V,e,_=np.linalg.svd(np.column_stack([L[a,block],R[b,block]]),full_matrices=False)
        V=V[:,e>1e-11]
        rows.append(L[:,block]@V)
        cols.append(R[:,block]@V)
    def zero(V,j):
        z=V[:,28:]@V[j,28:]
        return z/np.linalg.norm(z)
    left=np.column_stack([*rows,zero(L,a)])
    right=np.column_stack([*cols,zero(R,b)])
    D=left.T@(L*s)@R.T@right
    K=np.outer(left[a],right[b])
    assert np.linalg.norm(left@D-((L*s)@R.T)@right)<1e-11
    assert np.linalg.norm(right@D.T-((R*s)@L.T)@left)<1e-11
    assert np.linalg.norm(left@K@right.T-np.outer(np.eye(40)[a],np.eye(40)[b]))<1e-11
    return D,K

def phase(D,K,h,T):
    # Symmetric word U=J B^T J B, where B is the first half.
    # Only propagate the two initially dark input columns.
    N=len(D)
    u,z,vh=np.linalg.svd(D+h[:len(h)//2,None,None]*K)
    c=np.cos(z*T/len(h));d=np.sin(z*T/len(h))
    V=np.zeros((2*N,2));V[N-1,0]=V[-1,1]=1
    for a,b,p,q in zip(u,vh,c[:,:,None],d[:,:,None]):
        F=a.T@V[:N];G=b@V[N:]
        V[:N]=a@(p*F+q*G)
        V[N:]=b.T@(-q*F+p*G)
    B=V[:N].T@V[:N]-V[N:].T@V[N:]
    return np.arctan2(2*B[0,1],B[0,0]-B[1,1])

def calibration(data,T,steps):
    W,target,g,ids,order,angles=data
    E,A,*_=graph_model()
    H=A[:40,40:].astype(float)
    L,s,Rt=np.linalg.svd(H)
    blocks=[active(L,s,Rt.T,E[e][0],E[e][1]-40) for e in ids]
    def wrap(t):return (t+np.pi)%(2*np.pi)-np.pi
    def waveform(t,i):
        a,b=E[ids[i]]
        w=(1-np.cos(2*np.pi*(np.arange(steps)+.5)/steps))**4
        z=w*(t*steps/(T*np.sum(w)))
        # Invert the same two-site resolvent for a sin^8 envelope.
        c=L[a,:28]*Rt[:28,b-40]
        diff=z[:,None]**2-s[:28]**2
        C=(1/diff)@(c*s[:28])
        def diag(x):return x[28:]@x[28:]+z*z*((1/diff)@(x[:28]**2))
        den=z*C+np.sqrt(diag(L[a])*diag(Rt[:,b-40]))
        assert min(den)>0 and max(abs(z))<s[27]
        return z/den
    calibrated=[];before=[];after=[]
    for i,t in zip(order,angles):
        D,K=blocks[i]
        def err(x):return wrap(phase(D,K,waveform(x,i),T)-t)
        z=t
        for j in range(3):
            e=err(z)
            if j==0:before.append(abs(e))
            z-=e
            if abs(e)<1e-12:break
        calibrated.append(float(z))
        after.append(abs(err(z)))
    print('calibration',T,steps,max(before),max(after),flush=True)
    return dict(duration=T,steps=steps,calibrated_inputs=calibrated,
                max_phase_error_before=float(max(before)),max_phase_error_after=float(max(after)),
                active_dimensions=[len(q)*2 for q,_ in blocks]),waveform

def verify(data,inputs,waveform,scale):
    W,target,g,ids,order,angles=data
    E,A,*_=graph_model()
    H=A[:40,40:].astype(float)
    Y=W.copy()
    T=inputs['duration']
    peak=phase_error=0.
    for j,(i,z,t) in enumerate(zip(order,inputs['calibrated_inputs'],angles)):
        a,b=E[ids[i]]
        h=waveform(z,i)*scale
        peak=max(peak,float(np.max(abs(h))))
        V=pulse(H,a,b-40,h,T,check=(j==0))
        v=W@W[a];u=W@W[b]
        U=np.column_stack([v/np.linalg.norm(v),u/np.linalg.norm(u)])
        Q=U.T@V@U
        angle=np.arctan2(Q[0,1]-Q[1,0],np.trace(Q))
        phase_error=max(phase_error,abs((angle-t+np.pi)%(2*np.pi)-np.pi))
        Y=V@Y
    B=W.T@Y
    err=float(np.linalg.norm(Y-W@target,2))
    defect=float(np.linalg.norm(Y.T@Y-np.eye(24),2))
    leak=float(np.linalg.norm(Y-W@B,2)**2)
    assert defect<1e-8
    if scale==1:
        assert abs(phase_error-inputs['max_phase_error_after'])<1e-10
    print('replay',T,scale,err,leak,peak,phase_error,flush=True)
    return dict(gain=scale,peak=peak,phase_error=float(phase_error),orthogonality_defect=defect,
                full_state_error=err,projected_operator_error=float(np.linalg.norm(B-target,2)),
                worst_final_leakage_probability=leak)
if __name__=='__main__':
    data=schedule('--optimize' in sys.argv)
    if '--simulate' in sys.argv:
        inp,fn=calibration(data,384,256)
        inp['replays']=[verify(data,inp,fn,s) for s in (1.,1.001,.999)]
        inp['scope']='Full 80-mode unitary, no resets. One common multiplicative systematic gain on all incremental controls. Base hopping and time step exact. No disorder or loss.'
        (P/'toe_20261215_double_replay_results.json').write_text(json.dumps(inp,indent=2)+'\n')
