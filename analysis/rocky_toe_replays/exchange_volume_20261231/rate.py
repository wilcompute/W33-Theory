"""Compare flat and slowly curved count densities using the same four bins."""
import numpy as np
import json
from growth import c

def test():
    z=np.array([.503,.825,1.047,1.276])
    a=np.array([1.99,2.2,2.571,2.71])
    s=np.array([.0855,.105,.112,.136])
    H=np.sqrt(.315*(1+z)**3+.685)
    out={}
    for key,X in dict(flat=H[:,None],root=np.sqrt(H)[:,None],
                      curved=np.column_stack((H,H*(1+z)**2))).items():
        def fit(i):
            w=(np.arange(4)!=i)/s
            b=np.linalg.lstsq(X*w[:,None],a*w,rcond=None)[0]
            return b,((a-X@b)/s)**2
        b,e=fit(-1)
        out[key]=dict(coefficients=b.tolist(),chi2=float(e.sum()),
                      heldout=float(sum(fit(i)[1][i] for i in range(4))))
        if key=='curved':
            d=-3*c*b[1]/b[0]
            out[key]["block_limit_z"]=float(np.sqrt((1-3/(5*c))*(-b[0]/b[1]))-1)
            out[key]["forward_limit_z"]=float(np.sqrt((1-1/(3*c))*(-b[0]/b[1]))-1)
            out[key].update(deficit_today=float(d),max_deficit=float(d*(1+z.max())**2),
                            all_forward=bool(np.all((1/c)/(1+b[1]/b[0]*(1+z)**2)<=3)))
    return out

if __name__=='__main__':print(json.dumps(test(),indent=2))
