"""Compact single-boundary wheel. Python 3 + NumPy. No external inputs."""
from math import gcd, pi, sin, sqrt
from itertools import product
import json
import numpy as np

def face_link_map(faces):
    n=len(faces)
    # Independent radial tree gauge is possible for each compact group element.
    for a in product(range(3), repeat=n):
        f=tuple((faces[j]+a[j]-a[(j+1)%n])%3 for j in range(n))
        assert sum(f)%3==sum(faces)%3

def minima(n):
    configs=list(product(range(3),repeat=n))
    by=[]
    for hol in range(3):
        legal=[f for f in configs if sum(f)%3==hol]
        penalty=min(sum(bool(x) for x in f) for f in legal)
        by.append(set(f for f in legal if sum(bool(x) for x in f)==penalty))
    assert list(map(len,by))==[1,n,n]
    unit=np.zeros((3,3))
    for a in range(3):
        for b in range(3):
            nr=0
            for f in by[a]:
                g=((f[0]+1)%3,)+f[1:]
                nr+=g in by[b]
            unit[b,a]=nr/sqrt(len(by[a])*len(by[b]))
    theory=np.zeros((3,3))
    theory[1,0]=theory[0,2]=1/sqrt(n)
    theory[2,1]=1/n
    assert np.allclose(unit,theory,atol=1e-15)
    if n<=6:
        # Independent exact topology: check radial spokes do not change W,
        # boundary link shift does. Test an asymmetric boundary field.
        face_link_map(tuple(j%3 for j in range(n)))
    return unit.tolist()

def guarded(n,t=1.,delta=2.):
    # At zero flux each nearest-face bond contributes zero. On exactly one
    # occupied face the number-conserving nearest-face hop is adjacency of C_n.
    a=np.zeros((n,n))
    for j in range(n): a[j,(j+1)%n]=a[(j+1)%n,j]=1
    h=delta*np.eye(n)-t*a
    ev,u=np.linalg.eigh(h)
    target=np.sort(delta-2*t*np.cos(2*pi*np.arange(n)/n))
    assert np.allclose(ev,target,atol=2e-14)
    assert abs(u[0,0]**2-1/n)<1e-14
    assert abs(ev[1]-ev[0]-4*t*sin(pi/n)**2)<2e-14
    return dict(N=n,edge_pole_weight=u[0,0]**2,excited_spacing=ev[1]-ev[0],
                critical_first_level_scaled=(ev[1]-ev[0])*n*n)

def roots():
    rows=[]
    for n in [3,4,5,6,7,8,9,12]:
        for q in [3,4,5,7,9,12]:
            pre=[[x for x in range(q) if (x*n-y)%q==0] for y in range(q)]
            exists=all(bool(d) for d in pre)
            assert exists==(gcd(n,q)==1)
            rows.append(dict(N=n,q=q,symmetric_section=exists,range_size=sum(bool(d) for d in pre)))
    return rows

if __name__=='__main__':
    print(json.dumps(dict(roots=roots(),compressed_boundary_shift={str(n):minima(n) for n in range(3,9)},
                         critical_hopping=[guarded(n) for n in (4,8,16,32,64,128)],
                         gapped_hopping=[guarded(n,delta=3) for n in (4,16,64)]),indent=2))
