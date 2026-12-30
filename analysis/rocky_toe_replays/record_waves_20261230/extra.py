#!/usr/bin/env python3
"""Calibrated polar record fluctuations, reversal and scalar Green replay."""
import argparse, itertools, json
import numpy as np
from scipy.spatial import ConvexHull
from scipy.linalg import null_space
from collections import deque

def polar(x):
    simplices=ConvexHull(x).simplices
    y=np.linalg.solve(x[simplices],np.ones((len(simplices),4,1)))[:,:,0]
    n=len(x); M=np.zeros((n,n)); V=np.zeros(n)
    for i in range(n):
        face=y[np.any(simplices==i,axis=1)]
        basis=null_space(x[i,None,:])
        V[i]=ConvexHull((face-face.mean(axis=0))@basis).volume
    for i,j in itertools.combinations(range(n),2):
        face=y[np.any(simplices==i,axis=1)&np.any(simplices==j,axis=1)]
        if len(face)<3: continue
        basis=null_space(x[[i,j]])
        A=ConvexHull((face-face.mean(axis=0))@basis).volume
        M[i,j]=M[j,i]=A/np.sqrt(1-(x[i]@x[j])**2)
    return M,V

def rebuild_from_edge_grams(facets,edge_gram):
    # Start with an arbitrary O(4) gauge for a seed tetrahedron.
    n=len(edge_gram); coords=np.full((n,4),np.nan)
    seed=facets[0]
    coords[seed]=np.linalg.cholesky(edge_gram[np.ix_(seed,seed)])
    adjacent={}
    for i,t in enumerate(facets):
        for shared in itertools.combinations(sorted(t),3):
            adjacent.setdefault(shared,[]).append(i)
    queue=deque([0]); seen={0}
    while queue:
        i=queue.popleft(); t=facets[i]
        for shared in itertools.combinations(sorted(t),3):
            j=next(k for k in adjacent[shared] if k!=i)
            if j in seen: continue
            old=next(v for v in t if v not in shared)
            new=next(v for v in facets[j] if v not in shared)
            S=coords[list(shared)]
            if np.isnan(coords[new]).any():
                part=np.linalg.lstsq(S,edge_gram[list(shared),new],rcond=None)[0]
                normal=null_space(S)[:,0]
                height=np.sqrt(max(0.,1-np.dot(part,part)))
                coords[new]=part-np.sign(coords[old]@normal)*height*normal
            seen.add(j); queue.append(j)
    assert not np.isnan(coords).any() and len(seen)==len(facets)
    return coords

def replay(x,label,eta):
    n=len(x); M,V=polar(x); R=(1-x@x.T)/2
    L=np.diag(M.sum(axis=1))-M
    assert np.allclose(L@x,3*V[:,None]*x)
    assert np.allclose(3*V,2*(M*R).sum(axis=1))
    pi=V/V.sum()
    Q=np.eye(n)-(2*eta/3)*L/V[:,None]
    F=(2*eta/3)*M*R/V[:,None]
    S=Q-F
    assert min(Q.min(),F.min(),S.min())>=-1e-12
    assert np.allclose(Q.sum(axis=1),1)
    assert np.allclose(F.sum(axis=1),eta)
    assert np.allclose(S.sum(axis=1),1-eta)
    adj=lambda A: pi[None,:]*A.T/pi[:,None]
    rev=max(np.max(abs(adj(A)-A)) for A in (Q,S,F))
    assert rev<1e-10
    RF=np.linalg.solve(np.eye(n)-S,F)
    FR=F@np.linalg.inv(np.eye(n)-S)
    assert np.allclose(adj(RF),FR)
    assert np.allclose(RF.sum(axis=1),1)
    assert np.allclose(pi@RF,pi)
    flux=pi[:,None]*RF
    asym=np.max(abs(flux-flux.T))
    mask=(flux>0)&(flux.T>0)
    epr=float(np.sum(flux[mask]*np.log(flux[mask]/flux.T[mask])))
    spectral_imag=float(np.max(abs(np.linalg.eigvals(RF).imag)))
    words=0.; init=np.eye(n)[0]
    for word in itertools.product((0,1), repeat=8):
        row=init.copy()
        for b in word: row=row@(F if b else S)
        words=max(words,abs(row.sum()-eta**sum(word)*(1-eta)**(8-sum(word))))
    G=np.linalg.inv(np.eye(n)-Q+np.broadcast_to(pi,(n,n)))-np.broadcast_to(pi,(n,n))
    Lplus=np.linalg.pinv(L,hermitian=True)
    q=np.zeros(n); q[0]=1; q[n//2]=-1
    f=q/V
    var0=np.dot(pi*f,f)
    sigma=2*np.dot(pi*f,G@f)-var0
    green=3/(eta*V.sum())*q@Lplus@q
    assert abs(sigma+var0-green)<1e-8*green
    # Exact finite-window variance from reversible spectral autocorrelations.
    sq=np.sqrt(pi); Qsym=sq[:,None]*Q/sq[None,:]
    vals,U=np.linalg.eigh(Qsym); a=U.T@(sq*f)
    finite={}
    for N in (64,256,1024,4096):
        t=np.arange(1,N)
        var=var0+2*np.dot(1-t/N,(vals[:-1][None,:]**t[:,None])@(a[:-1]**2))
        finite[str(N)]=float(var/sigma)
    # Reconstruct the full Green function from failure-edge records.
    jointly_marked=[]
    for k in (1,2,3,8):
        observed=(pi@F)[:,None]*np.linalg.matrix_power(Q,k-1)*F.sum(axis=1)[None,:]/eta**2
        expected=pi[:,None]*np.linalg.matrix_power(Q,k-1)
        jointly_marked.append(float(np.max(abs(observed-expected))))
    recovered_pi=(pi@F)*F.sum(axis=1)/eta**2
    joint2=(pi@F)[:,None]*Q*F.sum(axis=1)[None,:]/eta**2
    recovered_Q=joint2/recovered_pi[:,None]
    # Single failed-edge frequency plus lag-two Q identifies each chord.
    observed_failure_flux=pi[:,None]*F/eta
    F_rec=eta*observed_failure_flux/recovered_pi[:,None]
    edge=M>0
    chord_rec=np.eye(n)
    chord_rec[edge]=1-2*F_rec[edge]/recovered_Q[edge]
    chord_resid=float(np.max(abs(chord_rec[edge]-(x@x.T)[edge])))
    coords=rebuild_from_edge_grams(ConvexHull(x).simplices,chord_rec)
    embedding_gram_resid=float(np.max(abs(coords@coords.T-x@x.T)))
    assert chord_resid<1e-12 and embedding_gram_resid<1e-7
    G_rec=np.linalg.inv(np.eye(n)-recovered_Q+np.broadcast_to(recovered_pi,(n,n)))-np.broadcast_to(recovered_pi,(n,n))
    inverseK=np.linalg.inv(np.eye(n)-RF+np.broadcast_to(pi,(n,n)))-np.broadcast_to(pi,(n,n))
    event_green_resid=float(np.max(abs(inverseK@np.linalg.inv(np.eye(n)-S)-G)))
    assert max(jointly_marked)<1e-12
    assert np.max(abs(G_rec-G))<1e-10
    assert event_green_resid<1e-10
    # Mixed tilted transfer eigenvalue: unmarked record SCGF.
    tilt=max(abs(abs(np.linalg.eigvals(S+np.exp(theta)*F)).max()-(1-eta+eta*np.exp(theta))) for theta in (-2.,-.3,.5,2.))
    # Distinct geometry-independent bare counts, geometry-dependent mark correlations.
    return dict(label=label,n=n,edges=int(np.count_nonzero(M)//2),eta=eta,min_volume=float(V.min()),metric_residual=float(np.max(abs(L@x-3*V[:,None]*x))),failure_word_residual=float(words),marked_reversibility_residual=float(rev),post_event_flux_asymmetry=float(asym),post_event_apparent_entropy_per_event=float(epr),post_event_max_eigen_imag=spectral_imag,tilt_eigenvalue_residual=float(abs(tilt)),occupation_inst_variance=float(var0),occupation_CLT_variance=float(sigma),green_prediction=float(green),green_residual=float(abs(sigma+var0-green)),marked_pair_residual=max(jointly_marked),marked_Q_reconstruction_residual=float(np.max(abs(recovered_Q-Q))),marked_Green_reconstruction_residual=float(np.max(abs(G_rec-G))),marked_edge_gram_residual=chord_resid,full_embedding_gram_residual=embedding_gram_resid,event_green_factorization_residual=event_green_resid,finite_variance_ratios=finite,binary_count_variance_per_tick=eta*(1-eta),generator_lowest_nonzero_eigenvalues=(1-vals[-2:-6:-1]).tolist())

def points_random(seed,n):
    rng=np.random.default_rng(seed)
    while True:
        x=rng.normal(size=(n,4)); x/=np.linalg.norm(x,axis=1)[:,None]
        if (ConvexHull(x).equations[:,-1]<0).all(): return x

def points_600():
    phi=(1+np.sqrt(5))/2
    a=[]
    for i in range(4):
        for s in (-1.,1.):
            e=np.zeros(4); e[i]=s; a.append(e)
    a.extend(np.array(sign)/2 for sign in itertools.product((-1,1),repeat=4))
    for p in itertools.permutations(range(4)):
        if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2: continue
        for sign in itertools.product((-1,1),repeat=3):
            b=np.array([0,sign[0],sign[1]*phi,sign[2]/phi])/2
            a.append(b[list(p)])
    return np.array(a)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--out')
    args=parser.parse_args()
    rows=[]
    for label,x in [('random16',points_random(137,16)),('random32',points_random(237,32)),('random64',points_random(337,64)),('regular600cell',points_600())]:
        M,V=polar(x); R=(1-x@x.T)/2
        h=3*V/(2*M.sum(axis=1))
        eta=.01
        assert eta<min(h)
        rows.append(replay(x,label,eta))
    out=dict(rows=rows,scope='Finite calibrated polar comparison process; no Lorentzian or quantum propagation claimed.')
    content=json.dumps(out,indent=2)
    if args.out:
        with open(args.out,'w') as f:f.write(content+'\n')
    print(content)
if __name__=='__main__':main()
