"""Actual real-time electric and independent magnetic pulses on exact U(1) links.

Usage: python realtime_pulse.py PATH/analysis/toe_20261204_exact_maxwell.py
"""
import importlib.util,itertools as it,sys
from collections import defaultdict
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.csgraph import connected_components

def build(ref,dim,periodic,S):
    sites,_,edges,_,B,P,F=ref.graph(dim,periodic)
    tree=[]; parent=list(range(len(sites)))
    def root(i):
        while parent[i]!=i:i=parent[i]
        return i
    for j in range(len(edges)):
        a,b=map(root,np.flatnonzero(B[:,j]))
        if a!=b:parent[a]=b;tree.append(j)
    ch=[j for j in range(len(edges)) if j not in tree]
    Bt=B[:-1,tree]; iBt=np.rint(np.linalg.inv(Bt)).astype(int)
    assert np.array_equal(Bt@iBt,np.eye(len(tree)))
    X=np.zeros(((2*S+1)**len(ch),len(edges)),int)
    X[:,ch]=list(it.product(range(-S,S+1),repeat=len(ch)))
    X[:,tree]= -X[:,ch]@B[:-1,ch].T@iBt.T
    X=X[np.max(abs(X),axis=1)<=S]
    if periodic:X=X[np.all(X@F.T==0,axis=1)]
    assert not np.any(X@B.T)
    q2,G=np.linalg.eigh(P.T@P)
    k=np.flatnonzero(q2>1e-8)[0]
    ev=G[:,k]; pf=P@ev; q=np.sqrt(q2[k])
    idx={tuple(x):i for i,x in enumerate(X)}
    j1,j2,ha,ba,ga=[],[],[],[],[]
    KS=S*(S+1)
    for i,x in enumerate(X):
        for p,b in zip(P,pf):
            j=idx.get(tuple(x+p),None)
            if j is None:continue
            v=p!=0;z=(x+p)[v]
            a=np.prod(np.sqrt(1-x[v]*z/KS));c=1+(x[v]@x[v]+z@z)/(8*KS)
            j1.extend((j,i));j2.extend((i,j));ha.extend((-a,-a))
            ba.extend((1j*b*a,-1j*b*a));ga.extend((1j*b*a*c,-1j*b*a*c))
    sm=lambda f:coo_matrix((f,(j1,j2)),shape=(len(X),)*2).tocsr()
    H=sm(ha)+diags(np.sum(X*X,axis=1)/6)
    assert connected_components(H,directed=False)[0]==1
    Eel=diags(X@ev).tocsr()
    bb,gg=sm(ba),sm(ga)
    ens,V=eigh(H.toarray());g=V[:,0];h=ens-ens[0]
    el=Eel@g;be=bb@g;ge=gg@g
    assert np.linalg.norm(1j*(H@el-ens[0]*el)-be)<1e-10
    coef=(np.vdot(be,ge)/np.vdot(be,be)).real
    mag=gg-coef*bb
    assert abs(np.vdot(be,mag@g))<1e-10
    return H-diags([ens[0]]*len(g)),q,h,V,{'E':Eel,'dress':mag}

def pulse(H,V,h,O,omega,T,narea,tol=2e-11,drive=True,boxes=1):
    g=V[:,0].astype(complex); initial=O@g
    w=abs(V.T@initial)**2;w[0]=0; W=w.sum()
    assert W>1e-18
    # Total pulse envelope area normalized to sqrt(<O^2>_connected).
    lam=narea/(T*np.sqrt(W))
    tf=lambda d:np.exp(1j*d*T/2)*np.sinc(d*T/(2*np.pi*boxes))**boxes
    env=lambda t:1.0
    if boxes>1:
        spline=BSpline.basis_element(np.linspace(0,T,boxes+1),extrapolate=False)
        env=lambda t:boxes*spline(t)
    weights=w*abs(tf(h-omega)+tf(h+omega))**2
    result={"perturb":float(weights.sum()/W),"rwa":float(w@abs(tf(h-omega))**2/W)}
    target=np.isclose(h,omega,rtol=0,atol=1e-8)
    result["weight"]=float(w[target].sum()/W)
    result["pert_target"]=float(weights[target].sum()/weights.sum())
    if drive:
        def rhs(t,z):return -1j*(H@z+lam*env(t)*np.cos(omega*t)*(O@z))
        path=solve_ivp(rhs,(0,T),g,method='DOP853',atol=tol/10,rtol=tol)
        assert path.success
        end=path.y[:,-1]
        assert abs(np.linalg.norm(end)-1)<1e-8
        amps=V.T@end
        p=abs(amps[1:])**2
        result.update(real=float(4*p.sum()/narea**2),fraction=float((abs(amps[target])**2).sum()/p.sum()),absorption=float(p@h[1:]))
        groups=defaultdict(float)
        for hh,pp in zip(h[1:],p):groups[round(float(hh),8)]+=float(pp)
        result["dominant"]=sorted(groups.items(),key=lambda x:-x[1])[:2]
    return result

def main():
    spec=importlib.util.spec_from_file_location('maxwell_base',sys.argv[1]);ref=importlib.util.module_from_spec(spec);spec.loader.exec_module(ref)
    for case in ((2,True,1),(2,True,2),(3,False,2)):
        H,q,h,V,obs=build(ref,*case)
        g=V[:,0]
        ws={k:abs(V.T@(O@g))**2 for k,O in obs.items()}
        for w in ws.values():w[0]=0
        ie=np.flatnonzero(ws['E']>1e-12)[0]; wl=h[ie]
        wd=h[np.argmax(ws['dress'])] if ws['dress'].sum()>1e-18 else None
        print('case',case,'N',len(h),'q',q,'electric line',wl,'max-weight dress line',wd,flush=True)
        for k,w in ws.items():
            if w.sum()>1e-18:
                spec0=defaultdict(float)
                for x,p in zip(h,w/w.sum()):
                    if p>1e-10:spec0[round(x,8)]+=float(p)
                print('spectrum',k,'absolute norm2',w.sum(),'brightest',sorted(spec0.items(),key=lambda x:-x[1])[:8],flush=True)
            else:print('spectrum',k,'null',w.sum(),flush=True)
        lanes=[('E','resonant',wl),('E','detuned',wl+.28)]
        if wd is not None: lanes.extend([('dress','electric-line',wl),('dress','bright-dress',wd)])
        for pr,label,v in lanes:
            for u in (32,128):
                T=u/q
                A=pulse(H,V,h,obs[pr],v,T,.12)
                B=pulse(H,V,h,obs[pr],v,T,.06)
                print(pr,label,'qT',u,'w',v,'area=.12',A,'area=.06',B,flush=True)
                assert abs(B['real']-B['perturb'])<1e-3*max(.3,B['perturb'])
        if wd is not None:
            for tag,wn in [('electric-line',wl),('bright-dress',wd)]:
                bm=pulse(H,V,h,obs['dress'],wn,128/q,.06,boxes=6)
                print('six-box',tag,bm,flush=True)
                assert abs(bm['real']-bm['perturb'])<1e-3*max(.01,bm['perturb'])
            # On this single polarization, cancel the one common electric-frequency
            # eigenspace using a physically Hermitian combination of quadratures.
            ae=(V.T@(obs['E']@g))[np.isclose(h,wl,atol=1e-8,rtol=0)]
            ab=(V.T@(obs['dress']@g))[np.isclose(h,wl,atol=1e-8,rtol=0)]
            # E has real and magnetic has imaginary matrix elements; replacing E by
            # i[H,E] uses the proper conjugate quadrature and still preserves Gauss.
            EE=obs['E'];cur=1j*(H@EE-EE@H)
            ac=1j*wl*ae
            v=(np.vdot(ac,ab)/np.vdot(ac,ac)).real
            dark=obs['dress']-v*cur
            ar=V.T@(dark@g)
            frac_line=float(np.linalg.norm(ar[np.isclose(h,wl,atol=1e-8,rtol=0)])**2/np.linalg.norm(ar)**2)
            for tag,wn in [('electric-line',wl),('bright-dress',wd)]:
                d1=pulse(H,V,h,dark,wn,128/q,.06,boxes=1)
                d6=pulse(H,V,h,dark,wn,128/q,.06,boxes=6)
                print('dark',tag,'linear exact line weight',frac_line,'rectangle',d1,'six-box',d6,flush=True)
            ad=[pulse(H,V,h,dark,wl,128/q,a,boxes=6)['real'] for a in (.06,.03,.015)]
            print('dark-notch area scaling',ad,'successive ratio',[ad[i]/ad[i+1] for i in (0,1)],flush=True)
            assert frac_line<1e-20
            assert all(3.95<ad[i]/ad[i+1]<4.05 for i in (0,1))
        if case==(3,False,2):
            c1=pulse(H,V,h,obs['E'],wl,128/q,.06)
            c2=pulse(H,V,h,obs['E'],wl,128/q,.06,tol=2e-12)
            print('tight tolerance normalized yield diff',abs(c1['real']-c2['real']))
            assert abs(c1['real']-c2['real'])<1e-7
if __name__=='__main__':main()
