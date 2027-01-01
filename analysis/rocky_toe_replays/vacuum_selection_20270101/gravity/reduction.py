"""Lorentzian torus EH reduction before lapse/shift fixing, and actual local Cartan loops.
Uses gowdy.py only, NumPy/SciPy."""
import numpy as np,itertools as it,json
from scipy.linalg import expm
from scipy.optimize import root
from pathlib import Path
from gowdy import *
eta=np.diag([-1.,1,1,1]);I=np.eye(4);ij=list(it.combinations(range(4),2))
gen=[]
for a,b in ij:
    K=np.zeros((4,4));K[a,b]=1;K[b,a]=-eta[a,a]/eta[b,b];gen.append(K)
gen=np.array(gen)
def lie(v):return np.einsum('i,ijk->jk',v,gen)
def rrr(v):return np.array([expm(lie(w))for w in v.reshape(4,6)])
def B(E):
    M=np.zeros((24,24))
    for p,(i,j) in enumerate(ij):
        for k,K in enumerate(gen):
            M[4*p:4*p+4,6*i+k]=K@E[:,j];M[4*p:4*p+4,6*j+k]=-K@E[:,i]
    return M
def T(E,Er,R):return np.concatenate([E[:,i]+R[i]@Er[i][:,j]-E[:,j]-R[j]@Er[j][:,i]for i,j in ij])
def links(E,Er):
    g=np.linalg.solve(B(E),-T(E,Er,[I]*4))
    p=root(lambda v:T(E,Er,rrr(v)),g,tol=1e-11)
    r=rrr(p.x);assert maxabs(T(E,Er,r))<5e-12
    assert max(maxabs(u.T@eta@u-eta)for u in r)<2e-12
    return r
def term(a,w,k,t,x,phase=0,cos=False):
    z=w*t+k*x+phase;F=np.cos(z)if cos else np.sin(z);D=-np.sin(z)if cos else np.cos(z)
    return np.array([a*F,a*w*D,a*k*D,-a*w*w*F,-a*w*k*F,-a*k*k*F])
def offshell(t,x):
    u=np.array([np.log(t),1/t,0.,-1/t**2,0.,0.])+term(.07,1,1,t,x)
    sigma=term(.1,1,-2,t,x,cos=True)+term(.05,2,1,t,x)
    P=term(.14,2,-1,t,x)+term(.12,1,1,t,x,cos=True)
    return u,sigma,P
def exact_jets(t,x,q,p,drop=False,perturb=False):
    f,l=reconstruct(t,q,p,drop)
    # gowdy field jet order value,t,x,tt,tx,xx
    P=np.array([eval_series(z,x)for z in f]);L=np.array([eval_series(z,x)for z in l])
    u=np.array([np.log(t),1/t,0.,-1/t**2,0.,0.]);sigma=(L-u)/4
    if perturb:sigma+=term(.06,1,1,t,x)
    return u,sigma,P
def full_jet(u,s,P):
    logs=np.stack([s,s,(u+P)/2,(u-P)/2])
    A=logs[:,0];D=np.zeros((4,4));D[:2]=logs[:,1:3].T
    DD=np.zeros((4,4,4));DD[0,0]=logs[:,3];DD[0,1]=DD[1,0]=logs[:,4];DD[1,1]=logs[:,5]
    g=np.diag(np.diag(eta)*np.exp(2*A));dg=np.array([np.diag(2*d*np.diag(g))for d in D])
    ddg=np.array([[np.diag((2*DD[a,b]+4*D[a]*D[b])*np.diag(g))for b in range(4)]for a in range(4)])
    return g,dg,ddg
def reduced(u,s,P):
    # Exact torus formula before conformal fixing of variations; evaluate E_ab at conformal base.
    r=np.exp(u[0]);a=np.exp(2*s[0]);gam=a*eta[:2,:2];gi=np.linalg.inv(gam);ei=eta[:2,:2]
    du=u[1:3];ds=s[1:3];dp=P[1:3]
    ddu=np.array([[u[3],u[4]],[u[4],u[5]]]);ddP=np.array([[P[3],P[4]],[P[4],P[5]]])
    Rg=2/a*(s[3]-s[5]);R4=Rg-2*np.trace(gi@ddu)-1.5*(du@gi@du)-.5*dp@gi@dp
    dr=r*du;ddr=r*(ddu+np.outer(du,du));C=np.zeros((2,2,2))
    for c,i,j in it.product(range(2),repeat=3):C[c,i,j]=(c==i)*ds[j]+(c==j)*ds[i]-ei[i,j]*(ei@ds)[c]
    Hess=ddr-sum(C[c]*dr[c] for c in range(2));box=np.trace(gi@Hess)
    E=gam*box-Hess+(np.outer(dr,dr)-.5*gam*(dr@gi@dr))/(2*r)-r/2*(np.outer(dp,dp)-.5*gam*(dp@gi@dp))
    return R4,E
def reduction_checks():
    rows=[]
    for kind in ['general_off_shell','vacuum','truncated_lambda','perturbed_sigma']:
        for t,x in [(.75,.4),(1.1,1.2),(1.6,2.0),(2.1,1.3)]:
            q,p=init(3)
            u,s,P=offshell(t,x)if kind=='general_off_shell'else exact_jets(t,x,q,p,kind=='truncated_lambda',kind=='perturbed_sigma')
            g,dg,ddg=full_jet(u,s,P);Ric,Rie=riemann(g,dg,ddg);scalar=np.trace(np.linalg.inv(g)@Ric)
            S,E=reduced(u,s,P);G=Ric-g*scalar/2;err=maxabs(np.exp(u[0])*G[:2,:2]-E)
            assert abs(scalar-S)<2e-12 and err<2e-12
            rows.append(dict(kind=kind,t=t,x=x,R4_identity=abs(scalar-S),metric_variation_identity=err,scalar=float(scalar),lapse_E_tt=float(E[0,0]),shift_E_tx=float(E[0,1]),Einstein=maxabs(G)))
    return rows
def curvature_site(t,x,h,perturb=False):
    q,p=init(2);cacheE={};cacheR={}
    xy=np.array([t,x])
    def E(n):
        key=tuple(np.asarray(n,int)[:2])
        if key not in cacheE:
            u,s,P=exact_jets(*(xy+h*np.array(key)),q,p,False,perturb)
            cacheE[key]=np.diag(np.exp(np.array([s[0],s[0],(u[0]+P[0])/2,(u[0]-P[0])/2])))
        return cacheE[key]
    def R(n):
        key=tuple(np.asarray(n,int)[:2])
        if key not in cacheR:
            n=np.asarray(n,int);cacheR[key]=links(E(n),[E(n+I[k])for k in range(4)])
        return cacheR[key]
    z=np.zeros(4,int);steps=np.eye(4,dtype=int)
    def plaquette(n,i,j,override=None):
        # override one four-dimensional link, not background all homogeneous copies
        def U(a,k):
            if override is not None and tuple(a)==tuple(override[0]) and k==override[1]:return override[2]
            return R(a)[k]
        W=U(n,i)@U(n+steps[i],j)@np.linalg.inv(U(n+steps[j],i))@np.linalg.inv(U(n,j))
        return (W-eta@W.T@eta)/(2*h*h)
    FF=np.zeros((4,4,4,4))
    for i,j in ij:FF[i,j]=plaquette(z,i,j);FF[j,i]=-FF[i,j]
    b=np.linalg.inv(E(z)).T
    scalar=2*sum(b[:,i]@FF[i,j]@eta@b[:,j]for i,j in ij)
    Ric=np.array([[sum(b[:,i]@FF[i,j]@E(z)[:,k]for i in range(4)) for k in range(4)]for j in range(4)])
    g=E(z).T@eta@E(z);Ein=(Ric+Ric.T)/2-g*(scalar/2)
    # exact continuum Ricci benchmark at base
    rr,Rie=riemann(*full_jet(*exact_jets(t,x,q,p,False,perturb)));s=np.trace(np.linalg.inv(g)@rr);G=rr-g*s/2
    # Independently vary one outgoing link with all other cells and coframes fixed.
    ds=[]
    def six_adjacent_action(k,new):
        tot=0.
        over=(z,k,new)
        for j in range(4):
            if j==k:continue
            a,b=sorted([j,k])
            for n in [z,z-steps[j]]:
                rec=np.linalg.inv(E(n)).T
                cur=plaquette(n,a,b,over)
                tot+=h**4*np.linalg.det(E(n))*2*(rec[:,a]@cur@eta@rec[:,b])
        return tot
    delta=2e-6
    for k,m in it.product(range(4),range(6)):
        base=R(z)[k]
        pp=six_adjacent_action(k,expm(delta*gen[m])@base)
        mm=six_adjacent_action(k,expm(-delta*gen[m])@base)
        ds.append((pp-mm)/(2*delta*h**3))
    return dict(t=t,x=x,h=h,perturbed=perturb,scalar_error=abs(scalar-s),Einstein_error=maxabs(Ein-G),lapse_error=abs(Ein[0,0]-G[0,0]),shift_error=abs(Ein[0,1]-G[0,1]),
        finite_lapse=float(Ein[0,0]),finite_shift=float(Ein[0,1]),exact_lapse=float(G[0,0]),exact_shift=float(G[0,1]),local_Palatini_variation=maxabs(ds))
def main():
    r=reduction_checks()
    f=[]
    for perturb in [False,True]:
        for t,x in [(1.13,.5),(1.52,1.45)]:
            for h in [.2,.1,.05,.025]:
                f.append(curvature_site(t,x,h,perturb))
    out=dict(reduced_metric_identities=r,actual_Cartan_response=f)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('reduced identity max',max(max(x['R4_identity'],x['metric_variation_identity'])for x in r),'response',[(x['h'],x['scalar_error'],x['local_Palatini_variation'])for x in f[:4]])
if __name__=='__main__':main()
