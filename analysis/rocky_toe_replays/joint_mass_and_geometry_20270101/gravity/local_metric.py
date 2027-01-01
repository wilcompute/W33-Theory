"""Local canonical metric-matter comparator with exact divergence-preserving split flows."""
from dynamic_metric import mesh
from pathlib import Path
from scipy.sparse import coo_matrix,diags,bmat
import numpy as np
import json

def simulate(L,dt,T=.5):
    sites,pairs,D=mesh(L,3);V=len(sites);ix={x:i for i,x in enumerate(sites)}
    pair_axis=np.array([next(iter(set(range(3))-set(ij))) for ij in pairs])
    rr=[];cc=[];vv=[];r3=[];c3=[];v3=[];nbr=[]
    for x,n in ix.items():
        p=[]
        for j in range(3):
            m=ix[tuple((z+(k==j))%L for k,z in enumerate(x))];p.append(m)
            rr.extend([3*n+j]*2);cc.extend([n,m]);vv.extend([-1,1])
            f=pairs.index(tuple(k for k in range(3) if k!=j))
            r3.extend([n]*2);c3.extend([3*n+f,3*m+f]);v3.extend([(-1)**(j+1),(-1)**j])
        nbr.append(p)
    d0=coo_matrix((vv,(rr,cc)),shape=(3*V,V)).tocsr()
    d2=coo_matrix((v3,(r3,c3)),shape=(V,3*V)).tocsr()
    assert (D@d0).nnz==0 and (d2@D).nnz==0
    nbr=np.array(nbr);rng=np.random.default_rng(108)
    E=(D.T@rng.normal(size=3*V)*.2).reshape(V,3)
    B=(D@rng.normal(size=3*V)*.2).reshape(V,3)
    q=rng.normal(size=(V,3))*.08;p=np.zeros_like(q)
    initial_q=q.copy();kap=.2
    def weights():
        W=np.exp(2*q-q.sum(axis=1)[:,None]);return W,W[:,pair_axis]
    def energy():
        W,Wb=weights();return float(((E*E*W+B*B*Wb).sum()+(p*p).sum()-.5*(p.sum(axis=1)**2).sum()+kap*((q[:,None,:]-q[nbr])**2).sum())/2)
    def t_step(t):
        nonlocal q
        q=q+t*(p-p.sum(axis=1)[:,None]/2)
    def v_step(t):
        nonlocal p
        for j in range(3):
            g=kap*(q-q[nbr[:,j]])
            p-=t*g;np.add.at(p,nbr[:,j],t*g)
    def e_step(t):
        nonlocal B,p
        W,_=weights();B=B-t*(D@(W*E).ravel()).reshape(V,3)
        z=W*E*E/2;p-=t*(2*z-z.sum(axis=1)[:,None])
    def b_step(t):
        nonlocal E,p
        _,Wb=weights();E=E+t*(D.T@(Wb*B).ravel()).reshape(V,3)
        z=(Wb*B*B/2)[:,np.argsort(pair_axis)];p-=t*(2*z-z.sum(axis=1)[:,None])
    H0=energy();maxg=0;maxh=0
    for _ in range(round(T/dt)):
        t_step(dt/2);v_step(dt/2);e_step(dt/2);b_step(dt);e_step(dt/2);v_step(dt/2);t_step(dt/2)
        maxg=max(maxg,np.max(np.abs(d0.T@E.ravel())),np.max(np.abs(d2@B.ravel())))
        maxh=max(maxh,abs(energy()-H0))
    return {'L':L,'dt':dt,'duration':T,'max_gauss_residual':float(maxg),'max_relative_energy_error':float(maxh/abs(H0)),
            'max_metric_log_variation':float(np.max(np.abs(q-initial_q)))}
def tangent_counterexample(L):
    _,_,D=mesh(L,3);V=L**3;rng=np.random.default_rng(601)
    J=bmat([[None,D.T],[-D,None]],format='csr',dtype=np.int64)
    cert=[]
    for _ in range(10):
        N=np.ones(V,dtype=np.int64);M=N.copy()
        N[int(rng.integers(V))]+=1;M[int(rng.integers(V))]+=2
        n=np.tile(np.repeat(N,3),2);m=np.tile(np.repeat(M,3),2)
        Nmat=diags(n,dtype=np.int64);Mmat=diags(m,dtype=np.int64)
        W=Nmat@J@Mmat-Mmat@J@Nmat
        E=D.T@rng.integers(-2,3,3*V);B=D@rng.integers(-2,3,3*V);z=np.concatenate((E,B))
        # gradient F=W z for F={H_N,H_M}. At q=pi=0, metric contribution
        # to {H_1,F} vanishes: local matter-T_N cross terms cancel per cell;
        # V_N gradient is zero and dH_1/dpi=0.
        nested=int(z@J@(W@z));cert.append(nested)
    assert any(cert)
    return {'L':L,'positive_lapse_pairs':len(cert),'exact_nested_normal_values':cert,
            'nonzero_count':sum(v!=0 for v in cert),'maximum_absolute_nested_defect':max(abs(v) for v in cert),
            'scope':'anchored scalar lapse, flat q=0, metric momentum=0; strong comparator identity only'}
def main():
    rows=[simulate(L,dt) for L in [3,5] for dt in [.025,.0125,.00625,.003125]]
    for i,row in enumerate(rows):
        assert row['max_gauss_residual']<1e-12
        if i%4:assert rows[i-1]['max_relative_energy_error']/row['max_relative_energy_error']>3.8
    out={'cases':rows,'strong_refoliation_counterexamples':[tangent_counterexample(L) for L in [3,5]],'scope':'diagonal q metric, supplied quadratic DeWitt-signature kinetic and neighbor stiffness; not Einstein curvature'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
if __name__=='__main__':main()
