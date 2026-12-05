"""Exact-clock evolution on a finite rotor regulator of an open cube."""
from itertools import product,combinations
import argparse
import numpy as np
from scipy.fft import fftn,ifftn
from scipy.linalg import qr

def graph():
    pts=list(product(range(2),repeat=3))
    ed=[(r,i) for r in pts for i in range(3) if r[i]==0]
    B=np.zeros((8,12),dtype=int)
    def e(r,i):return ed.index((tuple(r),i))
    for j,(r,i) in enumerate(ed):
        p=list(r);p[i]+=1
        B[pts.index(r),j]=-1;B[pts.index(tuple(p)),j]=1
    _,_,pivot=qr(B[:-1],pivoting=True)
    tree=pivot[:7];ch=pivot[7:]
    C=np.zeros((12,5),dtype=int)
    C[ch]=np.eye(5,dtype=int)
    C[tree]=np.rint(np.linalg.solve(B[:-1,tree],-B[:-1,ch])).astype(int)
    assert not np.any(B@C)
    faces=[]; info=[]; out=[]
    for i,j in combinations(range(3),2):
        k=3-i-j
        for s in range(2):
            r=np.zeros(3,dtype=int);r[k]=s
            a=r.copy();a[i]+=1;b=r.copy();b[j]+=1
            f=np.zeros(12,dtype=int)
            f[[e(r,i),e(a,j),e(b,i),e(r,j)]]=[1,1,-1,-1]
            assert not np.any(B@f) and np.array_equal(C@f[ch],f)
            faces.append(f[ch]);info.append((i,j,s));out.append((2*s-1)*(-1)**k)
    F=np.array(faces);out=np.array(out)
    assert not np.any(out@F) and abs(round(np.linalg.det(F[:5])))==1
    # Exact open/zero-padded Q=(T_i-1)^2 electric prescription.
    N=[]
    for i in range(3):
        Q=[]
        for ax in range(3):
            if ax==i:continue
            others=[k for k in range(3) if k!=i and k!=ax]
            for u in range(2):
                for x in range(-2,2):
                    row=np.zeros(12,dtype=int)
                    for v,c in enumerate([1,-2,1]):
                        if not 0<=x+v<2:continue
                        r=[0]*3;r[i]=x+v;r[others[0]]=u
                        row[e(r,ax)]=c
                    Q.append(row)
        Q=np.array(Q);N.append(C.T@(np.eye(12,dtype=int)+Q.T@Q)@C)
    return F,np.array(info),out,np.array(N),C

def run(n,tmax,couplings):
    F,info,out,N,C=graph();dt=1/260
    tab=np.indices((n,)*5,dtype=np.int64).reshape(5,-1)
    shape=(n,)*5
    signed=lambda x:(x+n//2)%n-n//2
    flux= signed(F@tab);angles=flux*(2*np.pi/n)
    charge=(out@flux)//n
    assert not np.any((out@flux)%n)
    defect=charge!=0
    vbase=(1-np.cos(angles)).sum(axis=0)
    v=[]
    for a in range(3):
        select=(info[:,:2]==a).any(axis=1)
        # The open cube has exactly one base plaquette per row in its tangential directions:
        # the three Q characters have coefficients +1,-2,+1 multiplying the same flux.
        v.append((vbase+(2*(1-np.cos(angles[select]))+1-np.cos(2*angles[select])).sum(axis=0)).reshape(shape))
    k=signed(tab)
    evar=np.sum((C@k)**2,axis=0)
    E=[np.einsum('in,ij,jn->n',k,M,k,optimize=True).reshape(shape) for M in N]
    center=np.linalg.solve(F[:5],out[:5]*np.pi/3)
    bare_angles=(F@center)[:,None]
    obs=np.sin(angles[1]);source=np.sin(angles[0]); kick=.15
    w0=np.exp(-2.0*vbase)
    w1=np.exp(-2.0*(1-np.cos(angles-bare_angles)).sum(axis=0))
    norm=lambda w:w/np.linalg.norm(w)
    w0,w1=norm(w0),norm(w1)
    print('n',n,'states',n**5,'defect cells',np.bincount(charge+2,minlength=5).tolist(),'prep P(defect)',float(np.sum(w0[defect]**2)),float(np.sum(w1[defect]**2)),flush=True)
    initial=np.stack([w0*np.exp(1j*kick*source),w0*np.exp(-1j*kick*source),w1*np.exp(1j*kick*source),w1*np.exp(-1j*kick*source),np.ones_like(w0)/np.sqrt(n**5)]).reshape((5,)+shape)
    axes=tuple(range(1,6))
    for g2 in couplings:
        psi=initial.copy()
        eta=dt*g2;kap=dt/g2
        ue=[np.exp(-.5j*eta*e) for e in E]
        ub=[np.exp(-1j*kap*vv) for vv in v]
        # The exact revival can be represented without floating exponent drift.
        if abs(eta-2*np.pi)<1e-12:
            for e in E:assert not np.any(e%2)
            ue=[np.ones(shape,dtype=complex)]*3
        for t in range(tmax+1):
            if t in {0,16,48,96,tmax}:
                q=np.abs(psi.reshape(5,-1))**2
                b=q@obs
                assert np.max(abs(q.sum(1)-1))<1e-10
                pb=np.array(q[:,defect].sum(1))
                ev=(np.abs(fftn(psi,axes=axes,norm='ortho').reshape(5,-1))**2)@evar
                print('g2',round(float(g2),9),'tick',t,'cross',np.round((b[::2][:2]-b[1::2])/(2*kick),8).tolist(),
                      'defect',np.round((pb[0],pb[2],pb[4]),8).tolist(),'E2',np.round((ev[0],ev[2],ev[4]),8).tolist(),flush=True)
            if t==tmax:break
            for a in range(3):
                psi*=ub[a]
                psi=ifftn(fftn(psi,axes=axes,norm='ortho')*ue[a],axes=axes,norm='ortho')

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('n',type=int);a.add_argument('ticks',type=int)
    a.add_argument('g2',type=float,nargs='*',default=[1.,3.,2*np.pi*260,2*np.pi*260+.25])
    r=a.parse_args(); assert r.n%2==1;run(r.n,r.ticks,r.g2)
