"""Charge-one paired detuned mediator paths; exact Dirac residue and dielectric cone."""
from pathlib import Path
import itertools as it,json,math
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve

def chain(N,t,d=1.):
    l=N-1
    Hp=d*np.eye(l)-t*(np.eye(l,k=1)+np.eye(l,k=-1))
    inv=np.linalg.inv(Hp);D=np.linalg.det(Hp)
    dets=[1.,d]
    for j in range(2,l+1):dets.append(d*dets[-1]-t*t*dets[-2])
    assert abs(D/dets[-1]-1)<1e-12
    y=2*t**N/D if N%2 else 0.
    Z=1/(1+12*t*t*(inv@inv)[0,0])
    return y,Z,D

def bloch(N,t,k):
    labels=list(it.product(range(2),repeat=3));idx={x:i for i,x in enumerate(labels)}
    l=N-1;dim=8+8*3*2*l
    H=np.zeros((dim,dim),complex);a=8
    def bond(i,j,v):
        H[i,j]+=v;H[j,i]+=np.conj(v)
    for u,p in enumerate(labels):
        for j in range(3):
            q=tuple((v+int(i==j))%2 for i,v in enumerate(p));v=idx[q]
            phase=(-1)**sum(p[:j])*np.exp(1j*k[j])
            for sign in (-1,1):
                ids=list(range(a,a+l));a+=l
                for k0 in ids:H[k0,k0]=sign
                bond(u,ids[0],-t);bond(ids[-1],v,-t*phase)
                for x,z in zip(ids,ids[1:]):bond(x,z,-t)
    assert a==dim
    return H

def bands():
    rows=[]
    for N,t in it.product((3,4,5,6,7),(.1,.2,.3)):
        b,Z,D=chain(N,t)
        k0=np.full(3,np.pi/2);H=bloch(N,t,k0)
        U=H[:8,8:];G=H[8:,8:]
        Hsch=-U@np.linalg.solve(G,U.conj().T)
        assert np.max(abs(Hsch))<1e-12
        ek=np.linalg.eigvalsh(H);zero=np.sort(abs(ek))[:8].max();assert zero<1e-12
        row=dict(path_length=N,t_over_delta=t,full_dim=H.shape[0],J_eff_over_delta=b,retained_residue=Z,exact_node_residual=float(zero),physical_speed_over_delta=2*N*b*Z,speed_tests=[])
        for q in (.005,.02):
            k=k0+np.array([q,.6*q,.2*q]);H=bloch(N,t,k)
            e=np.linalg.eigvalsh(H);low=np.sort(abs(e))[:8]
            predicted=2*b*Z*np.linalg.norm(k-k0)
            if N%2:
                rel=float(max(abs(low-predicted))/predicted);assert rel<.001
            else:
                rel=None;assert low.max()<1e-12
            row['speed_tests'].append(dict(q=q,mean_abs_energy=float(low.mean()),linear_prediction=predicted,relative_error=rel))
        rows.append(row)
    return rows

def fine_cell(N,ratio):
    points=list(it.product(range(N),repeat=3));idx={p:i for i,p in enumerate(points)}
    V=N**3;E=3*V
    # Additional light E² only on first/last edge of each coarse-node axis.
    f=np.ones(E);Brow=[];Bcol=[];Bdata=[];shift=np.zeros((3,V),int)
    for u,p in enumerate(points):
        for j in range(3):
            q=tuple((x+int(i==j))%N for i,x in enumerate(p));v=idx[q];shift[j,u]=v
            e=j*V+u
            Brow.extend([u,v]);Bcol.extend([e,e]);Bdata.extend([1,-1])
            if all(p[i]==0 for i in range(3)if i!=j) and p[j] in (0,N-1):f[e]+=ratio
    B=coo_matrix((Bdata,(Brow,Bcol)),shape=(V,E)).tocsr()
    C=diags(1/f);L=(B@C@B.T).tocsr();A=[]
    for j in range(3):
        external=np.zeros(E);external[j*V:(j+1)*V]=1
        rhs=-(B@(C@external));phi=np.r_[0,spsolve(L[1:,1:],rhs[1:])]
        D=C@(external+B.T@phi)
        assert np.linalg.norm(B@D)<1e-10
        A.append(D.reshape(3,V).mean(axis=1))
    A=np.array(A);eff=np.trace(np.linalg.inv(A))/3
    assert np.max(abs(np.linalg.inv(A)-eff*np.eye(3)))<1e-10 and 1<eff<1+ratio*2/V
    return float(eff),f,shift

def maxwell_symbol(N,f,shift,q):
    V=N**3;rows=[];cols=[];data=[]
    for p,(i,j) in enumerate(it.combinations(range(3),2)):
        for u in range(V):
            r=p*V+u
            rows.extend([r]*4);cols.extend([j*V+shift[i,u],j*V+u,i*V+shift[j,u],i*V+u]);data.extend([np.exp(1j*q[i]),-1,-np.exp(1j*q[j]),1])
    C=coo_matrix((data,(rows,cols)),shape=(3*V,3*V)).tocsr()
    M=(C@diags(np.sqrt(f))).toarray();ev=np.linalg.eigvalsh(M.conj().T@M)
    assert max(abs(ev[:V]))<1e-10
    return ev[V:V+2]

def gauge():
    out=[];matches=[]
    kg=6/49;K=33/235298
    for N in (3,5,7,9):
        f_eff,f,shift=fine_cell(N,49/6)
        row=dict(path_length=N,fine_links=len(f),electric_enhancement=f_eff,quadratic_dispersion=[])
        if N<=5:
            for q in (.005,.015,.03):
                ev=maxwell_symbol(N,f,shift,np.array([q,0,0]));rates=ev/q**2
                assert max(abs(rates-f_eff))<.01
                row['quadratic_dispersion'].append(dict(q=q,omega_squared_over_2kappaKq_squared=rates.tolist()))
        out.append(row)
        if N>=5:
            for epsilon in (.1,.01,.001,.0001):
                b,Z,D=chain(N,epsilon)
                matter=2*N*b*Z
                Sstar=math.sqrt(2*kg*K*f_eff)*epsilon**3/matter-.5
                if Sstar<.5:continue
                S=round(2*Sstar)/2
                kap=kg*epsilon**2*f_eff/(S+.5)**2;Kphys=K*epsilon**4
                c=math.sqrt(2*kap*Kphys);weak=math.sqrt(kap/Kphys)
                matches.append(dict(N=N,t_over_J=epsilon,rounded_spin=S,target_spin=Sstar,photon_speed_over_J=c,matter_speed_over_J=matter,relative_speed_error=abs(c/matter-1),formal_dimensionless_coupling_squared=weak,epsilon_S=epsilon*(S+.5),criterion_weak=weak<.1,spin_rounding_float_precision_limited=S>2**52))
    gap_matches=[]
    for N,delta in it.product((5,7),(12.,16.,28.)):
        f_eff,_,_=fine_cell(N,49/(6*delta))
        for epsilon in (.05,.1,.2):
            b,Z,_=chain(N,epsilon,delta)
            matter=2*N*b*Z
            Sstar=math.sqrt(2*kg*K*f_eff)*epsilon**3/matter-.5
            S=round(2*Sstar)/2
            kap=kg*epsilon**2*f_eff/(S+.5)**2;Kphys=K*epsilon**4
            c=math.sqrt(2*kap*Kphys);weak=math.sqrt(kap/Kphys)
            gap_matches.append(dict(N=N,supplied_delta_over_J=delta,t_over_J=epsilon,rounded_spin=S,photon_speed_over_J=c,matter_speed_over_J=matter,relative_speed_error=abs(c/matter-1),formal_dimensionless_coupling_squared=weak,criterion_weak=weak<.1))
    return out,matches,gap_matches

if __name__=='__main__':
    er,ms,gs=gauge()
    out=dict(scope='Frozen-link vectorlike carrier and quadratic periodic electric/magnetic comparator, not fixed-coupling interacting photon.',bands=bands(),electric_homogenization=er,common_cone_matching=ms,gap_scale_matches=gs)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS paired paths and homogenized cone',[(r['path_length'],r['electric_enhancement'])for r in er], 'weak matches',[(r['N'],r['t_over_J'],r['relative_speed_error'],r['formal_dimensionless_coupling_squared'])for r in ms if r['criterion_weak']])
