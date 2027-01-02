import sys,json
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root.parent/n) for n in ('record_space_20270101','record_sector_20270101','exchange_hierarchy_20270101','return_gravity_20270101','clock_covariance_20270102')]
from heat import calc,exprel,np
def scalar(N,t,q,u):
    h=2*np.pi/N
    v=np.arange(-N//4,N//4)
    v=v[t*np.sin(np.maximum(abs(v)-1,0)*h)**2/(3*h*h)<42]
    k=np.stack(np.meshgrid(v,v,v,indexing='ij'),-1).reshape(-1,3)*h
    a=np.sin(k)/h
    c=np.sin(k+h*q)/h
    e=(a*a).mean(1);f=(c*c).mean(1)
    base=np.exp(-t*e)
    div=np.exp(-t*np.minimum(e,f))*exprel(-t*abs(e-f))
    return float(t*((div*((a*c)@u)**2-base*((a*a)@u)**2).sum())/(3*base.sum()))
if __name__=='__main__':
    rows=[]
    for a,q in [([-2,1,1],[1,0,0]),([0,1,-1],[1,0,0]),([0,1,-1],[0,1,0]),([-2,1,1],[1,1,0])]:
        q=np.array(q);u=np.array(a)/np.linalg.norm(a)
        b=-np.sqrt(3)*u
        R=float(sum(q**2*(2*b*b-3))/6)
        data=[]
        for N,t in [(512,.2),(1024,.2),(1024,.1)]:
            s=scalar(N,t,q,u)
            d=calc(N,t,q=q,tangent=u)[-1]
            data.append([s,d,(s+d)/2])
        extrap=2*np.array(data[-1])-data[-2]
        assert max(abs(extrap-R*np.array([1/6,-1/12,1/24])))<3.e-5
        print(R,extrap,flush=True)
        rows.append(dict(profile=a,q=q.tolist(),curvature=R,raw=data,extrap=extrap.tolist()))
    # identical probabilities, changed longitudinal phase
    pert=calc(512,.2,q=(1,0,0),tangent=np.array([-2,1,1])/np.sqrt(6),phase=0)
    assert pert>.9
    print(pert)
    (root/'returns.json').write_text(json.dumps(dict(rows=rows,phase=pert),indent=1)+'\n')
