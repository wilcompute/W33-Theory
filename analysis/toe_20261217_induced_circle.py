"""Finite nonzero winding terms only. Compare fixed and induced Planck frames."""
from pathlib import Path
import numpy as np
import json
from scipy.special import zeta
from scipy.optimize import brentq
from scipy.integrate import quad
root=Path(__file__).with_name('toe_20261217_radion.json')
n=np.arange(1.,257)
rho=2.5186046135e-11
MP=2.435e27
target=rho/MP**4

def winding(x,p):
    a=n*x
    f=1+a if p==3 else 1+a+a*a/3
    g=-a*a if p==3 else -a*a*(1+a)/3
    h=a*a*(a-2) if p==3 else a*a*(a*a-2*a-2)/3
    return np.stack([f,g,h])@(np.exp(-a)/n**p)
def coeff(x,N,r):
    z=np.array([1.,0,0])
    B=3/(64*np.pi**6)*(13*zeta(5)*z-80*winding(x,5)+4*N*winding(r*x,5))
    C=((-4*zeta(3)*z+80*winding(x,3))/6+N*winding(r*x,3)/3)/(16*np.pi**4)
    return B,C
def run():
    for t in (.5,1.,4.):
        for p in (3,5):
            # Independent Schwinger integral of first winding
            from scipy.special import gamma
            value=quad(lambda u:u**(p/2-1)*np.exp(-u-t*t/(4*u)),0,np.inf)[0]/gamma(p/2)
            assert np.isclose(value,np.exp(-t)*(1+t+(t*t/3 if p==5 else 0)))
    rows=[]
    for row in json.loads(root.read_text())['original']:
        N,r=row['N'],row['r']
        B,C=coeff(row['roots'][0]['x'],N,r)
        assert np.isclose(B[1]/B[0],6)
        def station(x):
            b,c=coeff(x,N,r)
            return b[1]*c[0]-2*b[0]*c[1]
        grid=np.geomspace(.08,20,360)
        vals=list(map(station,grid))
        hits=[]
        for i in range(len(grid)-1):
            if vals[i]*vals[i+1]>=0:continue
            x=brentq(station,grid[i],grid[i+1])
            b,c=coeff(x,N,r)
            if c[0]<=0:continue
            hits.append(dict(x=x,V=b[0]/c[0]**2,curv=(b[2]*c[0]-b[1]*c[1]-2*b[0]*c[2])/c[0]**3))
        rows.append(dict(N=N,r=r,B=B.tolist(),C=C.tolist(),M_eV=np.sqrt(C[0])*(rho/B[0])**.25,
                         ratio=B[0]/C[0]**2/target,slope=6-2*C[1]/C[0],extrema=hits))
    pos=[q for t in rows for q in t['extrema'] if q['curv']>0 and q['V']>0]
    print('target',target,'positive',len(pos))
    for k in ['M_eV','ratio','slope']:print(k,min(t[k] for t in rows),max(t[k] for t in rows))
    print(rows[0])
    return dict(target=target,rows=rows,positive=pos)
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
