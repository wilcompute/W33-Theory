"""Recover squared currents using record growth under balanced-state perturbations."""
import numpy as np,json
from records import run
from itertools import combinations
ph=np.array([0.,.7,1.8,3.,4.4])
edges=list(combinations(range(5),2))
B=np.array([np.eye(5)[i]-np.eye(5)[j] for i,j in edges]).T
# regular cyclic tournament
J=np.array([1. if (j-i)%5 in (1,2) else -1. for i,j in edges])
J[[0,4,1]]+=[.4,.4,-.4]
assert np.linalg.norm(B@J)<1.e-13
def measure(x):
    bonds=[(i,j,a/np.sin(ph[j]-ph[i])) for (i,j),a in zip(edges,J+x)]
    return run(ph,bonds)['entropy_at_t']/1e-12
# Symmetric response is a quadratic plus a known fourth-order correction.
def response(x):
    correction=np.sum((x*(B.T@(B@x)))**2)
    return (measure(x)+measure(-x))/8-correction
U=.1*np.eye(len(edges))
r=np.array([response(x) for x in U])
M=np.diag(r)
for i,j in combinations(range(len(edges)),2):
    M[i,j]=M[j,i]=(response(U[i]+U[j])-r[i]-r[j])/2
P=np.linalg.pinv(B)
L=P.T@M@P/.01
recovered=np.array([-L[i,j] for i,j in edges])
err=np.max(abs(recovered-J**2))
assert err<.001
edge_error=err
# Unknown, unbalanced sparse Hamiltonian. Probe sites without touching links.
bonds=[(i,j,a/np.sin(ph[j]-ph[i])) for (i,j),a in zip(edges,J) if i+j!=4]
def site(f,t):
    return sum(run(ph,bonds,field=s*f,t=t)["entropy_at_t"] for s in (-1,1))/(2*t**4)
def probe(f):
    return (4*site(f,.0005)-site(f,.001))/3
base=probe(np.zeros(5))
singles=list(map(probe,np.eye(5)))
out=[]
for i,j in edges:
    est=(singles[i]+singles[j]-base-probe(np.eye(5)[i]+np.eye(5)[j]))/8
    truth=sum((a*np.sin(ph[k]-ph[l]))**2 for k,l,a in bonds if (k,l)==(i,j))
    out.append([i,j,truth,est])
error=max(abs(a-b) for _,_,a,b in out)
print(json.dumps(dict(edge_error=edge_error,site_error=error,site_pairs=out),indent=2))
assert error<1e-5
