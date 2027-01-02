"""Autonomous finite star-channel readiness; exact source and response checks."""
import itertools, math, json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator,eigsh

def build(n,k,edges):
    states=list(itertools.combinations(range(n),k));D=len(states);ix={a:i for i,a in enumerate(states)}
    Z=np.zeros((D,n));H=np.zeros((D,D));L=np.zeros((n,n))
    for i,j,w in edges:
        L[i,i]+=w;L[j,j]+=w;L[i,j]-=w;L[j,i]-=w
    for a,i0 in ix.items():
        s=set(a);Z[i0,list(a)]=1
        for i,j,w in edges:
            if (i in s)!=(j in s):
                b=tuple(sorted(s^{i,j}));H[i0,i0]+=w;H[ix[b],i0]-=w
    return H,Z,L

def graph(n):
    # weighted ring with an added chord; not translation invariance dependent
    return [(i,(i+1)%n,1.+.2*(i%3))for i in range(n)]+[(0,n//2,.7)]

def space(n,edges):
    H,Z,L=build(n,n//2,edges);w,Q=eigh(H)
    g=np.ones((len(H),len(H)))/len(H)
    E=w[:,None]+w[None,:];E[0,0]=np.inf
    def resolv(v,shift=0.):
        a=E.copy()+shift
        if shift:a[0,0]=shift
        return Q@((Q.T@v@Q)/a)@Q.T
    def Rsite(x):return np.outer(Z[:,x],Z[:,x])
    return H,Z,L,g,E,resolv,Rsite

def exact_response(n,x,y,z,delta):
    H,Z,L,g,E,R,site=space(n,graph(n));P=.25;A=.2;B=.8;f0=A+B*P
    ry=site(y);rx=site(x);rz=site(z);D=1-ry
    O=A+B*rx;O2=(A+B*rx)*(A+B*rz)
    out=[]
    for name,Ocur in [('lapse',O),('spatial',O2)]:
        mean=np.sum(g*g*Ocur);oc=Ocur-mean;v=B*(ry-P);off=math.sqrt(A*B)*D
        w0=R(v*g);we=R(off*g,delta)
        first=-2*np.sum(oc*g*w0)
        base=np.sum(w0*oc*w0)+2*np.sum(oc*g*R(v*w0))
        extra=np.sum(we*oc*we)+2*np.sum(oc*g*R(off*we))
        # Independent resolvent of full two-channel source without pre-expanded correction.
        d=len(H);Q=np.linalg.eigh(H)[1];w=np.linalg.eigvalsh(H)
        Q2=np.kron(Q,Q);ev=(w[:,None]+w[None,:]).ravel()
        ev[0]=np.inf
        def fullR(a):
            a=a.reshape(2,d*d);v0=Q2@((Q2.T@a[0])/ev);evsh=ev.copy();evsh[0]=0.;ve=Q2@((Q2.T@a[1])/(evsh+delta))
            return np.stack([v0,ve]).reshape(2,d,d)
        gs=np.stack([g,np.zeros_like(g)])
        def V(a):
            return np.stack([v*a[0]+off*a[1],off*a[0]+(B+A*ry-f0)*a[1]])
        W=fullR(V(gs));Oc=np.stack([oc,oc]);fd=-2*np.sum(gs*Oc*W);sd=np.sum(W*Oc*W)+2*np.sum(gs*Oc*fullR(V(W)))
        assert abs(fd-first)<2e-10 and abs(sd-base-extra)<2e-10,(fd,first,sd,base+extra)
        out.append(dict(observable=name,base_readiness=mean,first=first,second_frozen=base,second_ancilla=extra,second_total=sd,first_residual=abs(fd-first),second_residual=abs(sd-base-extra)))
    # independent first-order integration from eigenmode kernel; no full many-body R.
    ev,U=eigh(L);K=lambda a,b:U[a,1:]*U[b,1:]
    cx=K(x,y);cz=K(z,y);v=ev[1:];c=n/(4*(n-1));p=.5
    p2=(n-2)/(4*(n-1));p3=(n-4)/(8*(n-1))
    def integ(coeff,linear,quadratic):
        return 2*(linear*np.sum(coeff/v)+quadratic*np.sum(coeff[:,None]*coeff[None,:]/(v[:,None]+v[None,:])))
    ix=integ(cx,2*p*p*c,c*c);iz=integ(cz,2*p*p*c,c*c)
    ip=integ(cx+cz,2*p2*p*(p2-p3),(p2-p3)**2)
    pred=[-B*B*ix,-B*(A*B*(ix+iz)+B*B*ip)]
    for o,q in zip(out,pred):assert abs(o['first']-q)<2e-10
    return dict(n=n,x=x,y=y,z=z,ancilla_gap=delta,result=out,first_kernel_residual=max(abs(o['first']-q)for o,q in zip(out,pred)))

def star_checks():
    out=[]
    for r in range(1,9):
        m=2**r;N=m+1
        L=np.diag([m]+[1]*m).astype(float);L[0,1:]=-1;L[1:,0]=-1
        g=np.ones(N)/np.sqrt(N);q=np.zeros(N);q[0]=1
        e=(q*g-g/N)/np.sqrt((1/N)*(1-1/N))
        assert np.max(abs(L@g))<1e-10;assert np.max(abs(L@e-N*e))<1e-10
        if r<=5:
            es=np.linalg.eigvalsh(L);assert np.max(abs(es-np.array([0]+[1]*(m-1)+[N])))<1e-10
        A=F(1,N);B=1-A;p=F(1,2);P=p**r;f0=A+B*P;s=B*P/f0
        assert s==F(1,2)
        beta0=1-F(1,2*r);beta=F(1,2)+(beta0-F(1,2))/s
        assert beta==F(3,2)-F(1,r)
        assert (beta==1)==(r==2)
        out.append(dict(layers=r,star_vertices=N,base_ready=str(f0),beta=str(beta),selector_gap=1,selector_visible_gap=N))
    return out

def pair_ground(n,edges,y,z,eps1,eps2,delta):
    H,Z,L,g,_,R,site=space(n,edges);d=len(H);A=.2;B=.8
    def V(ry):
        v=np.zeros((2,2,d,d));v[0,0]=A+B*ry;v[1,1]=B+A*ry;v[0,1]=v[1,0]=np.sqrt(A*B)*(1-ry)
        return v
    vy=V(site(y));vz=V(site(z));D=4*d*d
    def action(w):
        a=w.reshape(2,2,d,d);out=np.empty_like(a)
        for i in range(2):
            for j in range(2):
                out[i,j]=H@a[i,j]+a[i,j]@H+(i+j)*delta*a[i,j]
                for k in range(2):out[i,j]+=eps1*vy[i,k]*a[k,j]+eps2*vz[j,k]*a[i,k]
        return out.ravel()
    if not eps1 and not eps2:return 0.
    initial=np.zeros((2,2,d,d));initial[0,0]=g
    op=LinearOperator((D,D),matvec=action,dtype=np.float64)
    e=eigsh(op,k=1,which='SA',v0=initial.ravel(),tol=1e-12,return_eigenvectors=False)[0]
    return float(e)

def payload():
    # Full payload sectors replace externally prescribed c-number source by the
    # actual positive gate F_y*(I-SWAP). Antisymmetry supplies source strength 2g.
    out=[]
    for label,n,edges,pairs in [
        ('weighted_ring6',6,graph(6),[(0,1),(0,2),(0,3)]),
        ('ring6',6,[(i,(i+1)%6,1.)for i in range(6)],[(0,1),(0,2)]),
        ('cube8',8,[(i,i^(1<<a),1.)for i in range(8)for a in range(3)if i<(i^(1<<a))],[(0,1),(0,3)])]:
      _,_,_,g,_,R,site=space(n,edges);A=.2;B=.8
      for y,z in pairs:
        a=B*(site(y)-.25)*g;b=B*(site(z)-.25)*g
        pred=-2*np.sum(a*R(b))
        for eps in (.04,.02,.01):
            e10=pair_ground(n,edges,y,z,eps,0.,1.5)
            e01=pair_ground(n,edges,y,z,0.,eps,1.5)
            e11=pair_ground(n,edges,y,z,eps,eps,1.5)
            q=(e11-e10-e01)/(eps*eps)
            assert abs(q-pred)<.015
            out.append(dict(geometry=label,y=y,z=z,epsilon=eps,predicted_mixed=pred,actual_mixed=q,energy10=e10,energy01=e01,energy11=e11))
    return out

def main():
    cases=[exact_response(n,x,y,z,D)for n in (4,6,8)for x,y,z in [(0,1,2),(0,n//2,n-1)]for D in (.3,2.,12.)]
    finite=[]
    for n in (4,6,8,16,64,256,1024,4096):
        p2=F(n-2,4*(n-1));A=F(1,5);B=1-A;P=F(1,4);f=A+B*P
        S=A*A+2*A*B*P+B*B*p2*p2
        ratio=f*(A+B*p2)/S
        assert ratio==1-F(1,4*n*n-10*n+7)
        finite.append(dict(n=n,endpoint_monopole=str(ratio),conditional_gamma=float(2*ratio-1)))
    out=dict(star_selection=star_checks(),finite_resolvents=cases,finite_spatial_monopole=finite,payload_sector_energies=payload(),scope='Local star single-token selector, supplied product-or-center gate and fixed half fillings; exact response and weak static conditional PPN coefficients, not tensor gravity.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS star selection, finite selector response, spatial response, payload sectors',len(cases),len(out['payload_sector_energies']))
if __name__=='__main__':main()
