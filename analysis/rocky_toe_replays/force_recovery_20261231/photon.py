import numpy as np
from scipy.linalg import eigh_tridiagonal,eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
import itertools,json
from pathlib import Path

def source(N,K,M=35,e=1.):
    n=np.arange(-M,M+1)
    E=[];raw=[]
    for r in range(N+1):
        D=e/2*((N-r)*n**2+r*(n+1)**2)
        E.append(eigh_tridiagonal(D,np.full(2*M,-K/2),select='i',select_range=(0,0))[0][0])
    V=np.array(E)-E[0]
    r=np.arange(N+1);lower=e*r*(N-r)/(2*N);upper=e*np.minimum(r,N-r)/2
    assert np.all(V>=lower-1e-9) and np.all(V<=upper+1e-9)
    assert np.max(abs(V-V[::-1]))<1e-9
    return dict(N=N,K=K,static_potential=V.tolist(),coulomb=lower.tolist(),string=upper.tolist(),force=np.diff(V).tolist(),max_twist=float(max(V-lower)))

def moving(M=2,e=1.,K=.8,t=.35):
    # two squares, bottom 0->1->2, top 3->4->5, vertical 0->3 etc.
    edges=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]
    G=np.zeros((6,7),int)
    for j,(a,b) in enumerate(edges):G[a,j]=1;G[b,j]=-1
    B=np.array([[1,0],[0,1],[-1,0],[0,-1],[-1,0],[1,-1],[0,1]])
    assert np.all(G@B==0)
    p=np.zeros((6,7),int)
    p[1,0]=1;p[2,:2]=1;p[3,4]=1;p[4,[0,5]]=1;p[5,[0,1,6]]=1
    rows=list(itertools.product(range(6),range(-M,M+1),range(-M,M+1)))
    ix={z:i for i,z in enumerate(rows)};d=len(rows)
    flux=np.array([p[x]+B@np.array([n,m]) for x,n,m in rows])
    assert np.all(flux@G.T==np.array([np.eye(6,dtype=int)[0]-np.eye(6,dtype=int)[x] for x,n,m in rows]))
    H_E=diags(e*np.sum(flux**2,axis=1)/2);H_B=H_E*0;H_h=H_E*0
    T=[];force=[];err=0.;battery_pairs=0;capacity_blocked=0
    for l,(x,y) in enumerate(edges):
        shift=p[x]-p[y];shift[l]+=1
        dn=-shift[2:4];assert np.array_equal(B@dn,shift)
        a=[];b=[]
        for j,(v,n,m) in enumerate(rows):
            if v!=x:continue
            target=(y,n+dn[0],m+dn[1])
            if target not in ix:continue
            a.append(ix[target]);b.append(j)
            assert np.array_equal(flux[a[-1]]-flux[j],np.eye(7,dtype=int)[l])
            w=2*flux[j,l]+1
            for batt in range(11):
                if 0<=batt-w<=10:
                    assert np.sum(flux[j]**2)+batt==np.sum(flux[a[-1]]**2)+batt-w;battery_pairs+=1
                else:capacity_blocked+=1
        op=coo_matrix((np.ones(len(a)),(a,b)),shape=(d,d)).tocsr();T.append(op)
        W=diags(e*(flux[:,l]+.5))
        R=H_E@op-op@H_E-op@W
        err=max(err,np.max(np.abs(R.data),initial=0.))
        H_h-=t*(op+op.T)
    for j in range(2):
        a=[];b=[]
        for k,(x,n,m) in enumerate(rows):
            z=(x,n+int(j==0),m+int(j==1))
            if z in ix:a.append(ix[z]);b.append(k)
        S=coo_matrix((np.ones(len(a)),(a,b)),shape=(d,d)).tocsr()
        H_B-=K*(S+S.T)/2
        force.append(S)
    assert err<1e-12
    # Holonomy clockwise first plaquette: 0→1→4→3→0.
    W=T[4].T@T[2].T@T[5]@T[0];P0=diags([int(x==0) for x,n,m in rows])
    assert np.max(np.abs((W-force[0]@P0).data),initial=0.)==0
    H=H_E+H_B+H_h
    psi=np.zeros(d,complex);psi[ix[(0,0,0)]]=1
    # Field-mediated force current exact in dynamical coherent state.
    history=[]
    for s in [.2,.5,1.,2.]:
        z=expm_multiply(-1j*s*H,psi)
        curr=1j*(H_h@H_E-H_E@H_h)
        work_rate=0j
        for l,op in enumerate(T):
            D=op@diags(e*(flux[:,l]+.5))
            work_rate+=np.vdot(z,(1j*t*(D-D.T))@z)
        a=np.vdot(z,curr@z).real
        assert abs(a-work_rate.real)<1e-11
        history.append(dict(time=s,charge_electric_power=float(a),mean_electric=float(np.vdot(z,H_E@z).real),charge_left_prob=float(sum(abs(z[j])**2 for j,(x,n,m) in enumerate(rows) if x==0))))
    return dict(M=M,dimension=d,force_matrix_residual=err,battery_pairs=battery_pairs,capacity_blocked=capacity_blocked,current_history=history)

def propagation(M=2,e=1.,K=.8):
    rows=list(itertools.product(range(-M,M+1),repeat=2));ix={r:i for i,r in enumerate(rows)};d=len(rows)
    n=np.array(rows);S=[]
    for j in range(2):
        u=np.zeros((d,d))
        for a,r in enumerate(rows):
            q=list(r);q[j]+=1
            if tuple(q) in ix:u[ix[tuple(q)],a]=1
        S.append(u)
    H=np.diag(e/2*(3*n[:,0]**2+3*n[:,1]**2+(n[:,0]-n[:,1])**2))-K/2*(S[0]+S[0].T+S[1]+S[1].T)
    n2=np.diag(n[:,1]);comm=lambda a,b:a@b-b@a
    z=ix[(0,0)];q=ix[(1,1)]
    assert abs(comm(comm(H,n2),S[0])[q,z])<1e-12
    second=comm(comm(H,comm(H,n2)),S[0])[q,z]
    assert abs(second+e*K/2)<1e-12
    from scipy.linalg import expm
    samples=[]
    for t in [.1,.05,.025,.0125,.00625]:
        U=expm(-1j*t*H)
        x=comm(U.conj().T@n2@U,S[0])[q,z]
        samples.append([t,float(x.real/t**2)])
    assert abs(samples[-1][1]-e*K/4)<.001
    return dict(M=M,second_derivative_commutator=float(second),predicted=float(e*K/4),response=samples)

def battery(L):
    s=np.sqrt(2/(L+1))*np.sin(np.pi*np.arange(1,L+1)/(L+1))
    overlap=np.dot(s[:-1],s[1:])
    assert abs(overlap-np.cos(np.pi/(L+1)))<1e-12
    eig=eigh(np.diag(np.ones(L-1)/2,1)+np.diag(np.ones(L-1)/2,-1),eigvals_only=True)[-1] if L>1 else 0.
    assert abs(overlap-eig)<1e-12
    return dict(L=L,overlap=float(overlap),balanced_coherent_fidelity=float((1+overlap)/2),flat_overlap=(L-1)/L)
if __name__=='__main__':
    out=dict(source=[source(N,k) for N in (4,6,8,12) for k in (0.,.1,1.,5.,20.,100.)],moving=[moving(m) for m in (1,2,3)],propagation=[propagation(M) for M in (1,2,3)],battery=[battery(L) for L in (1,2,3,5,9,17,33,65)])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',len(out['source']),len(out['moving']),len(out['battery']))
    for q in out['source']:
        if q['N']==8 and q['K'] in (0.,1.,20.,100.):print(q)
    print(out['moving'][1],out['battery'][-2])
