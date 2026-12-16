"""Lift the optical switch using its two odd quadratures. No correction table."""
import numpy as np,json
from pathlib import Path
import toe_20261216_adjoint_switch as e
from toe_20261216_braid_phase import W,P
from scipy.linalg import expm

def run():
    # k=1+2x conjugates the real optical Hamiltonian by a Cartan rotation.
    # Lift action on the target label, and phase of the bare optical output.
    a=np.arange(480)//2
    k=1+2*(np.arange(480)%2)
    phase=(P[a]-k[:,None]*e.dot[a])%4
    assert not (phase%2).any()
    L=2*W[a][:,a]+((k[None,:]+phase[:,a])%4)//2
    assert np.all(np.sort(L,axis=1)==np.arange(480))
    assert np.all(L[np.arange(480),np.arange(480)]//2==np.array(e.opp)[a])
    squared=L[np.arange(480)[:,None],L]
    assert np.array_equal(squared,np.arange(480)[None,:]^(e.dot[a][:,a]%2))
    for i in range(480):
        assert np.array_equal(L[i,L],L[L[i,:,None],L[i,None,:]])
        # Intertwiner on all three labels, phase-sensitive.
        assert np.array_equal((phase[i,W[a]]+phase)%4,
                              (phase[L[i],:][:,W[a[i]]]+phase[i])%4)
    # Actual Hermitian quadratures, test all 240 columns for the exported root.
    h=e.optical()
    j=h['extra_root']
    H=np.zeros((248,248))
    for m,n,w in h['real_links']:H[m,n]=H[n,m]=w
    errs=[]
    for x in [0,1]:
        i=2*j+x
        U=expm(-1j*np.pi/2*H)
        D=np.exp(1j*np.pi*k[i]*np.r_[e.dot[j],np.zeros(8)]/4)
        out=D[:,None]*U*D.conj()
        errs.append(float(np.max(abs(out[W[j],np.arange(240)]-1j**phase[i]))))
        assert errs[-1]<1e-12
    # Each doubled label is a signed root. Opposite labels with same
    # quadrature give identical control actions, so quotient to 240 switches.
    representatives=np.array([i for i in range(240) if i<e.opp[i]])
    rep=np.minimum(np.arange(240),e.opp)
    ids=2*np.searchsorted(representatives,rep[a])+np.arange(480)%2
    chosen=np.flatnonzero(a==rep[a])
    Q=ids[L[chosen][:,chosen]]
    assert np.array_equal(Q[ids[:,None],ids],ids[L])
    assert np.all(Q.diagonal()==np.arange(240))
    assert np.unique(Q,axis=0).shape[0]==240
    # Recover the orientation-free order-four switch quandle.
    for i in range(240):
        assert np.array_equal(Q[i,Q],Q[Q[i,:,None],Q[i,None,:]])
    return dict(lift_size=480,triples=480**3,quadrature_errors=errs,
                distinct_switches=len(Q),quotient_triples=240**3,
                sheet_changes=int((phase==2).sum()),quotient=Q.tolist())

if __name__=='__main__':
    data=run()
    print({k:v for k,v in data.items() if k!='quotient'})
    Path(__file__).with_suffix('.json').write_text(json.dumps(data)+'\n')
