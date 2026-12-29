import numpy as np,subprocess as sp,tempfile,pathlib,json,io
from concurrent.futures import ThreadPoolExecutor

def test(args):
    n,amp,cut,exc,f=args
    raw=sp.check_output([str(prog),str(n),str(amp),'16',str(f),str(cut),str(exc)])
    t,m,u,p,r,S,e,vo,vi,prod,rate,slope=np.loadtxt(io.BytesIO(raw),delimiter=',',skiprows=1).T
    assert t[-1]==16 and np.max(u)<5
    i=np.argmax(u>1)
    j=np.argmax(u>1.2)
    if amp==.5:
        assert i>0 and np.all(r[i:]>0) and np.all(vo[i:]<0) and np.all(vi[i:]<0) and np.all(prod[i:]>0)
    else: assert not any(r)
    ok=(t>11)&(t<15)
    area_balance=float(np.sum((rate[ok][:-1]+rate[ok][1:])*.5*np.diff(t[ok]))-(r[ok][-1]-r[ok][0]))
    if i: assert np.min(slope[i:])>0
    rows=[[t[z],u[z],r[z],vo[z],vi[z],prod[z]] for z in sorted({j,*[np.argmin(abs(t-x)) for x in [0,8,10,11,12,14,16]]})]
    return dict(n=n,a=amp,cut=cut,excise=exc,dt_h=f,initial_m=m[0],area_balance=area_balance,mass_drift=max(abs(m/m[0]-1)),
                peak_flux_error=max(e),crossing_bracket=[t[i-1],t[i]] if i else None,
                final_radius=r[-1],max_inward_retreat=max(np.maximum.accumulate(r)-r),
                samples_t_u_outer_vout_vin_expansion_product=rows)
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        prog=pathlib.Path(tmp)/'penetrate'
        sp.run(['g++','-std=c++17','-O3',str(pathlib.Path(__file__).with_name('penetrate.cpp')),'-o',str(prog)],check=True)
        args=[(n,.5,3,1.2,.25) for n in (384,768,1536,3072)]+[(768,.3,3,1.2,.25),(768,.5,3,1.2,.125),(1536,.5,2,1.2,.25),(1536,.5,3,1.3,.25)]
        with ThreadPoolExecutor(3) as pool:
            print(json.dumps(list(pool.map(test,args)),indent=2))