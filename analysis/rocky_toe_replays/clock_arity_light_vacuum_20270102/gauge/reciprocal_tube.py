"""Actual spin-half fine-link ring + odd-path charge exchange on finite open tube."""
from pathlib import Path
from fractions import Fraction as F
import json,math
import numpy as np
from scipy.sparse import coo_matrix,block_diag,diags
from scipy.sparse.linalg import eigsh
from ice_tube import configs,ring,probe

def moments(H,e,g,O):
    b=(O-float((g*g)@O))*g
    var=float(b@b);r=H@b-e*b;f=float(b@r)
    # Energy-weighted and second-moment diagnostics, plus independent Lanczos spectral measure.
    if var<1e-16:return dict(variance=var,f_sum=f,mean=None,visible_poles=[])
    n=len(g);v=b/np.sqrt(var);V=[];alpha=[];beta=[];prev=np.zeros(n);last=0.
    for j in range(min(45,n)):
        V.append(v.copy());r=H@v-e*v-last*prev;a=float(v@r);r-=a*v
        for u in V:r-=float(u@r)*u
        a0=float(np.linalg.norm(r));alpha.append(a)
        if a0<1e-12 or j==44:break
        beta.append(a0);prev=v;v=r/a0;last=a0
    M=np.diag(alpha)+np.diag(beta,1)+np.diag(beta,-1);w,U=np.linalg.eigh(M);p=U[0,:]**2
    assert abs(p@w-f/var)<1e-8
    j=np.argsort(p)[-3:][::-1]
    return dict(variance=var,f_sum=f,mean=f/var,visible_poles=[dict(omega=float(w[i]),fraction=float(p[i]),ritz_residual=float(a0*abs(U[-1,i])))for i in j])

def run(N):
    L=N+1;q0=[np.zeros(4,int)for _ in range(L)];q1=[x.copy()for x in q0]
    q1[0][0]=-1;q1[-1][0]=1
    a=configs(L,False,q0);b=configs(L,False,q1);assert a and b
    H0=ring(a,L,False);H1=ring(b,L,False);ix={s:i for i,s in enumerate(b)}
    mask=sum(1<<(8*z+4)for z in range(N))
    rr=[];cc=[]
    for j,s in enumerate(a):
        if s&mask==mask:
            rr.append(ix[s^mask]);cc.append(j)
    X=coo_matrix((-np.ones(len(rr)),(rr,cc)),shape=(len(b),len(a))).tocsr()
    Z=coo_matrix((len(a),len(a)));W=coo_matrix((len(b),len(b)))
    from scipy.sparse import bmat
    T=bmat([[Z,X.T],[X,W]],format='csr');Hmag=block_diag((H0,H1),format='csr')
    mu=float(F(18377,103531120)/F(33,470596))
    charge=np.r_[np.zeros(len(a)),np.ones(len(b))]
    e0=float(eigsh(H0,k=1,which='SA',tol=1e-12,return_eigenvectors=False)[0])
    e1=float(eigsh(H1,k=1,which='SA',tol=1e-12,return_eigenvectors=False)[0])
    contrast=e1+2*mu-e0;assert contrast>0
    out=[]
    for eps in (.05,.1,.15,.2):
        # N odd, alternating native detuned virtual propagation.
        tau=(2/(12*16)**((N-1)//2))*eps**(N-4)/float(F(33,470596))
        H=Hmag+2*mu*diags(charge)+tau*T
        ev,U=eigsh(H,k=2,which='SA',tol=1e-12,v0=np.ones(H.shape[0]));j=np.argsort(ev);ev=ev[j];g=U[:,j[0]]
        ave=float((g*g)@charge)
        Ez=np.array([sum((s>>(8*z+4)&1)-.5 for z in range(N))/N for s in a+b])
        # Charge movement exactly changes the total string E by one per link.
        assert np.allclose(Ez[len(a)+np.array(rr)]-Ez[np.array(cc)],-1.)
        jt=float(g@(T@g))
        available=float(np.linalg.norm(X@g[:len(a)])**2/(1-ave))
        r=(tau/contrast)**2*available;bound=r/(1+r)
        assert ave<=bound+1e-8
        out.append(dict(string_availability_conditional_neutral=available,schur_transfer_probability_upper=bound,t_over_J=eps,tau_over_lambda=tau,ground=float(ev[0]),gap=float(ev[1]-ev[0]),transferred_charge_probability=ave,mean_string_E=float((g*g)@Ez),hopping_expectation=jt,
            density_spectrum=moments(H,ev[0],g,charge),field_spectrum=moments(H,ev[0],g,Ez)))
    return dict(N=N,neutral_states=len(a),charge_states=len(b),allowed_string_transitions=X.nnz,pure_ring_neutral=e0,pure_ring_dipole=e1,magnetic_only_dipole_cost=e1-e0,generated_single_charge_cost=mu,diagonal_charge_sector_gap=contrast,controls=out)

if __name__=='__main__':
    r=dict(scope='Fixed finite spin-half effective ring and reciprocal odd path; generated charge potential and string hopping at stated orders. Finite open tube not bulk Coulomb proof.',controls=[run(N)for N in (3,5)])
    Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
    print('PASS reciprocal tube',[(r['N'],r['neutral_states'],r['charge_states'],r['allowed_string_transitions'],r['magnetic_only_dipole_cost'])for r in r['controls']])
