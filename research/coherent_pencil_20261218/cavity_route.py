"""Three-rail atom-cavity parity and a balanced qutrit controlled phase."""
from parity_source import run
import numpy as np,json,itertools
I=np.eye(2);pi=np.pi;w=np.exp(2j*pi/3)
def response(C,eta,d):
    b=1-1j*d
    z=b+C/b
    return np.stack([1-2*eta/z,-2*np.sqrt(eta*(1-eta))/z,2*np.sqrt(eta*C)/(b*z)],-1)
def evaluate(C,eta,sigma,err,source,n=15):
    x,weights=np.polynomial.hermite.hermgauss(n)
    x*=np.sqrt(2)*sigma;weights/=np.sqrt(pi)
    r,s=[response(c,eta,x) for c in (0,C)]
    for a in r,s:assert np.allclose(np.sum(abs(a)**2,axis=1),1)
    # Atom |+>, read X minus. A cavity loss can also herald odd.
    odd=weights@((1-err)*abs(r-s)**2+err*abs(r+s)**2)/4
    a=odd.sum();p=odd[0];u,v,z=source
    accept=u*err**2+v*a*err+z*a*a
    # Two independent frequency variables retained on repeated visits.
    d,e=np.meshgrid(x,x)
    weights2=np.outer(weights,weights).ravel()
    def op(freq,angle):
        u,v=[response(c,eta,freq.ravel())[:,0,None,None] for c in (0,C)]
        X=np.array([[0,np.exp(-1j*angle)],[np.exp(1j*angle),0]])
        return ((v+u)*I+(v-u)*X)/2
    A,B=op(d,0),op(e,-pi/3)
    def gate(balanced,echo=None):
        cols=[]
        for i,j in itertools.product(range(3),repeat=2):
            psi=np.broadcast_to([1.,0.],(len(weights2),2)).copy()
            for l,m in itertools.product(range(3),repeat=2):
                if balanced and l==m:continue
                if not balanced and (l*m)%3==0:continue
                Bl=B if balanced or l*m%3==1 else op(e,pi/3)
                for ok,M in [(i==l,A),(j==m,Bl)]*2:
                    if ok and echo is not None:
                        common=np.trace(M,axis1=1,axis2=2)[:,None,None]*I/2
                        M=(M-np.exp(1j*echo)*(2*common-M))/2
                    if ok:psi=np.einsum('nij,nj->ni',M,psi)
            target=w**((i-j)**2 if balanced else i*j)
            cols.append(psi/target)
        T=np.stack(cols,axis=1)
        survival=weights2@np.mean(np.sum(abs(T)**2,axis=2),axis=1)
        overlap=weights2@np.sum(abs(T.mean(axis=1))**2,axis=1)
        return dict(survival=survival,conditional_process=overlap/survival,
            atom_return=weights2@np.mean(abs(T[:,:,0])**2,axis=1)/survival)
    clean=gate(True,0.)
    predicted=(weights@(abs((s[:,0]-r[:,0])/2)**8))**2
    assert abs(clean['survival']-predicted)<1e-10 and abs(clean['conditional_process']-1)<1e-10
    return dict(filtered=clean,phase_offset=gate(True,.02),C=C,eta=eta,sigma=sigma,odd_ports=odd.tolist(),herald=accept,
                good=z*p*p,fidelity=z*p*p/accept,balanced=gate(True),short=gate(False))
if __name__=='__main__':
    src=run(100,.95,.998,.01)['survivors']
    rows=[evaluate(c,e,s,.01,src) for c,e,s in [(1e12,1,0),(20,.98,.02),(100,.995,0),(100,.995,.02),(100,.995,.1),(500,.999,.02)]]
    for key in ('balanced','short'):assert abs(rows[0][key]['conditional_process']-1)<1e-10
    check=evaluate(100,.995,.1,.01,src,31)
    assert abs(check['balanced']['conditional_process']-rows[4]['balanced']['conditional_process'])<1e-8
    print(json.dumps(rows,indent=2))
