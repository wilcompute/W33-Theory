"""Local finite Cartan transport and chronological Bianchi identities.
Requires NumPy/SciPy. No repository/runtime inputs."""
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.optimize import root
from itertools import permutations
import json
from pathlib import Path
I=np.eye(3); Z=np.zeros((3,3))
pairs=[(0,1),(1,2),(2,0)]
sigma=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def cross(v):
    a,b,c=v
    return np.array([[0,-c,b],[c,0,-a],[-b,a,0]],float)
def vee(M):return np.array([M[2,1],M[0,2],M[1,0]])
def rot(a):return Rotation.from_rotvec(a).as_matrix()
def spin(a):
    n=np.linalg.norm(a)
    return np.cos(n/2)*np.eye(2)-1j*(.5 if n<1e-14 else np.sin(n/2)/n)*np.einsum('i,ijk->jk',a,sigma)
def pauli(v):return np.einsum('i,ijk->jk',v,sigma)
def maxabs(A):return float(np.max(np.abs(A)))
def B(E):
    J=np.zeros((9,9))
    for q,(i,j) in enumerate(pairs):
        J[3*q:3*q+3,3*i:3*i+3]=-cross(E[:,j])
        J[3*q:3*q+3,3*j:3*j+3]=cross(E[:,i])
    return J
def derivatives(fun,x,d=2e-6):
    return np.array([(fun(x+d*I[k])-fun(x-d*I[k]))/(2*d) for k in range(3)])
def coframe(label,x):
    a,b,c=x
    if label=='one_axis':return np.exp(.17*np.sin(a))*I
    if label=='conformal':return np.exp(.14*np.sin(a+b)+.11*np.cos(b+c)+.08*np.sin(c+a))*I
    if label=='shear':
        return np.array([[1+.13*np.cos(a+b), .11*np.sin(a+c), .09*np.cos(b)],
                         [.07*np.sin(b+c), 1+.12*np.cos(a+c), .10*np.sin(a)],
                         [.06*np.cos(c+b), .08*np.sin(a+b),1+.15*np.cos(b+c)]])
    raise ValueError(label)
def lc(fun,x):
    E=fun(x)
    d=derivatives(fun,x)
    v=np.concatenate([d[i,:,j]-d[j,:,i] for i,j in pairs])
    return np.linalg.solve(B(E),-v).reshape(3,3)
def lc_curv(fun,x):
    om=np.array([cross(v) for v in lc(fun,x)])
    d=derivatives(lambda u:np.array([cross(v) for v in lc(fun,u)]),x,d=1e-4)
    return np.array([d[i,j]-d[j,i]+om[i]@om[j]-om[j]@om[i] for i,j in pairs])
def tor_res(E,nexts,RR):
    return np.concatenate([E[:,i]+RR[i]@nexts[i][:,j]-E[:,j]-RR[j]@nexts[j][:,i] for i,j in pairs])
def links(fun,x,h):
    E=fun(x); nexts=[fun(x+h*I[k]) for k in range(3)]
    v0=np.linalg.solve(B(E),-tor_res(E,nexts,np.array([I,I,I])))
    out=root(lambda v:tor_res(E,nexts,rot(v.reshape(3,3))),v0,tol=1e-11)
    v=out.x.reshape(3,3); rr=rot(v); err=maxabs(tor_res(E,nexts,rr))
    assert err < 3e-12, (out.message,err)
    assert maxabs(np.linalg.det(rr)-1)<2e-13
    return rr,v,err
def hol(fun,x,h,with_gauge=False):
    # local cache for 8 vertices of cube
    cache={}
    def e(n):return fun(x+h*np.array(n))
    def R(n):
        n=tuple(n)
        if n not in cache:cache[n]=links(fun,x+h*np.array(n),h)
        return cache[n][0]
    o=np.zeros(3,int); steps=I.astype(int)
    Ws=[]; As=[]; paths={};disp={};spinphase=0.;loss=0.;loss_reverse=0.;spin_res=0.
    for i,j in pairs:
        p=R(o)[i]@R(steps[i])[j];q=R(o)[j]@R(steps[j])[i]
        W=p@q.T;Ws.append(W)
        # actual near-identity coherent spin lift, not a fitted curvature phase.
        def U(n,a):
            R(n);return spin(cache[tuple(n)][1][a])
        S=U(o,i)@U(steps[i],j)@U(steps[j],i).conj().T@U(o,j).conj().T
        spin_res=max(spin_res,max(maxabs(S@pauli(I[a])@S.conj().T-pauli(W@I[a])) for a in range(3)))
        b=np.linalg.inv(e(o)).T;normal=np.cross(b[:,i],b[:,j]);rho=(np.eye(2)+pauli(normal/np.linalg.norm(normal)))/2
        amp=np.trace(rho@S)
        spinphase+=4*np.linalg.norm(normal)*amp.real*amp.imag/(h*h)
        loss+=(4-abs(np.trace(S))**2)/6
        loss_reverse+=(4-abs(np.trace(S.conj().T))**2)/6
        k=3-i-j
        As.append((p-q)@e(steps[i]+steps[j])[:,k]*h)
    for seq in permutations(range(3)):
        pos=o.copy();P=I.copy();d=np.zeros(3)
        for i in seq:
            d+=h*P@e(pos)[:,i];P=P@R(pos)[i];pos=pos+steps[i]
        paths[seq]=P;disp[seq]=d
    cyc=[(0,1,2),(1,0,2),(1,2,0),(2,1,0),(2,0,1),(0,2,1)]
    bianchi=I.copy()
    for a,b in zip(cyc,cyc[1:]+cyc[:1]):bianchi=bianchi@paths[a]@paths[b].T
    # exact finite FIRST Bianchi: 3 first swaps are A, 3 last swaps zero
    firstswaps=[];lastswaps=[]
    for n,(a,b) in enumerate(zip(cyc,cyc[1:]+cyc[:1])):
        diff=disp[a]-disp[b]
        if n%2==0:firstswaps.append(maxabs(diff-As[n//2]))
        else:lastswaps.append(maxabs(diff))
    assert max(firstswaps+lastswaps)<5e-12
    assert maxabs(sum(As))<5e-12
    assert maxabs(bianchi-I)<5e-12
    return np.array(Ws),np.array(As),dict(torsion=max(x[2] for x in cache.values()),first=maxabs(sum(As)),second=maxabs(bianchi-I),word=max(firstswaps+lastswaps),individual_displacement=maxabs(As),allpaths=max(maxabs(d-f) for d in disp.values() for f in disp.values()),
        phase_scalar=float(spinphase),average_fidelity_loss_sum=float(loss),loss_reverse_difference=abs(loss-loss_reverse),spin_loop_residual=spin_res)
def scalar(E,F):
    b=np.linalg.inv(E).T
    return float(2*sum(b[:,i]@F[k]@b[:,j] for k,(i,j) in enumerate(pairs)))
def ricci(E,F):
    b=np.linalg.inv(E).T;FF=np.zeros((3,3,3,3))
    for k,(i,j) in enumerate(pairs):FF[i,j]=F[k];FF[j,i]=-F[k]
    return np.array([[sum(b[:,i]@FF[i,j]@E[:,k] for i in range(3)) for k in range(3)] for j in range(3)])
def curv(fun,x,h):
    Ws,As,s=hol(fun,x,h)
    F=(Ws-Ws.transpose(0,2,1))/(2*h*h)
    return F,s
def rnggauge(x):return np.array([.3*np.cos(x[1]+x[2]),.2*np.sin(x[0]),-.2*np.cos(x[0]+x[1])])
def phi(x):
    a,b,c=x
    return np.array([np.exp(1j*(.6*a-.8*b+.4*c))*(1+.1*np.sin(c)),
                     (.4+.2j)*np.exp(1j*(-.3*a+.5*b+.9*c))*(1+.2*np.cos(a))])
def spinor_exact(fun,x):
    E=fun(x); b=np.linalg.inv(E).T; om=lc(fun,x)
    p=phi(x);dp=derivatives(phi,x)
    return -1j*sum(pauli(b[:,i])@(dp[i]-.5j*pauli(om[i])@p) for i in range(3))
def spinor_fd(fun,x,h):
    V=lambda u:float(np.linalg.det(fun(u)))
    ch=lambda u:np.sqrt(V(u))*phi(u)
    b=lambda u:np.linalg.inv(fun(u)).T
    R0,v,_=links(fun,x,h);total=np.zeros(2,complex)
    for i in range(3):
        up=x+h*I[i]; dn=x-h*I[i]
        U=spin(v[i]); Ud=spin(links(fun,dn,h)[1][i])
        # link matrix in ordinary L²; backward is adjoint of forward
        M=pauli(b(x)[:,i])@U+U@pauli(b(up)[:,i])
        Md=pauli(b(dn)[:,i])@Ud+Ud@pauli(b(x)[:,i])
        total+=(-1j/(4*h))*(M@ch(up)-Md.conj().T@ch(dn))
    return total/np.sqrt(V(x))
def lattice_fermion(n):
    # periodic grid with supplied smooth sheared metric; build each block once.
    fun=lambda u:coframe('shear',u);h=2*np.pi/n
    nodes=list(np.ndindex(n,n,n));ids={v:k for k,v in enumerate(nodes)}
    HH=np.zeros((2*len(nodes),2*len(nodes)),complex)
    UU=np.zeros_like(HH);HG=np.zeros_like(HH);raw_def=0.;norm_def=0.
    for idx,node in enumerate(nodes):
        x=h*np.array(node);b=np.linalg.inv(fun(x)).T;Rr,vs,err=links(fun,x,h);g=spin(rnggauge(x));UU[2*idx:2*idx+2,2*idx:2*idx+2]=g
        for i in range(3):
            p=tuple((np.array(node)+I[i].astype(int))%n);j=ids[p];y=h*np.array(p);by=np.linalg.inv(fun(y)).T
            U=spin(vs[i]);gy=spin(rnggauge(y));M=-1j/(4*h)*(pauli(b[:,i])@U+U@pauli(by[:,i]))
            HGM=-1j/(4*h)*((g@pauli(b[:,i])@g.conj().T)@(g@U@gy.conj().T)+(g@U@gy.conj().T)@(gy@pauli(by[:,i])@gy.conj().T))
            a=slice(2*idx,2*idx+2);bidx=slice(2*j,2*j+2)
            HH[a,bidx]+=M;HH[bidx,a]+=M.conj().T
            HG[a,bidx]+=HGM;HG[bidx,a]+=HGM.conj().T
            # no positive scalar measure can match nonparallel reciprocal vector directions
            va=b[:,i];vb=Rr[i]@by[:,i]
            raw_def=max(raw_def,float(np.linalg.norm(np.cross(va,vb))/(np.linalg.norm(va)*np.linalg.norm(vb))))
            norm_def=max(norm_def,maxabs(U@pauli(by[:,i])@U.conj().T-pauli(vb)))
    her=maxabs(HH-HH.conj().T);gc=maxabs(UU@HH@UU.conj().T-HG)
    assert her<1e-13 and gc<1e-13 and norm_def<1e-12
    return dict(n=n,dimension=len(HH),hermiticity=her,gauge_covariance=gc,raw_density_alignment_obstruction=raw_def,spin_vector_intertwiner=norm_def)
def theorem_checks():
    # exact determinant formula for arbitrary coframe: det B(E) = det B(I)*(det E)^3
    # numerical check plus proof in report from coordinate basis changes.
    rng=np.random.default_rng(146)
    d0=np.linalg.det(B(I));errs=[];conditions=[]
    for i in range(100):
        E=I+.3*rng.normal(size=(3,3))
        if np.linalg.det(E)<.15:continue
        det=np.linalg.det(B(E));errs.append(abs(det-d0*np.linalg.det(E)**3)/abs(det));conditions.append(float(np.linalg.cond(B(E))))
    assert max(errs)<1e-11
    w=I.ravel();N=B(I)
    assert maxabs(N.T@N-(np.eye(9)+np.outer(w,w)))==0
    return dict(flat_determinant=float(d0),det_formula_max_relative_residual=max(errs),coframes_checked=len(errs),max_condition=max(conditions),flat_torsion_Hessian=np.linalg.eigvalsh(N.T@N).tolist())
def contraction_tests():
    rng=np.random.default_rng(532);rows=[]
    for k in range(64):
        E=I+.22*rng.normal(size=(3,3))
        if np.linalg.det(E)<.2:continue
        L=B(E);sv=np.linalg.svd(E,compute_uv=False)
        c=sv[0]/sv[-1]**2;M=sv[0]
        assert np.linalg.norm(np.linalg.inv(L),2) <= c+1e-12
        delta=.7/(4*c*(1+4*np.sqrt(3)*M*c))
        Es=[]
        for i in range(3):
            A=rng.normal(size=(3,3));Es.append(E+delta*A/np.linalg.norm(A,2))
        rad=4*np.sqrt(3)*c*delta;lips=2*c*(M*rad+delta)
        v=np.zeros(9);residuals=[]
        for it in range(40):
            f=tor_res(E,Es,rot(v.reshape(3,3)));residuals.append(maxabs(f))
            nex=v-np.linalg.solve(L,f)
            assert np.linalg.norm(nex)<=rad+1e-12
            if it>0:assert np.linalg.norm(nex-v)<=lips*np.linalg.norm(v-prev)+1e-13
            prev=v;v=nex
        assert residuals[-1]<1e-13
        rows.append(dict(delta=delta,radius=rad,Lipschitz=lips,initial_residual=residuals[0],final_residual=residuals[-1]))
    return dict(cases=len(rows),maximum_bound=max(r['Lipschitz'] for r in rows),max_final=max(r['final_residual'] for r in rows),rows=rows)
def main():
    points=[np.array([.23,.47,.61]),np.array([.83,1.13,1.73]),np.array([2.1,.5,1.8])]
    rows=[];gauge_err=[]
    for label in ['one_axis','conformal','shear']:
        fun=lambda x:coframe(label,x)
        for x in points:
            ref=lc_curv(fun,x);ss=scalar(fun(x),ref)
            if label=='one_axis':
                fp=.17*np.cos(x[0]);fpp=-.17*np.sin(x[0]);a=.17*np.sin(x[0])
                analytic=np.array([fpp*(np.outer(I[1],I[0])-np.outer(I[0],I[1])),
                                   fp*fp*(np.outer(I[2],I[1])-np.outer(I[1],I[2])),
                                   -fpp*(np.outer(I[2],I[0])-np.outer(I[0],I[2]))])
                assert maxabs(ref-analytic)<1e-6
                assert abs(ss-np.exp(-2*a)*(-4*fpp-2*fp*fp))<1e-6
            for h in [.2,.1,.05,.025]:
                rr,vs,err=links(fun,x,h);F,s=curv(fun,x,h);R=ricci(fun(x),F)
                assert abs(scalar(fun(x),F)-s["phase_scalar"])<2e-10 and s["spin_loop_residual"]<1e-12 and s["loss_reverse_difference"]<1e-14
                # gauge transform on coframe and neighbor-local solved links
                E=fun(x);g0=rot(rnggauge(x));ng=[rot(rnggauge(x+h*I[i])) for i in range(3)]
                ggfun=lambda x:rot(rnggauge(x))@fun(x)
                other=links(ggfun,x,h)[0]
                cov=maxabs(other-np.array([g0@rr[i]@ng[i].T for i in range(3)]))
                gauge_err.append(cov);assert cov<2e-11
                rows.append(dict(profile=label,point=x.tolist(),h=h,local_spin_error=maxabs(vs/h-lc(fun,x)),curvature_error=maxabs(F-ref),scalar_error=abs(scalar(fun(x),F)-ss),
                    symmetrized_Dirac_error=maxabs(spinor_fd(fun,x,h)-spinor_exact(fun,x)),ricci_antisymmetry=maxabs(R-R.T),gauge_covariance=cov,phase_scalar_exact_error=abs(scalar(fun(x),F)-s["phase_scalar"]),fidelity_curvature_squared_coeff=float(sum(np.linalg.norm(vee(z))**2 for z in ref)/6),**s))
    # direct longitudinal f(x) pointwise Berry obstruction: no change along y,z.
    fun=lambda x:coframe('one_axis',x);x=points[0];h=.025
    F,s=curv(fun,x,h);b=np.linalg.inv(fun(x)).T;RR,v,_=links(fun,x,h)
    vec=RR[1]@np.linalg.inv(fun(x+h*I[1])).T[:,1]
    align=np.linalg.norm(np.cross(b[:,1],vec))/(np.linalg.norm(b[:,1])*np.linalg.norm(vec))
    assert align>1e-4 and maxabs(F[1])>.01
    no_go=dict(point=x.tolist(),h=h,pointwise_Berry_yz_curvature=0.,actual_yz_curvature=maxabs(F[1]),raw_Dirac_density_alignment_failure=float(align))
    for label in ['one_axis','conformal','shear']:
        for x in points:
            q=[r for r in rows if r['profile']==label and r['point']==x.tolist()]
            for metric in ['local_spin_error','curvature_error','symmetrized_Dirac_error']:
                assert q[-1][metric]<q[0][metric]*.4, (label,metric,q[0][metric],q[-1][metric])
    out=dict(linear_unique=theorem_checks(),quantitative_contraction=contraction_tests(),refinement=rows,max_torsion=max(r['torsion'] for r in rows),max_first_Bianchi=max(r['first'] for r in rows),max_second_Bianchi=max(r['second'] for r in rows),max_exact_word_residual=max(r['word'] for r in rows),max_gauge_covariance=max(gauge_err),max_phase_scalar_error=max(r["phase_scalar_exact_error"] for r in rows),pointwise_and_density_no_go=no_go,nontrivial_cube_path_defect=max(r['allpaths'] for r in rows),finite_fermion=[lattice_fermion(n) for n in [5,7]])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print({k:v for k,v in out.items() if k!='refinement'})
if __name__=='__main__':main()
