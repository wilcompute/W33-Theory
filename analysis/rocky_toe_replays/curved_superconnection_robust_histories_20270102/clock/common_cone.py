"""A common finite-range dispersion/cone for clock, Maxwell and Dirac
from a shared positive bounded-velocity stencil. This is a quadratic
comparator, not an interacting or gravitational derivation.
"""
from pathlib import Path
import json,math
from fractions import Fraction
from collections import defaultdict
import numpy as np
from packet_clock import rational_stencil,dispersion,derivative
def kron3(a,b,c):return np.kron(np.kron(a,b),c)
def clifford():
    I=np.eye(2);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    G=[kron3(X,I,I),kron3(Y,I,I),kron3(Z,X,I),kron3(Z,Y,I),kron3(Z,Z,X),kron3(Z,Z,Y),kron3(Z,Z,Z)]
    for j in range(7):
        for k in range(7):
            assert np.array_equal(G[j]@G[k]+G[k]@G[j],2*(j==k)*np.eye(8))
    return G
def grad_stencil(a):
    c=defaultdict(Fraction)
    for s,v in a.items():
        assert s%2
        c[(s-1)//2]+=v;c[-(s+1)//2]-=v
    c={s:v for s,v in c.items()if v}
    assert sum(c.values())==0
    # first derivative sign i*k.
    assert sum(s*v for s,v in c.items())==1
    return c
def main():
    G=np.array(clifford())
    rows=[];st={}
    for r in range(1,6):
        a,leading=rational_stencil(r)
        c=grad_stencil(a)
        st[str(r)]=dict(clock_range=2*r-1,gradient_and_dirac_range=max(map(abs,c)),gradient_coefficients={str(j):str(v)for j,v in sorted(c.items())},half_dispersion_deficit=str(leading/4**r))
        for L in (4,7,12,19):
            k=2*np.pi*np.fft.fftfreq(L)
            K=np.stack(np.meshgrid(k,k,k,indexing='ij'),axis=-1).reshape(-1,3)
            ds=2*dispersion(K/2,a)
            dp=derivative(K/2,a)
            pp=ds*np.cos(K/2);ww=ds*np.sin(K/2)
            D=ww+1j*pp
            Dp=sum(float(v)*np.exp(1j*j*K)for j,v in c.items())
            difference=float(np.max(abs(D-Dp)))
            assert difference<3e-14
            e2=np.sum(ds*ds,axis=1)
            assert np.sum(e2<1e-20)==1
            # physical curl C x = D x x; C D=0; C†C=|D|²I−DD†
            Curl=np.zeros((len(K),3,3),complex)
            Curl[:,0,1]=-D[:,2];Curl[:,0,2]=D[:,1];Curl[:,1,0]=D[:,2]
            Curl[:,1,2]=-D[:,0];Curl[:,2,0]=-D[:,1];Curl[:,2,1]=D[:,0]
            mag=Curl.conj().transpose(0,2,1)@Curl
            target=e2[:,None,None]*np.eye(3)[None,:,:]-D[:,:,None]*D.conj()[:,None,:]
            curlgrad=float(np.max(abs((Curl@D[:,:,None]))))
            magerr=float(np.max(abs(mag-target)))
            w=np.linalg.eigvalsh(mag)
            ws=np.column_stack([np.zeros(len(K)),e2,e2])
            assert np.max(abs(w-ws))<1e-12
            H=np.einsum('na,aij->nij',np.column_stack((pp,ww)),G[:6])
            sq=H@H
            ferr=float(np.max(abs(sq-e2[:,None,None]*np.eye(8)[None,:,:])))
            vals=np.linalg.eigvalsh(H)
            ex=np.column_stack([-np.sqrt(e2)]*4+[np.sqrt(e2)]*4)
            assert np.max(abs(vals-ex))<1e-12
            masses=[]
            for m in (0.,.17,1.):
                E=np.sqrt(e2+m*m)
                grad=np.zeros(K.shape)
                M=E>1e-15;grad[M]=ds[M]*dp[M]/E[M,None]
                vmax=float(np.max(np.linalg.norm(grad,axis=1)))
                assert vmax<=1+1e-12
                Hm=H+m*G[6][None,:,:];val=np.linalg.eigvalsh(Hm)
                en=np.column_stack([-E]*4+[E]*4)
                assert np.max(abs(val-en))<1e-12
                masses.append(dict(m=m,max_group_speed=vmax,energy_error=float(np.max(abs(val-en)))))
            assert max(curlgrad,magerr,ferr)<1e-11
            # check half-angle energy approximation at smallest axis momentum (one direction)
            kmin=2*np.pi/L
            exact_small=2*dispersion(np.array(kmin/2),a)
            # analytic bound from majority union bound integrated over k/2
            m=2*r+1; coefficient=2*math.comb(2*r-1,r)/(4**r*m*4**r)
            assert abs(float(exact_small)-kmin)<=coefficient*kmin**m+1e-12
            rows.append(dict(r=r,L=L,n_momenta=len(K),zero_momenta=1,gradient_symbol_residual=difference,
                             curlgrad_residual=curlgrad,magnetic_square_residual=magerr,
                             maxwell_eigen_residual=float(np.max(abs(w-ws))),dirac_square_residual=ferr,
                             massive=masses,small_axis_relative_error=float(abs(exact_small/kmin-1))))
    out=dict(clifford_anticommutator_checks=49,stencils=st,cases=rows,
             scope='8-component vectorlike Dirac, 4 positive energy branches, one momentum node, not one irreducible Dirac species. Noncompact quadratic Maxwell curl, no dynamical gauge, no physical speed derivation.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('momentum checks',sum(x['n_momenta']for x in rows),'controls',len(rows))
    print([(x['r'],x['small_axis_relative_error'])for x in rows if x['L']==19])
if __name__=='__main__':main()
