"""Triangular complex gauge trial via simultaneous variation of beta and gamma."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
from pathlib import Path
from toe_20261218_flag_sources import sources,read
a=np.load(Path(__file__).with_name('toe_20261218_flag_sources.npz'))
x,y,U,V,g=[a[k] for k in ('x','y','U','V','g')]
base,basis=sources(x,U,y,V,True)
assert np.allclose(np.einsum('nki,nij,nkj->nk',base.conj(),np.linalg.inv(g),base).real,a['val'])
tr=np.arange(len(g))<3*len(g)//4
vol=np.linalg.det(g).real
fit=read('20261218_diagonal_flag')
m=abs(np.c_[x[:,:3],y[:,:3]])**2
m-=np.average(m[tr],axis=0,weights=vol[tr])
u=m@fit['coeff']
ratio=np.exp(u[:,[1,0]]-u[:,2:])*fit['history'][-1]['scale'][1:]
R=np.linalg.cholesky(np.linalg.inv(g)).conj().transpose(0,2,1)
def flat(F):
    return np.einsum('nij,nakj->naki',R,F)*(vol[:,None,None,None]*ratio[:,None,:,None])**.5
a=flat(base[:,None,1:])[:,0]
B=flat(basis).transpose(0,2,3,1)
rows=[]
for n in (1,2,3,4,5,6):
    Z=B[:,:,:,:n]
    c=np.linalg.lstsq(Z[tr].reshape(-1,n),-a[tr].ravel(),rcond=1e-10)[0]
    v=a+Z@c
    gain=[float(np.linalg.norm(v[t])**2/np.linalg.norm(a[t])**2) for t in (tr,~tr)]
    print(n,gain)
    rows.append(dict(columns=n,energy_ratio=gain,coeff=np.stack([c.real,c.imag],1).tolist()))
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
