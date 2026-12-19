from tangent import *
from scipy.optimize import minimize_scalar
def values(x,t):
    W=columns(x,t)
    out=[]
    for j in [0,1,2]:
        Z=W[:,[(j+1)%3,j,(j+2)%3]]
        links=abs(Z[:,1].conj()@Z[:,[0,2]])
        c=float(np.vdot(*tangents(Z).T).real)
        out.append([c,links.sum(),-np.sqrt(sum(links**2)+2*np.prod(links)*np.sqrt(max(0,1-c*c)))])
    return np.array(out)
def solve(x):
    y=values(x,np.pi/2)
    out=[]
    for j in range(3):
        def E(t):return values(x,t)[j,2]
        t=np.linspace(0,np.pi,501)
        k=np.argmin([E(i) for i in t])
        s=minimize_scalar(E,bounds=(t[max(k-1,0)],t[min(k+1,500)]),method='bounded')
        out.append([float(np.degrees(s.x)),float(s.fun)])
    return dict(right=y.tolist(),minima=out)
if __name__=='__main__':print(json.dumps([solve(r['z'][:3]) for r in json.load(open('trees.json'))],indent=2))
