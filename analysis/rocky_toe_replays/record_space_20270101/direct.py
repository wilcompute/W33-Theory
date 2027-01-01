"""Small-torus independent check. Construct the exact step in position space along x."""
from heat import *
from scipy.special import i0e
def direct(n,t):
    h=2*np.pi/n
    j=np.arange(n)
    f=np.where(X[:,0][None,:]>0,1,-1)
    perm=np.eye(4*n).reshape(n,4,4*n)
    sh=perm[(j[:,None]-f)%n,np.arange(4)].reshape(4*n,4*n)
    def trace(e,mod):
        theta=np.arccos(1/np.sqrt(3))+e*np.cos(mod*j*h)
        C=np.zeros_like(sh,dtype=complex)
        for k,z in enumerate(theta):
            C[4*k:4*k+4,4*k:4*k+4]=coin([np.cos(z)**2,np.sin(z)**2/2,np.sin(z)**2/2])
        phases=np.exp(-1j*h*np.array([(x,y) for x in j for y in j])@X[:,1:].T)
        U=(sh@C)*np.tile(phases,(1,n))[:,:,None]
        w=np.linalg.eigvalsh((adj(U)-U)/(2j*h))
        return np.exp(-t*w*w).sum()
    h0=trace(0,0)
    eps=.0002
    def v(k):return (trace(eps,k)+trace(-eps,k)-2*h0)/(2*h0*eps**2)
    frozen,dynamic=v(0)/2,v(1)
    ref=calc(n,t)
    assert np.allclose([frozen,dynamic],ref[2:4],atol=2e-6,rtol=1e-6)
    return [n,t,frozen,dynamic,(dynamic-frozen)/t,ref[-1]]
out=[direct(n,.2) for n in (8,12,16)]
print(out)
# Heat kernel ratios of constant coins. Exact spatial lattice formula in infinite volume.
tests=[]
for prob in [(1/3,)*3,(.1,.3,.6),(.05,.15,.8)]:
    p=np.array(prob)
    for u in (100,1000,10000):
        x=u*p/2
        V=np.prod(i0e(x))*(np.pi*u)**1.5
        d=2*u*np.log(np.prod(i0e(x))/np.prod(i0e(x*(1+1/u))))
        tests.append([prob,u,float(V),float(np.prod(p)**(-.5)),float(d)])
    assert abs(d-3)<.003 and abs(V*np.sqrt(np.prod(p))-1)<.001
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(check=out,volumes=tests),indent=1)+'\n')
