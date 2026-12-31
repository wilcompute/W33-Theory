import itertools,json
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.linalg import eigvalsh,solve_continuous_lyapunov,expm

def incidence(L):
    sites=list(itertools.product(range(L),repeat=3));ix={s:i for i,s in enumerate(sites)};N=L**3
    plus=lambda x,i:tuple((v+(a==i))%L for a,v in enumerate(x))
    C=np.zeros((3*N,3*N));G=np.zeros((3*N,N))
    for x in sites:
        k=ix[x]
        for i in range(3):
            G[3*k+i,k]=-1;G[3*k+i,ix[plus(x,i)]]=1
        for p,(i,j) in enumerate([(0,1),(0,2),(1,2)]):
            r=3*k+p
            C[r,3*k+i]+=1;C[r,3*ix[plus(x,i)]+j]+=1
            C[r,3*ix[plus(x,j)]+i]-=1;C[r,3*k+j]-=1
    assert np.max(abs(C@G))==0
    eig=eigvalsh(C.T@C);pos=eig[eig>1e-8]
    theory=[]
    for k in sites:
        lam=4*sum(np.sin(np.pi*np.array(k)/L)**2)
        if lam>1e-8:theory.extend([lam,lam])
    assert np.max(abs(pos-np.sort(theory)))<1e-9
    return dict(L=L,rank=len(pos),nullity=3*N-len(pos),min_lambda=float(pos.min()),max_lambda=float(pos.max()),gauss_residual=0)

def mode(lam,g=.7,eta=.4,v=1.3,r=.2,a=.5):
    w=v*np.sqrt(lam);Gamma=g*eta*lam
    A=np.array([[-Gamma,1],[-w*w,-Gamma]])
    D=np.diag([g*eta**2*lam,(g+r*a*a)*lam])
    V=solve_continuous_lyapunov(A,-D)
    ev=np.linalg.eigvals(A);assert np.max(abs(np.sort_complex(ev)-np.sort_complex(np.array([-Gamma-1j*w,-Gamma+1j*w]))))<1e-10
    # B=sqrt(lambda)q, static response to -f B; p response to -f p.
    J=np.array([[0,1],[-1,0]])
    f=np.array([np.sqrt(lam),0]);sus=float(f@np.linalg.solve(A,J@f))
    fp=np.array([0,1]);susp=float(fp@np.linalg.solve(A,J@fp))
    assert abs(sus-lam/(w*w+Gamma*Gamma))<1e-9
    assert abs(susp-w*w/(w*w+Gamma*Gamma))<1e-9
    ene=.5*(w*w*V[0,0]+V[1,1]);expected=(g*eta*eta*w*w+g+r*a*a)/(4*g*eta)
    assert abs(ene-expected)<1e-8
    assert np.linalg.det(V)>=.25-1e-8
    # direct adjoint first-moment kick average is identity; diffusion on p only.
    kicks=np.array([[0,a*np.sqrt(lam)],[0,-a*np.sqrt(lam)]])
    assert np.max(abs(kicks.mean(0)))==0
    assert np.max(abs(r*kicks.T@kicks/2-np.diag([0,r*a*a*lam])))<1e-12
    # direct real-time commutator Green function with local magnetic probe
    t=1/w
    response=-float(f@expm(A*t)@J@f)
    exact=lam*np.exp(-Gamma*t)*np.sin(w*t)/w
    assert abs(response-exact)<1e-10
    return dict(lambda_=lam,omega=w,linewidth=Gamma,relative_width=Gamma/w,chi_B=sus,chi_E=susp,energy=ene,occupation=ene/w-.5,variance_p=float(V[1,1]),variance_B=float(lam*V[0,0]),uncertainty=float(np.linalg.det(V)),retarded_one_rad=response)
if __name__=='__main__':
    iv=[incidence(L) for L in (2,3,4)]
    out=[]
    for L in (4,8,16,32,64,128,256,512,1024):
        m=mode(4*np.sin(np.pi/L)**2);m['L']=L;out.append(m)
    assert out[-1]['relative_width']<.002
    assert abs(out[-1]['chi_B']-1/1.3**2)<1e-5
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(incidence=iv,scales=out,controls=[mode(1.,r=0),mode(1.,r=.2)]),indent=2)+'\n')
    print('PASS',iv);print(out[0]);print(out[-1])
