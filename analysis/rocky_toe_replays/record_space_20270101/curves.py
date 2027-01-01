"""Two signs and a cancellation control. Curvature computed after the spectral variation."""
from heat import *
out=[]
for v,q in [([-2,1,1],[1,0,0]),([0,1,-1],[1,0,0]),([0,1,-1],[0,1,0]),([-2,1,1],[1,1,0])]:
    u=np.array(v)/np.linalg.norm(v)
    r=[calc(2048,t,q=q,tangent=u)[4] for t in (.2,.1)]
    b=-np.sqrt(3)*u
    expect=-sum(np.array(q)**2*((sum(b)-b)**2-(b@b-b*b)))/72
    lim=2*r[1]-r[0]
    print(v,q,r,lim,expect,flush=True)
    assert abs(lim-expect)<2.e-5
    out.append([v,q,r,lim,expect])
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
