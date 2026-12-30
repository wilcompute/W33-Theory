"""Exact flat conformal Regge Hessian and prescribed lapse-source response.
Replay: OPENBLAS_NUM_THREADS=1 python gravity.py
Requires numpy and sympy. No network or input files.
"""
import json,itertools as it
import numpy as np
import sympy as s
E=list(it.combinations(range(4),2))
p0=np.array([[0,0,0],[1,0,0],[1,1,0],[1,1,1]])
M=s.Matrix([[-1,-1,-1],[1,0,0],[0,1,0],[0,0,1]])
Bn=s.Matrix(6,4,lambda i,j:int(j in E[i]))
def exact_local():
    D={e:s.Integer(np.sum((p0[e[0]]-p0[e[1]])**2)) for e in E}
    d=lambda a,b:D[tuple(sorted((a,b)))] if a!=b else s.Integer(0)
    G=s.Matrix(3,3,lambda a,b:(d(0,a+1)+d(0,b+1)-d(a+1,b+1))/2)
    C=M*G.inv()*M.T
    J=s.zeros(6,4)
    for v in range(4):
        dd=lambda a,b:d(a,b)*(int(v==a)+int(v==b))
        dG=s.Matrix(3,3,lambda a,b:(dd(0,a+1)+dd(0,b+1)-dd(a+1,b+1))/2)
        dc=-M*G.inv()*dG*G.inv()*M.T
        for k,(i,j) in enumerate(E):
            a,b=sorted(set(range(4))-{i,j})
            q=-C[a,b]/s.sqrt(C[a,a]*C[b,b])
            dq=-dc[a,b]/s.sqrt(C[a,a]*C[b,b])-q*(dc[a,a]/C[a,a]+dc[b,b]/C[b,b])/2
            J[k,v]=s.simplify(-dq/s.sqrt(1-q*q)*s.sqrt(D[(i,j)]))
    H=-Bn.T*J/2
    expected=s.zeros(4)
    for i,w in enumerate([s.Rational(1,4),s.Rational(1,2),s.Rational(1,4)]):
        expected[i,i]+=w;expected[i+1,i+1]+=w;expected[i,i+1]-=w;expected[i+1,i]-=w
    assert H==expected
    weights=[s.Integer(0)]*3
    for perm in it.permutations(range(3)):
        for i,axis in enumerate(perm):weights[axis]+=-H[i,i+1]
    assert weights==[2,2,2]
    return dict(gram=str(G),barycentric_gram=str(C),length_weighted_angle_jacobian=str(J),local_hessian=str(H),assembled_axis_weights=list(map(str,weights)))
def lattice_tetra(n):
    pts=np.indices((n,n,n)).reshape(3,-1).T
    tet=[]
    for pm in it.permutations(range(3)):
        offsets=np.vstack([np.zeros((1,3),int),np.cumsum(np.eye(3,dtype=int)[list(pm)],axis=0)])
        x=(pts[:,None]+offsets[None])%n
        tet.append(np.ravel_multi_index(x.transpose(2,0,1),(n,n,n)))
    return np.concatenate(tet)
Ds=np.array([np.sum((p0[i]-p0[j])**2) for i,j in E])
I,J=np.array(E).T
Mn=np.array(M,float); B=np.array(Bn,float)
def tet_angles(u):
    sq=Ds[None]*np.exp(u[:,I]+u[:,J])
    d=np.zeros((len(u),4,4));d[:,I,J]=sq;d[:,J,I]=sq
    G=(d[:,0,1:,None]+d[:,None,0,1:]-d[:,1:,1:])/2
    C=Mn[None]@np.linalg.inv(G)@Mn.T[None]
    c=[]
    for i,j in E:
        a,b=sorted(set(range(4))-{i,j})
        c.append(-C[:,a,b]/np.sqrt(C[:,a,a]*C[:,b,b]))
    return np.arccos(np.clip(np.array(c).T,-1,1)),np.sqrt(sq)
ang0=tet_angles(np.zeros((1,4)))[0]
def regge(u,tet):
    an,le=tet_angles(u.ravel()[tet])
    x=-(an-ang0)*le
    K=np.zeros(u.size);np.add.at(K,tet.ravel(),((x@B)/2).ravel())
    return float(x.sum()),K.reshape(u.shape)
def lap(x):
    return 6*x-sum(np.roll(x,z,axis=j) for z,j in it.product([-1,1],range(3)))
def local_tests():
    rng=np.random.default_rng(301247); rows=[]; mx=0
    for n in [3,4,5,7]:
        tet=lattice_tetra(n);w=rng.normal(size=(n,n,n));w-=w.mean();w/=np.linalg.norm(w)
        v=rng.normal(size=w.shape);v/=np.linalg.norm(v)
        h=2*lap(w); q=float(np.sum(w*lap(w)))
        for eps in [.1,.01,.001]:
            S,K=regge(eps*w,tet)
            grad_err=float(np.linalg.norm(K-eps*h)/np.linalg.norm(eps*h))
            quad_err=abs(S/eps**2/q-1)
            hh=1e-5
            num=(regge(eps*w+hh*v,tet)[0]-regge(eps*w-hh*v,tet)[0])/(2*hh)
            residual=abs(num-np.sum(K*v));mx=max(mx,residual)
            assert abs(S-K.sum())<1e-12 and K.min()<0<K.max()
            if eps==.001:assert grad_err<.0005 and quad_err<.0005
            rows.append(dict(n=n,eps=eps,gradient_relative=grad_err,quadratic_relative=quad_err,min_curvature=float(K.min()),sum_curvature=S,schlafli_residual=residual))
    assert mx<1e-7
    return rows
def lattice_green(n):
    k=2*np.pi*np.fft.fftfreq(n)
    L=sum((2-2*np.cos(k)).reshape(tuple(n if i==j else 1 for i in range(3))) for j in range(3))
    L[0,0,0]=1
    f=1/L;f[0,0,0]=0
    return np.fft.ifftn(f).real
def embed(g,src):
    # point distribution as (integer coordinate, weight) pairs.
    return sum(w*np.roll(g,tuple(x),axis=(0,1,2)) for x,w in src)
def gravity_tests():
    rows=[]
    for n in [48,96,128]:
        g=lattice_green(n);target=np.full(g.shape,-1/g.size);target[0,0,0]+=1
        res=float(np.max(np.abs(lap(g)-target)));assert res<1e-12
        for r in [2,4,6,10,16]:
            if r>=n//3:continue
            # pure cubic Green has periodic background offset; force via centered difference
            axial=float(g[r,0,0]); force=float((g[r-1,0,0]-g[r+1,0,0])/2); box=np.arange(-r,r+1)%n
            flux=float(lap(g)[np.ix_(box,box,box)].sum())
            assert abs(flux-(1-(2*r+1)**3/g.size))<1e-10
            rows.append(dict(n=n,r=r,green=axial,force_scaled=4*np.pi*r*r*force,closed_box_flux=flux))
    return rows
def matter_tests():
    # Open 3^3 charged-neutral matter trap, kinetic plus potential energy.
    # Onsite lapse weights multiply local energy INCLUDING half each adjacent bond energy.
    n=3;coords=np.indices((n,n,n)).reshape(3,-1).T
    h=np.zeros((len(coords),len(coords),len(coords))); m=5.; t=.3
    for i,x in enumerate(coords):
        h[i,i,i]=m
        for j,y in enumerate(coords):
            if j>i and np.sum(np.abs(x-y))==1:
                v=np.eye(len(coords))[i]-np.eye(len(coords))[j]
                v=t*np.outer(v,v)/2
                h[i]+=v;h[j]+=v
    center=np.ravel_multi_index((1,1,1),(n,n,n)); rng=np.random.default_rng(3031)
    rows=[]; G=lattice_green(96)
    for bind in [.2,.8,1.4,2.2]:
        hh=h.copy();hh[center,center,center]-=bind;H=hh.sum(0)
        evals,vec=np.linalg.eigh(H);energy=float(evals[0]);v=vec[:,0]
        rho=np.einsum('j,ijk,k->i',v,hh,v)
        assert abs(rho.sum()-energy)<1e-12
        N=rng.normal(size=len(coords));step=1e-5
        D=np.einsum('i,ijk->jk',N,hh)
        response=(np.linalg.eigvalsh(H+step*D)[0]-np.linalg.eigvalsh(H-step*D)[0])/(2*step)
        assert abs(response-rho@N)<1e-7
        currents=np.array([[1j*(a@b-b@a) for b in hh] for a in hh])
        # d h_i / dt = i[H,h_i] = -div J_i
        continuity=float(np.max(np.abs(currents.sum(1)+1j*(H[None]@hh-hh@H[None]))));assert continuity<1e-14
        src=list(zip(coords-1,rho))
        for r in [6,12,20]:
            far=sum(w*G[tuple((np.array([r,0,0])-x)%96)] for x,w in src)
            # distant gradient normalized by point-source gradient, compare full energy and particle number.
            force=sum(w*(G[tuple((np.array([r-1,0,0])-x)%96)]-G[tuple((np.array([r+1,0,0])-x)%96)])/2 for x,w in src)
            point=(G[r-1,0,0]-G[r+1,0,0])/2
            rows.append(dict(binding=bind,energy=energy,source_total=float(rho.sum()),r=r,force_mass_ratio=float(force/point),uniform_lapse_derivative=energy,random_lapse_residual=float(abs(response-rho@N)),operator_current_residual=continuity))
    return rows
def stress_tests():
    # Centered local differences on Z^3 with compactly supported stress, embedded far from wrap.
    n=21;x=np.indices((n,n,n))-n//2
    rng=np.random.default_rng(30);f=np.zeros((n,n,n));f[8:13,8:13,8:13]=rng.normal(size=(5,5,5))
    def D(a,i):return (np.roll(a,-1,axis=i)-np.roll(a,1,axis=i))/2
    LL=-sum(D(D(f,i),i) for i in range(3))
    T=np.array([[int(i==j)*LL+D(D(f,i),j) for j in range(3)] for i in range(3)])
    div=np.array([sum(D(T[i,j],i) for i in range(3)) for j in range(3)])
    trace=np.trace(T,axis1=0,axis2=1)
    vd=sum(np.sum(x[i]*div[i]) for i in range(3))
    assert np.max(np.abs(div))<1e-12 and abs(trace.sum())<1e-12 and abs(trace.sum()+vd)<1e-12
    return dict(max_divergence=float(np.max(np.abs(div))),trace_sum=float(trace.sum()),virial_residual=float(abs(trace.sum()+vd)),nonzero_trace_norm=float(np.linalg.norm(trace)))

def nonlinear_backreaction():
    out=[]
    # Units 8*pi*G=a=1: projected exact K=rho, source correction total S,
    # quadratic gravitational self energy -rho L+rho/4.
    for n in [3,4]:
        tet=lattice_tetra(n);green=lattice_green(n)
        base=np.zeros((n,n,n));base[0,0,0]=1;base[1,1,1]=-1
        wlin=.5*(green-np.roll(green,(1,1,1),axis=(0,1,2)))
        for amp in [.3,.1,.03,.01]:
            rho=amp*base
            w=amp*wlin.copy()
            for iteration in range(40):
                S,K=regge(w,tet)
                residual=rho-(K-K.mean())
                if np.max(np.abs(residual))<1e-13:break
                w+=.5*np.fft.ifftn(np.fft.fftn(green)*np.fft.fftn(residual)).real
                w-=w.mean()
            S,K=regge(w,tet)
            err=float(np.max(np.abs(K-K.mean()-rho)))
            quadratic=float(amp**2*np.sum(base*wlin)/2)
            assert err<1e-11 and S>0 and abs(S-K.sum())<1e-12
            out.append(dict(n=n,amp=amp,constraint_residual=err,uniform_source_total=S,quadratic_binding_magnitude=quadratic,ratio=S/quadratic,mean_source_per_vertex=K.mean(),linear_geometry_relative=float(np.linalg.norm(w-amp*wlin)/np.linalg.norm(amp*wlin))))
    return out

if __name__=="__main__":
    print(json.dumps(dict(exact=exact_local(),local_tests=local_tests(),gravity=gravity_tests(),matter=matter_tests(),stress=stress_tests(),nonlinear_backreaction=nonlinear_backreaction()),indent=2))
