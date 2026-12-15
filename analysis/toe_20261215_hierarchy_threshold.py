"""Threshold constraints for a hypothetical three-complete-27 mass spectrum."""
import numpy as np
from scipy.special import expn
from scipy.optimize import brentq
import json
def main():
    zstar=brentq(lambda z:expn(2,z)-8/9,1e-12,1)
    xstar=expn(1,zstar)
    rows=[]
    for X in [13.241309256927092,15,20,25,30]:
        row={'X':X,'B':8*X,'necessary_max_ratio':float(np.sqrt(zstar/brentq(lambda z:expn(1,z)-(X-2*xstar),1e-30,100))),'equal_light':[]}
        for H in [1,2,5,10,100,1000]:
            z=brentq(lambda u:2*expn(1,u)+expn(1,u*H*H)-X,1e-30,100,xtol=1e-25)
            W=81*(2*expn(2,z)+expn(2,z*H*H))-234
            row['equal_light'].append([H,float(z),float(W)])
        rows.append(row)
    return dict(zstar=zstar,xstar=xstar,rows=rows)
if __name__=='__main__':print(json.dumps(main(),indent=2))
