from pathlib import Path
import sys
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'record_sector_20270101'))
from sectors import n,step,dims,np,json
def coins(t,theta):
    v=np.cos(theta)*np.array([1,-1,0])/np.sqrt(2)+np.sin(theta)*np.array([1,1,-2])/np.sqrt(6)
    u=t*v/(np.sqrt(3)*max(abs(v)))
    return [(n+s*u)/np.linalg.norm(n+s*u) for s in (-1,1)]
def gaps(a,b):
    return [np.linalg.svd(step(i,a,b,np.zeros(3))-np.eye(4*d),compute_uv=False)/2 for i,d in enumerate(dims)]
def grid(N):
    k=np.cos(np.pi*np.arange(N)/N)**2
    q,w=np.unique((4*(k[:,None,None]+k[None,:,None]+k)).round(12),return_counts=True)
    return q,w/N**3
def energy(g,G):
    x=np.concatenate([np.repeat(v,d) for d,v in zip(dims,g)])**2
    q,w=G
    assert abs(x.mean()-.5)<1e-12
    return -np.sqrt(q[:,None]+x).mean(1)@w
if __name__=='__main__':
    out={}
    grids=[grid(N) for N in (1,8,16,24)]
    grids[0]=(np.array([0]),np.array([1]))
    rows=[]
    for t in np.linspace(0,1,31):
        for theta in np.linspace(0,np.pi/6,13):
            g=gaps(*coins(t,theta))
            rows.append([t,theta]+[energy(g,G) for G in grids])
    for j in range(4):
        b=min(rows,key=lambda x:x[j+2])
        print(j,b,rows[0][j+2],rows[-1][j+2])
    # Compare two exact boundary orbits, and remove the reflection constraint.
    controls={}
    for N in (16,24,40,64):
        G=grid(N)
        controls[N]=[float(energy(gaps(*ab),G)) for ab in
            [coins(1,0),coins(1,np.pi/6),(np.eye(3)[0],np.eye(3)[1]),(n,n)]]
    print(controls)
    rows=dict(grid=rows,controls=controls)
    (p/'vacuum.json').write_text(json.dumps(rows)+'\n')
