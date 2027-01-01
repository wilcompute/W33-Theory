"""Cyclic frames on a fixed internal record. Do not multiply independent band eigenvalues."""
from pencil import *
from math import prod
rng=np.random.default_rng(129)
out={}
for r in [.5,1.]:
    rows=[]
    for i,d in enumerate(dims):
        a,b=coins(r,0)
        W=lambda k:step(i,a,b,k)
        O=W(np.zeros(3))
        K=(O+O.T.conj())/2
        e=np.linalg.eigvalsh(K)
        cmin=min((1-e[-1])/2,(1+e[0])/2)
        errors=[]
        for k in [rng.normal(size=3) for _ in range(4)]:
            avg=sum(W(s*np.roll(k,j)) for j in range(3) for s in X)/12
            h=np.cos(2*k).mean()
            errors.append(float(np.max(abs(avg-h*O))))
            D=(avg+avg.T.conj())/2
            I=np.eye(4*d)
            T=np.block([[2*D,-I],[I,0*I]])
            G=np.block([[I,-D],[-D,I]])
            assert np.allclose(T.T.conj()@G@T,G)
        assert max(errors)<1e-12 and cmin>0
        rows.append(dict(sector=i,min_squared=float(cmin),zero_squared=float((1-e[-1])/2),
                         slope_zero=float(e[-1]/3),max_error=max(errors)))
    out[r]=rows
    print(r,[(x["sector"],round(x["min_squared"]**.5,8),round(x["slope_zero"],7)) for x in rows])
(p/'frames.json').write_text(json.dumps(out,indent=1)+'\n')
