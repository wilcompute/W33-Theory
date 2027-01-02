import sys,json
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root.parent/n) for n in ('record_space_20270101','record_sector_20270101','exchange_hierarchy_20270101','return_gravity_20270101','clock_covariance_20270102')]
sys.path.insert(0,str(root.parent/"clock_covariance_20270102"))
from charge import frame,np
from defect import C,tilt,s,W
def symmetry():
    from sectors import step,X,reps,key
    from defect import k
    E=np.eye(3)
    J=[-1j*C(x) for x in E]
    R=[j@np.diag(X[:,i]) for i,j in enumerate(J)]
    B=[np.kron(C(x),E) for x in E]
    A=[step(2,x,x,k)@y for x,y in zip(E,B)]
    lifted=[]
    for r in R:
        assert all(np.allclose(r@j,j@r) for j in J)
        p=np.eye(5,dtype=int)
        p[1:,1:]=abs(r)
        z=np.kron(r,reps[key(p)][2])
        lifted.append(z)
        for a in A+B:
            assert np.allclose(a.real,0) and np.allclose(a.T,-a)
            assert np.allclose(z@a,a@z)
    for i,x in enumerate(lifted):
        for j,y in enumerate(lifted):
            assert np.allclose(x@y+y@x,-2*int(i==j)*np.eye(12))
    assert np.linalg.norm(np.kron(R[0],E)@A[1]-A[1]@np.kron(R[0],E))>1
def loop(r,N,k=0,m=1,pair=True,weight=.5,offset=0):
    frames=[frame([k,0,0,offset+r*np.cos(a),r*np.sin(a)])[0] for a in np.arange(N)*2*np.pi*m/N]
    if pair:
        stack=[]
        for F,a in zip(frames,np.arange(N)*2*np.pi*m/N):
            x=offset+r*np.cos(a);y=r*np.sin(a)
            U=W([k,0,0,x,y])
            lam=np.sqrt(np.trace(F.conj().T@U@F)/2)
            B=np.kron(C(tilt(s+x,y)[1]),np.eye(3))
            A=U@B
            V=np.vstack([np.sqrt(1-weight)*F,np.sqrt(weight)*B@F/lam])
            if weight==.5:
                T=np.block([[0*B,A],[B,0*B]])
                assert np.linalg.norm(T@V-lam*V)<1.e-10
            stack.append(V)
        frames=stack
    H=np.eye(2)
    for i,f in enumerate(frames):
        u,d,v=np.linalg.svd(f.conj().T@frames[(i+1)%N])
        H=H@u@v
    return sorted((np.angle(np.linalg.eigvals(H))/(2*np.pi)%1).tolist())
if __name__=='__main__':
    symmetry()
    rows=[]
    for r in [.1,.05,.02,.01,.005]:
        for N in (64,256):
            a=loop(r,N)
            assert np.allclose(a,.5,rtol=0,atol=1.e-10)
            rows.append(dict(r=r,N=N,lift=a,raw=loop(r,N,pair=False)))
    controls=[loop(.02,256,.02),loop(.02,256,m=2),loop(.02,256,offset=.05),loop(.1,256,weight=.25)]
    assert np.allclose(np.exp(2j*np.pi*np.array(controls[1:3])),1)
    print(rows[1],controls)
    (root/'berry.json').write_text(json.dumps(dict(rows=rows,controls=controls),indent=1)+'\n')
