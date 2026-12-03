"""Read regge_port.js output. Conservative one-metric-profile compression."""
import json, sys
import numpy as np
from scipy.optimize import brentq

def spectrum(n,hinges,physical):
    scale=n if physical else 1
    vals=[]
    for tag in ("minus","plus"):
        m=n if tag=="minus" else n-1
        j=np.arange(1,m+1)
        k=(2*j-1)*np.pi/(2*n+1) if tag=="minus" else j*np.pi/n
        # Normalized real eigenvectors of mixed or Dirichlet chain.
        V=np.sin(np.outer(k,np.arange(1,m+1)))
        V/=np.linalg.norm(V,axis=1)[:,None]
        b=np.array([h[tag]["b"] for h in hinges])
        weights=((V@b.T*scale)**2).sum(axis=1)
        vals.extend(zip(4*scale**2*np.sin(k/2)**2,weights))
    out=[]
    for lam,w in sorted(vals):
        if out and abs(lam-out[-1][0])<1e-11*lam:
            out[-1][1]+=w
        else: out.append([lam,w])
    lam,w=np.array(out).T
    active=w>1e-21
    return lam[active],w[active]

def result(n,hinges,physical):
    lam,w=spectrum(n,hinges,physical)
    def f(z): return 1-z-z*np.sum(w/(lam*(lam-z)))
    roots=[]
    for lo,hi in zip(np.r_[0,lam[:4]],lam[:5]):
        z=brentq(f,lo if lo==0 else np.nextafter(lo,np.inf),np.nextafter(hi,-np.inf),xtol=1e-14)
        r=1/(1+np.sum(w/(lam-z)**2))
        roots.append([z,r])
    assert abs(f(0)-1)<1e-12
    assert all(abs(f(z))<2e-7 for z,_ in roots)
    return {"lambda0":lam[0],"kernel_weight0":w[0],"metric_poles_z_and_weight":roots[:3],
            "kinetic_correction":np.sum(w/lam**2)}
for row in json.load(open(sys.argv[1])):
    n,hs=row["n"],row["hinges"]
    print(json.dumps({"n":n,"hinges":len(hs),"static":sum(h["actual"] for h in hs),
                      "static_match_error":sum(abs(h["actual"]+h["med"]) for h in hs),
                      "fixed_length":result(n,hs,True),"unit_link":result(n,hs,False)}))

# Independent unreduced coupled-matrix check, including dark degeneracies.
r=json.load(open(sys.argv[1]))[0]
n,hs=r["n"],r["hinges"]
from scipy.linalg import block_diag
from scipy.integrate import quad
Ks,Bs=[],[]
for h in hs:
    for tag in ("minus","plus"):
        d=np.array(h[tag]["diag"])
        K=np.diag(d)-np.eye(len(d),k=1)-np.eye(len(d),k=-1)
        Ks.append(n*n*K)
        Bs.extend(n*np.array(h[tag]["b"]))
K,b=block_diag(*Ks),np.array(Bs)
A=np.block([[np.array([[1+b@np.linalg.solve(K,b)]]),b[None,:]],[b[:,None],K]])
lam,V=np.linalg.eigh(A)
bright=V[0]**2>1e-14
reported=np.array(result(n,hs,True)["metric_poles_z_and_weight"])
assert np.allclose(lam[bright][:3],reported[:,0],rtol=1e-11,atol=1e-11)
assert np.allclose(V[0,bright][:3]**2,reported[:,1],rtol=1e-11,atol=1e-11)
assert np.isclose(1/np.linalg.inv(A)[0,0],1,atol=1e-12)
r=json.load(open(sys.argv[1]))[-1]
k=np.pi/2
I=quad(lambda x: np.sin(np.pi*x)*(np.sin(k*x)-x*k*np.cos(k*x)),0,1)[0]
assert max(np.ptp(h['raw']) for h in r["hinges"]) < 1e-11
c=sum((h["raw"][0]+h["a"]/4)**2 for h in r["hinges"])*I**2
static_c=2/np.pi**2 * sum(h["raw"][0]*h["a"] for h in r["hinges"])
assert abs(c-result(r["n"],r["hinges"],True)["kernel_weight0"])<.03
assert abs(r["n"]*sum(h["actual"] for h in r["hinges"])-static_c)<3e-5
print(json.dumps({"dense_check":True,"lowest_walk_kernel_weight_continuum":c,
                  "static_cross_times_n_continuum":static_c}))
