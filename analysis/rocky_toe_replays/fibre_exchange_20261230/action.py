"""Local phase responses and a test for existence of a spatial action."""
from fibre import solve,np,json
from scipy.sparse.csgraph import connected_components
def test():
    X,w,_=solve(.1,np.zeros(720))
    i,j=w.E.T
    l=np.arccos((X[i]*X[j]).sum(1))
    H=w.second(l)
    a,b=w.id[:,[0,5]].T
    opp=np.concatenate([w.id[:,[r,5-r]] for r in range(3)])
    mask=np.zeros_like(H)
    mask[opp[:,0],opp[:,1]]=1
    A=mask+mask.T
    # Vary each gap separately at fixed central lengths using private opposite edges.
    cells=[set() for _ in range(w.m)]
    for row in w.id:
        for e in row:cells[e].update(row)
    private=[sum(f not in cells[b] for f in np.flatnonzero(A[a])) for a,b in zip(*np.where(A))]
    assert min(private)==4 and connected_components(A,directed=False)[0]==1
    # Simultaneous two-edge response on opposite pairs
    a,b=opp.T
    minors=H[a,a]*H[b,b]-H[a,b]*H[b,a]
    full=(abs(H)>1e-8).astype(float);np.fill_diagonal(full,0)
    s,t=np.where(np.triu(full))
    areas=H[s,s]*H[t,t]-H[s,t]*H[t,s]
    assert connected_components(full,directed=False)[0]==1 and min(abs(areas))>1e-8
    g=np.random.default_rng(91).normal(size=len(l))
    rows=[]
    for amp in [.001,.002,.004,.008]:
        z=l+amp*g
        h=w.second(z)
        delta=w.gap(z)
        theta,_=w.angles(z)
        phase=np.ones(w.m,complex)
        np.multiply.at(phase,w.id.ravel(),np.exp(-1j*theta.ravel()))
        signed=np.angle(phase)
        assert abs(signed-delta).max()<1e-10
        curl=lambda v: abs(v[:,None]*h-h.T*v[None,:]).max()
        rows.append(dict(amp=amp,phase_error=abs(signed-delta).max(),max_gap=max(abs(delta)),
                         angle_curl=curl(np.ones(w.m)),sine_curl=curl(np.cos(delta)),
                         intensity_curl=curl(np.sin(delta))))
    return dict(private_min=int(min(private)),opposite_components=int(connected_components(A,directed=False)[0]),
        opposite_min_minor=min(abs(minors)),nonzero_pairs=len(s),min_minor=min(abs(areas)),rows=rows)
if __name__=='__main__':print(json.dumps(test(),indent=2))
