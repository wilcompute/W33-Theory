"""Multi-port true Regge-completion response. Python 3, NumPy, SciPy."""
import sys
import json
import numpy as np
from scipy.linalg import eigh, block_diag

def squish(x):
    return np.asarray(x).round(9).tolist()

def data(row):
    n=row["n"]
    hs=row["hs"]
    ports=np.array([h["moments"] for h in hs])
    raw=ports.sum(axis=0)
    rownames=("mean","odd-dipole","even-quadrupole","left-window")
    R=raw/np.linalg.norm(raw,axis=1)[:,None]
    # Also expose all six individual hinges for each fixed, dimensionless moment.
    U,bp,_=np.linalg.svd(ports.reshape(-1,4),full_matrices=False)
    assert bp[-1] > 1e-8*bp[0]
    static_exact=np.zeros((4,4)); static_lift=np.zeros((4,4))
    eigs=[];Bs=[];links=[]
    for typ,sz in [("minus",n),("plus",n-1)]:
        j=np.arange(1,sz+1)
        k=(2*j-1)*np.pi/(2*n+1) if typ=="minus" else j*np.pi/n
        lam=4*np.sin(k/2)**2
        V=np.sin(np.outer(k,np.arange(1,sz+1)));V/=np.linalg.norm(V,axis=1)[:,None]
        orig=np.array([[s["b"] for s in h[typ]] for h in hs]).transpose(0,2,1)
        fits=np.einsum("ij,ajk->iak",V,orig)
        diag=np.array([h[typ][0]["diag"] for h in hs])
        loc=np.array([[s["local"] for s in h[typ]] for h in hs]).sum(axis=0)
        # Off-diagonal local term obtained by polarization of known positive contacts.
        f=[]
        for h in hs:
            us,vs=np.asarray(h["Us"])/n**1.5,np.asarray(h["Vs"])*n**1.5
            f.append((us+(1 if typ=="minus" else -1)*vs)/np.sqrt(2))
        coeff=(np.arange(n)*(np.arange(n)-1))/2 if typ=="minus" else np.full(n,n/2)
        L=np.einsum("aqi,i,ari->qr",np.array(f),coeff,np.array(f))
        np.testing.assert_allclose(L.diagonal(),loc,rtol=3e-14,atol=1e-14)
        static_lift+=2*L-np.einsum("iaq,iar,i->qr",fits,fits,1/lam)
        # Orthogonal chain combinations outside each Lambda coupling span are dark.
        for j,ell in enumerate(lam):
            _,s,v=np.linalg.svd(fits[j],full_matrices=False)
            live=s>5e-13
            Bs.extend((s[:,None]*v)[live]); eigs.extend([ell]*sum(live))
        links.extend((d,b) for d,b in zip(diag,orig))
    for h in hs:
        u=np.sum(h["Us"],axis=1); v=np.sum(h["Vs"],axis=1)
        static_exact+=np.outer(u,v)+np.outer(v,u)
    assert np.max(abs(static_exact+static_lift))<1e-8
    return raw,R,np.array(eigs),np.array(Bs),links,static_exact,static_lift,bp

def kernel(ell,b,c,nu):
    # c clock rescales K -> c^2 K, B -> c B. nu is Euclidean frequency.
    j=nu*nu
    val=(1+j)*np.eye(4)+j*b.T@((1/(ell*(c*c*ell+j)))[:,None]*b)
    P=np.linalg.inv(val)
    return val,P

def model(ell,b,c,R):
    if not len(ell): raise ValueError()
    kin=b.T@((1/(ell*ell*c*c))[:,None]*b)
    # True physical normal modes of the full scalar SPD model; the tiny dropped
    # couplings appear only in combinations exactly dark by basis symmetries.
    z=np.block([[np.eye(4)+b.T@(b/ell[:,None]), c*b.T],
                [c*b,np.diag(c*c*ell)]])
    # Only low modes needed for list/cumulative residue; full for independent checks.
    E,T=eigh(z,subset_by_value=(-np.inf,50),check_finite=False)
    K=T[:4]
    mask=np.sum(K*K,axis=0)>1e-12
    E,K=E[mask],K[:,mask]
    assert E[0]>0
    w=(R@K)**2
    Fp=K[:,E <= 1]
    m=Fp@Fp.T
    return {"clock":c,"eigen_kinetic":squish(np.linalg.eigvalsh(kin)),
            "lowz":squish(E[:6]),"low_first_weights":squish(w[:,:4]),
            "low_z_le_1_weights":squish(np.diag(R@m@R.T)),
            "low_z_le_1_eig_mass":squish(np.linalg.eigvalsh(m))},(E,K)

def direct(links,c,nu):
    k=block_diag(*[np.diag(d)-np.eye(len(d),k=1)-np.eye(len(d),k=-1) for d,b in links])
    b=np.concatenate([b for d,b in links])
    a=np.block([[np.eye(4)+b.T@np.linalg.solve(k,b), c*b.T],
                [c*b,c*c*k]])
    p=np.linalg.inv(a+nu*nu*np.eye(len(a)))[:4,:4]
    return p,a

for row in json.load(open(sys.argv[1])):
    n=row["n"]
    raw,R,ell,b,links,sta,stb,bp=data(row)
    Fs=[]
    nus=[.25,1.,4.]
    for nu in nus:
        F0,P0=kernel(ell,b,1,nu); F1,P1=kernel(ell,b,n,nu)
        dif=P1-P0
        assert np.linalg.eigvalsh(F0-F1)[0] > 0
        assert np.linalg.eigvalsh(dif)[0] > 0
        Fs.append({"nu":nu,"resp_unit":squish(np.diag(R@P0@R.T)),
                   "resp_phys":squish(np.diag(R@P1@R.T)),
                   "difference_eig":squish(np.linalg.eigvalsh(dif)),
                   "relative":squish(eigh(P1,P0,eigvals_only=True)-1)})
    a,aa=model(ell,b,n,R)
    c,cc=model(ell,b,1,R)
    if n==8:
        for clock,x,y in [(1,c,cc),(n,a,aa)]:
            p,A=direct(links,clock,1)
            assert np.max(abs(p-kernel(ell,b,clock,1)[1]))<4e-13
            d,Q=eigh(A); v=Q[:4]
            v=v[:,d<50]
            d=d[d<50]
            mask=(v*v).sum(axis=0)>1e-12
            np.testing.assert_allclose(d[mask],y[0],atol=4e-12,rtol=1e-12)
            np.testing.assert_allclose((R@v[:,mask])**2,(R@y[1])**2,atol=4e-12,rtol=1e-11)
    S=np.linalg.norm(sta-np.outer(sta[:,0],sta[0,:])/sta[0,0])
    print(json.dumps({"n":n,"static_cross_norm":np.linalg.norm(sta),"static_cross_rank1_error":S,
          "static_compensation_error":np.max(abs(sta+stb)),"observable_gain":squish(np.linalg.norm(raw,axis=1)),
          "observable_condition":bp[0]/bp[-1],"static_identity":True,"imaginary":Fs,
          "fixed_length":a,"unit_link":c}),flush=True)
