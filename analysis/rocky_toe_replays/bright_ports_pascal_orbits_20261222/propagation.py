import numpy as np,json,itertools
from numpy.linalg import eigvalsh,eigh
def central(q,f):
    if abs(f)<1e-15:return 0.,q/(q+1)
    p=q/(q+1);lo,hi=-.55,.55
    for _ in range(57):
        e=(lo+hi)/2
        if e**3-e-f*(e*e-p)>0:lo=e
        else:hi=e
    e=(lo+hi)/2
    return e,(e*e-p)/(3*e*e-1-2*f*e)
def curl(k):
    a,b,c=np.exp(1j*np.array(k))-1
    return np.array([[0,-c,b],[c,0,-a],[-b,a,0]])
def cross_H(k,t):
    C=curl(k);Z=np.zeros((3,3))
    return t*np.block([[Z,C.conj().T],[C,Z]])
def maxAbs(a):return float(np.max(abs(a)))
t=.12
res=[]
for q in [3,7,31,127]:
    p=q/(q+1);u=np.sqrt([1/(2*(q+1)),p,1/(2*(q+1))]);D=np.diag([-1.,0,1])
    worst=gauss=0.;zmin=1;fmax=0;ratios=[]
    for k in itertools.product(np.arange(8)*2*np.pi/8,repeat=3):
        M=cross_H(k,t);d=np.exp(1j*np.array(k))-1;f=t*np.linalg.norm(d)
        gauss=max(gauss,maxAbs(curl(k)@d),maxAbs(curl(k).conj().T@d.conj()))
        e=eigvalsh(np.kron(D,np.eye(6))+np.kron(np.outer(u,u),M))
        bare=eigvalsh(M)
        expected=[]
        for x in bare:expected.extend(eigvalsh(D+x*np.outer(u,u)))
        worst=max(worst,maxAbs(e-np.sort(expected)))
        if f>1e-10:
            c,z=central(q,f);ratios.append(c/f);zmin=min(z,zmin);fmax=max(fmax,f)
            assert abs(c-e[10])<1e-12 or abs(c-e[11])<1e-12
    assert gauss<1e-12 and worst<1e-12
    speeds=[]
    for n in [8,16,64,256,1024]:
        k=2*np.pi/n
        e,z=central(q,2*t*np.sin(k/2))
        speeds.append([n,e/k,z])
    res.append(dict(q=q,momenta=512,pole_speed=t*p,maximum_bare_frequency=fmax,residue_min=zmin,energy_ratio_range=[min(ratios),max(ratios)],gauss_residual=gauss,spectral_residual=worst,refinement=speeds))
print(json.dumps(res,indent=2))
