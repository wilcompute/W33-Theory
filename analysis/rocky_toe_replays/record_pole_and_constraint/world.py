"""Charge-neutral sector of a quantum ring with dynamical flux, transport and a memory."""
from itertools import product,combinations
import numpy as np,json
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply,eigsh
from scipy.spatial.transform import Rotation

I=np.eye(3)
basis=np.array([I/np.sqrt(3),np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6)]
               +[(np.outer(i,j)+np.outer(j,i))/np.sqrt(2) for i,j in combinations(I,2)])
def rep(g):return np.einsum('aij,bij->ab',basis,g@basis@g.T)
rot=[Rotation.from_rotvec(t).as_matrix() for t in ([.47,.12,0],[0,.39,-.24])]
charges=[-1,1]
def states(n):
    # frame translated with the negative charge. Independent variables r, incoming E, bits, memory.
    for r,ein,z,m in product(range(n),range(3),product(range(2),repeat=n),range(2)):
        e=tuple((ein-1+int(i>=r))%3 for i in range(n))
        yield r,e,z,m
def build(n,sector,mu=.65,geometry=.18,write=.24):
    S=list(states(n))
    idx={s:i for i,s in enumerate(S)}
    L=[rep(u)[sector,sector] for u in rot]
    d=len(L[0])
    rows=[];cols=[];data=[];hops=[]
    def add(dest,amp,hop=0):
        k=idx[dest]
        for a,b in zip(*np.nonzero(amp)):
            rows.append(d*k+a);cols.append(d*l+b);data.append(amp[a,b]);hops.append(hop)
    B=np.eye(d)
    for l,(r,e,z,m) in enumerate(S):
        assert all((e[i]-e[i-1]+int(i==0)-int(i==r))%3==0 for i in range(n))
        # diagonal is halved before Hermitian completion
        energy=5+mu*np.count_nonzero(e)+.34*sum(z)+.27*m
        add(S[l],B*energy/2)
        if r==0 and m==0:add((r,e,z,1),-write*B)
        for i in range(n):
            if not z[i]:
                q=list(z);q[i]=1
                add((r,e,tuple(q),m),-.15*B)
        add((r,tuple((x+1)%3 for x in e),z,m),-.09*B)
        for i,charge in zip([0,r],charges):
            f=list(e);f[i]=(f[i]-charge)%3
            speed=.41*(1+geometry*(2*z[i]-1))
            if charge==-1:
                add(((r-1)%n,tuple(f[1:]+f[:1]),z[1:]+z[:1],m),-speed*L[z[i]],1)
            else:add(((r+1)%n,tuple(f),z,m),-speed*B,1)
    shape=(len(S)*d,)*2
    def part(q):
        A=coo_matrix((np.array(data)*(np.array(hops)==q),(rows,cols)),shape=shape).tocsr()
        A.eliminate_zeros()
        return A
    F=part(1);D=part(0)
    return S,D+D.T,F
def band(n,sector,mu=.65):
    S,D,F=build(n,sector,mu)
    rng=np.random.default_rng(701)
    def energy(k):
        z=np.exp(.5j*k)
        A=D+z*F+z.conjugate()*F.T
        return np.sort(eigsh(A,which='SA',k=2,tol=1e-12,v0=rng.normal(size=A.shape[0]),return_eigenvectors=False))
    E=energy(0)
    c=[2*(energy(k)[0]-E[0])/k**2 for k in (.01,.005)]
    slope=(4*c[1]-c[0])/3
    return dict(size=F.shape[0],mu=mu,
                rest=E[0],gap=E[1]-E[0],curvature=slope,coarse=c[0],response=E[0]*slope)
def evolve(n,geometry=.18,write=.24):
    S,D,F=build(n,slice(1,6),geometry=geometry,write=write)
    H=D+F+F.T
    initial=np.zeros((len(S),5))
    initial[S.index((0,(0,)*n,(0,)*n,0)),0]=1
    y=expm_multiply(-1j*H,initial.flatten(),start=0,stop=12,num=49)
    assert np.max(abs(np.linalg.norm(y,axis=1)-1))<1e-10
    energy=np.einsum('ij,ji->i',y.conj(),H@y.T).real
    p=np.sum(abs(y.reshape(len(y),len(S),5))**2,axis=-1)
    obs=p@np.array([[r==0,np.count_nonzero(e),sum(z),m] for r,e,z,m in S])
    def entropy(v):
        A=v.reshape(-1,2,5).transpose(1,0,2).reshape(2,-1)
        return 1-np.linalg.norm(A@A.conj().T)**2
    # Conditional feedback at identical bit flip rate: replace both transports by U0 separately in controls.
    return dict(max_drift=float(np.ptp(energy)),peak_memory_impurity=max(map(entropy,y)),
                coincidence_flux_bits_memory=obs[::8].tolist(),mean=obs[1:].mean(0).tolist())
if __name__=='__main__':


    b=[band(3,s,mu) for mu in (.35,.65,.95) for s in [slice(0,1),slice(1,6)]]
    motion=evolve(3)
    control=evolve(3,write=0)
    saved=rot[1];rot[1]=rot[0]
    uniform=evolve(3,geometry=0)
    rot[1]=saved
    assert motion['peak_memory_impurity']>.01 and control['peak_memory_impurity']<1e-10
    print(json.dumps(dict(bands=b,motion=motion,no_memory=control,uncoupled_links=uniform),indent=2))
