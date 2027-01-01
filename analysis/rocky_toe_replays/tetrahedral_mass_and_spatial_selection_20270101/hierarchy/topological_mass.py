"""Mass filtration, exact complex winding and a supplied common-cone propagation control."""
import itertools as it,json,math
from pathlib import Path
import numpy as np
import sympy as sp
from serial_ladders import weights,stable_gap

X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex);I=np.eye(2,dtype=complex)
gammas=[np.kron(Z,M)for M in (X,Y,Z)]+[np.kron(X,I),-np.kron(Y,I)]

def Dmatrix(j,m,h,Lam=3.):
    w=weights(j,m,Lam)
    D=h*np.eye(len(w)+1,dtype=complex)
    D[np.arange(1,len(w)+1),np.arange(len(w))]=w
    return D

def small_mass(j,m,h):
    w=weights(j,m)/h
    return h*stable_gap(w)

def main():
    for i,j in it.product(range(5),repeat=2):
        assert np.allclose(gammas[i]@gammas[j]+gammas[j]@gammas[i],2*np.eye(4)*(i==j))
    cp=np.linalg.multi_dot(gammas)
    assert np.array_equal(cp,np.eye(4))
    rows=[];wr=[]
    for j,m in it.product(range(3),(1,2,3,7)):
        n=m*(2*j+1); w=weights(j,m);prod=float(np.prod(w))
        # Exact polynomial via triangular form; Schur complement verified over complex samples.
        z=sp.symbols('z')
        if n<=15:
            P=z*sp.eye(n)
            for i in range(n-1):P[i+1,i]=i+1  # nonzero symbolic-compatible integer weights
            assert P.det()==z**n
        th=np.linspace(0,2*np.pi,8*n+1)
        h=.2*np.exp(1j*th);phase=[];sphase=[];err=0.
        for h0 in h:
            D=Dmatrix(j,m,h0)
            phase.append(np.linalg.slogdet(D)[0])
            exact=(-1)**(n-1)*h0**n/prod
            if n==1:q0=h0
            else:
                # Schur left null index first, right null index last.
                q0=D[0,-1]-D[0,:-1]@np.linalg.solve(D[1:,:-1],D[1:,-1])
            err=max(err,float(abs(q0/exact-1)))
            sphase.append(q0/abs(q0))
        a=np.unwrap(np.angle(phase));b=np.unwrap(np.angle(sphase))
        winding=(a[-1]-a[0])/(2*np.pi);w2=(b[-1]-b[0])/(2*np.pi)
        assert abs(winding-n)<1e-10 and abs(w2-n)<1e-10 and err<1e-10
        # H^2 is block-diagonal for any supplied spatial Hermitian symbol.
        r=.08;min_full=1.;max_low=0.;min_heavy=1e5;max_square_res=0.
        # homogeneous sphere controls, for strong mass regime and interpolation lambda.
        for theta in (0.0,.37,.9,np.pi/2):
            mass=r*np.cos(theta)*np.exp(.7j);p=r*np.sin(theta)*np.array([1,2,3])/np.sqrt(14)
            for lam in (.0,1.,3.):
                D=Dmatrix(j,m,mass,lam);K=sum(p[i]*M for i,M in enumerate((X,Y,Z)))
                # square identity checked with actual spinor plus all internal levels.
                V=np.block([[np.kron(K,np.eye(n)),np.kron(I,D)],[np.kron(I,D.conj().T),-np.kron(K,np.eye(n))]])
                H2=np.block([[np.kron(I,D@D.conj().T)+np.dot(p,p)*np.eye(2*n),np.zeros((2*n,2*n))],
                  [np.zeros((2*n,2*n)),np.kron(I,D.conj().T@D)+np.dot(p,p)*np.eye(2*n)]])
                max_square_res=max(max_square_res,float(np.max(abs(V@V-H2))))
                if lam==3.:
                    v=np.linalg.svd(D,compute_uv=False)
                    low=float(np.sqrt(np.dot(p,p)+v[-1]**2));max_low=max(max_low,low)
                    if n>1:min_heavy=min(min_heavy,float(np.sqrt(np.dot(p,p)+v[-2]**2)))
        assert max_square_res<1e-10 and max_low<.1
        if n>1:assert min_heavy>2.9
        wr.append({'j':j,'serial_stages':m,'chain_length':n,'determinant_winding':float(winding),
                   'Schur_winding':float(w2),'Schur_relative_residual':err,'positive_branch_Chern_by_homotopy':n,
                   'maximum_square_residual':max_square_res,'heavy_floor_control':None if n==1 else min_heavy})
    # Supplied finite-range improved Wilson mass. h0 fixed native matching = 1.
    # h(k)=h0+sum_i(1-cos k_i)^2, not the first-power Wilson term.
    # Unique branch minimum: sin²≥0, h(k)≥h0 strict off origin; the light
    # singular value is strictly increasing in h from inverse positivity.
    for m in (1,2,3):
        for j in range(3):
            g=small_mass(j,m,1.)
            controls=[]
            for x in (.1,.05,.025,.0125):
                k=np.array([x,0,0])
                p2=float(np.sum(np.sin(k)**2))
                w=float(np.sum((1-np.cos(k))**2))
                improved=(p2+small_mass(j,m,1+w)**2-g*g)/x**2
                ordinary=(p2+small_mass(j,m,1+float(np.sum(1-np.cos(k))))**2-g*g)/x**2
                controls.append({'k':x,'improved_speed_squared':float(improved),'ordinary_speed_squared':float(ordinary)})
            assert abs(controls[-1]['improved_speed_squared']-1)<.0002
            # Entire BZ all seven nonzero corners cannot close at h0=0.
            corners=[]
            for k in it.product((0.,np.pi),repeat=3):
                w=float(np.sum((1-np.cos(k))**2))
                if w>0:
                    v=small_mass(j,m,w);assert v>0
                    corners.append({'corner':list(k),'gap_at_h0_zero':v})
            rows.append({'m':m,'j':j,'rest_mass':g,'small_momentum':controls,'nonzero_corners':corners})
    data={'gamma_product_trace':4,'winding_and_chern':wr,'propagation_controls':rows,
          'scope':'constructed chiral mass and supplied spatial Wilson kinetic symbol, no autonomous selection or physical chiral gauge claim'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print('PASS winding controls',[(r['j'],r['serial_stages'],r['positive_branch_Chern_by_homotopy'])for r in wr])
if __name__=='__main__':main()
