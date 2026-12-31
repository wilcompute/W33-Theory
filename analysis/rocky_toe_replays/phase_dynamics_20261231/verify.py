import os
os.environ.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
from pathlib import Path
from neutrino import *
import dynamics,grid
def load(name):return json.loads(Path(name+'.json').read_text())
def bound():
    rng=np.random.default_rng(32)
    for r in [0,.5,1,1.01,2,2.73,3,6,9,270]:
        for _ in range(200):
            h=rng.normal(size=3)+1j*rng.normal(size=3)
            h/=np.linalg.norm(h)
            S=np.linalg.svd(matrix(h,r),compute_uv=False)
            assert S[1]/S[0]>=(abs(r-1)/(r+2) if r<=1+np.sqrt(3) else 1/r)-1e-12
            a,b,c=h
            P=abs(a*b)**2+abs(b*c)**2+abs(c*a)**2
            R=(a*a*(b*c).conjugate()+b*b*(a*c).conjugate()+c*c*(a*b).conjugate()).real
            Q=(1+2*r*r)*(1-2*P)+(r**4+2)*P-(2*r*r+4*r)*R
            assert np.isclose(Q,sum((S*np.roll(S,1))**2))
            z=r*np.exp(1j*rng.uniform(-np.pi,np.pi))
            H=np.linalg.svd(matrix(h,z),compute_uv=False)
            W=a*a*(b*c).conjugate()+b*b*(a*c).conjugate()+c*c*(a*b).conjugate()
            B=(1+2*r*r)*(1-2*P)+(r**4+2)*P-2*((z*z+2*z.conjugate())*W.conjugate()).real
            assert np.isclose(B,sum((H*np.roll(H,1))**2))
            assert H[1]/H[0]>=(abs(r-1)/(r+2) if r<=1+np.sqrt(3) else 1/r)-1e-12
    y=m[:,1]/m[:,2]
    r=1/y[0]
    t=np.sqrt(2)/((1-y[:2])*np.sqrt((r*r+2)/(1+2*y[:2]**2))-np.sqrt(2))
    assert t.sum()<target[5]
    e=3*y[0]/(1-y[0])
    v=e/((1-y[:2])*np.sqrt(((1-e)**2+2)/(1+2*y[:2]**2))-e)
    assert v.sum()<target[5]
    Bmax=((1+e)**2+2)**2*(2*y[0]**2+y[0]**4)
    chord=np.sqrt(3*((1+e)**2+2*(1+e))*Bmax/(2*(1-e)**3))
    E=e+2*np.arcsin(chord/2)/3
    w=E/((1-y[:2])*np.sqrt(((1-e)**2+2)/(1+2*y[:2]**2))-E)
    assert w.sum()<target[5]
    return dict(complex_bound=w.sum(),ratios=y.tolist(),common_r_lower=r,large_r_sine=t.sum(),near_one_sine=v.sum())
def test():
    out=dict(bound=bound(),phase=dynamics.test(),grid=grid.test(),quarks=[],leptons=[])
    for j in [2,3]:
        p,x=load('best'+str(j));x=np.array(x)
        q=model(x,p)
        assert max(abs(diff(q)))<1e-8
        con=solve(p,x,10)
        if j==2:assert con.cost<1e-14
        out['quarks'].append(dict(profile=p,quark_masses_GeV=(np.c_[q[:4].reshape(2,2),np.ones(2)]*m[:2,2:]).tolist(),
          angles_deg=np.rad2deg(np.r_[np.arcsin(q[4:7]),q[7]]).tolist(),cost_r10=con.cost,
          Jacobian_condition=np.linalg.cond(solve(p,x).jac),**model(x,p,detail=True)))
        l,t,x=load('lep'+str(j));x=np.array(x)
        assert max(abs(error(x,l,t)))<1e-7
        out['direct_sum_'+str(j)]=sum(lep(x,l,t,True)['mnu_eV'])
    for name in ['pin3_0','geom']:
        x=np.array(load(name));t=[7,3]
        assert np.allclose(x[-2:],-np.log(3)*np.array([5,2.5]))
        q=see(x,t)
        assert max(abs(err(x,t,9,.003)[:-1]))<1e-7
        d=see(x,t,detail=True)
        out['leptons'].append(dict(name=name,mass_sum_eV=sum(d['mnu_eV']),charged_GeV=(np.r_[q[:2],1]*m[2,2]).tolist(),
           angles_deg=np.rad2deg(np.r_[np.arcsin(q[3:6]),q[6]]).tolist(),**d))
    return out
if __name__=='__main__':
    os.chdir(Path(__file__).resolve().parent)
    out=test()
    Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out['bound'],out['quarks'][0]['angles_deg'],out['leptons'][0]['mass_sum_eV'],out['grid'][-1])
