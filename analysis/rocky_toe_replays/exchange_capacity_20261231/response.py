"""Error Gram channels and reversible energy responses."""
import sympy as s
from singlet import run,json
def report():
    mats=[s.eye(6) for _ in range(3)]
    for (i,j),row in run()['pairs_numerators_over_144']:
        c,w,b=[s.Rational(v,144) for v in row]
        for M,z in zip(mats,[(3*c-1)/8,(2*w-1)/3,(6*b-3*c-2*w+1)/24]):
            M[i,j]=M[j,i]=z
    ranks=[M.rank() for M in mats]
    assert ranks==[5,5,6]
    channels=[]
    for M in mats:
        channels.append(dict(spectrum={str(k):int(v) for k,v in M.eigenvals().items()},
                            cross=sorted(set(str(-2*M[0,j]) for j in range(1,6)))))
    return dict(syndromes=1+8*ranks[0]+3*ranks[1]+24*ranks[2],channels=channels)
if __name__=='__main__':print(json.dumps(report(),indent=2))
