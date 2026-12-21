"""Fit three singular-channel angles on a schedule read from an exchange ring."""
import numpy as np,json
from exchange_pulses import fit,model
from scipy.linalg import expm
from intrinsic_schedule import trace
def main():
    K=[1,2]*4
    seq=[e[3] for e in trace(K)[0]]
    H,E=model()
    out={}
    for s2 in (1.,.5,.2):
        c,s=np.sqrt(1-s2),np.sqrt(s2)
        target=np.array([[c,-s,0],[s,c,0],[0,0,1]])
        a=fit(target,np.array(seq))
        def replay(delta):
            x=E
            for j,t in zip(seq,a['times']):x=expm(-1j*(t+delta)*H[j])@x
            return float(np.linalg.norm(x-E@target))
        a["replay"]=replay(0)
        a["bias_1e-4"]=replay(.0001)
        assert a["replay"]<1e-7
        out[str(s2)]=a
    print(json.dumps(dict(gaps=K,route=seq,channels=out)))
if __name__=="__main__":main()
