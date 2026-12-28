"""Native frozen return checked against the diffusion tensor, without a Gaussian input."""
from native import *


def test(mask,n=112):
    h=rounds(mask)
    D=diffusion(h,.5)[0]
    k=2*np.pi*np.indices((n,n)).reshape(2,-1).T/n
    v=np.array([[1,0],[0,1],[-1,1]])
    steps=np.vstack([v,-v])
    M=np.broadcast_to(np.eye(7,dtype=complex),(len(k),7,7)).copy()
    for x in h[0]:
        i,j=divmod(int(x),7)
        z=np.exp(1j*(k@steps[list(ports).index(j-i)]))[:,None]
        M[:,i]=(M[:,i]+z*M[:,j])/2
        M[:,j]=z.conj()*M[:,i]
    eig=np.linalg.eigvals(M)
    out=[]
    for t in (4,8,16,32,64):
        ret=(eig**t).sum(axis=1).mean().real/7
        expected=np.sqrt(.75)/(4*np.pi*t*np.sqrt(np.linalg.det(D)))
        out.append([t,float(ret),float(ret/expected)])
    assert abs(out[-1][-1]-1)<.03
    return out


if __name__=='__main__':
    print(json.dumps([test(m) for m in [(0,1,3),(0,1,2)]],indent=2))
