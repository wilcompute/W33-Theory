"""Tree-level standard-embedding comparison on the Tian-Yau quotient."""
from pathlib import Path
import json
from itertools import combinations_with_replacement
import numpy as np
G=np.array([[-3,3,3],[3,-2,-1],[3,-1,-2]])
H=-np.ones(3)
def tri(x,y,z):
    return sum((v[:3]@G@w[:3])*(a[3:]@G@H)+(v[3:]@G@w[3:])*(a[:3]@G@H)
               for a,v,w in [(x,y,z),(y,z,x),(z,x,y)])/3
E=np.eye(6)
k=np.array([[[tri(i,j,h) for h in E] for j in E] for i in E])
def norm(J):
    M=k@J
    v=J@M@J/6
    tau=M@J/2
    K=(np.outer(tau,tau)/v**2-M/v)/4
    assert min(np.linalg.eigvalsh(K))>0
    F=np.linalg.inv(np.linalg.cholesky(K).T)
    T=np.einsum('ia,jb,kc,ijk->abc',F,F,F,k)/(8*v)
    # Crosscheck explicit matter metric with arbitrary Kcs value.
    cs=1.71
    mat=np.exp(cs/3)*(8*v)**(1/3)*K
    U=np.linalg.inv(np.linalg.cholesky(mat).T)
    assert np.allclose(T,np.einsum('ia,jb,kc,ijk->abc',U,U,U,k)*np.exp(cs/2)/np.sqrt(8*v))
    h=np.linalg.solve(F,2*J/np.sqrt(3))
    assert np.isclose(h@h,1)
    B=T@h
    assert np.allclose(B,(3*np.outer(h,h)-np.eye(6))/np.sqrt(3))
    gram=T.reshape(6,-1)@T.reshape(6,-1).T
    return dict(Y={''.join(str(i+1) for i in t):float(T[t]) for t in combinations_with_replacement(range(6),3)},
                basis=F.tolist(),h=h.tolist(),eigenvalues=np.linalg.eigvalsh(gram).tolist(),
                radial_masses=np.linalg.svd(B,compute_uv=False).tolist(),volume=v)
if __name__=='__main__':
    J=np.array(json.loads(Path(__file__).with_name('toe_20261217_chamber_charges.json').read_text())['geometry']['chamber'])
    ref=norm(200*J)
    out=dict(ray=J.tolist(),scale=200,standard=ref,symmetric=norm(-200*np.ones(6)))
    assert np.allclose(list(ref['Y'].values()),list(norm(400*J)['Y'].values()))
    print(ref['eigenvalues'],ref['radial_masses'],out['symmetric']['eigenvalues'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
