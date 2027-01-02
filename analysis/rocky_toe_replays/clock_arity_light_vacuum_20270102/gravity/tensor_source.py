"""Conserved scalar energy/current do not determine TT stress; reciprocal two-polarization reduction."""
import numpy as np
from pathlib import Path
import json
S=np.array([[[1.,0.],[0.,-1.]],[[0.,1.],[1.,0.]]])
R=np.array([[0.,-1.],[1.,0.]])
def forward(a):return np.roll(a,-1,axis=0)-a
def backward(a):return np.roll(a,1,axis=0)-a
def curl(a):return forward(a)@R.T
def curlT(b):return backward(b@R)
def sim(L,angle,dt,dur=.5,kappa=.2):
    z=np.arange(L);amp=.35*np.cos(2*np.pi*z/L)
    E=amp[:,None]*np.array([np.cos(angle),np.sin(angle)])
    B=np.zeros_like(E);h=np.zeros_like(E);P=np.zeros_like(E)
    def metric():
        return np.eye(2)[None]+kappa*np.einsum('ni,ijk->njk',h,S)
    def apply(g,x):return np.einsum('nij,nj->ni',g,x)
    def matter(g):return .5*(np.einsum('ni,nij,nj->n',E,g,E)+np.einsum('ni,nij,nj->n',B,g,B))
    def stress(x):return kappa/2*np.einsum('ni,aij,nj->na',x,S,x)
    def H():return float(np.sum(matter(metric()))+.5*np.sum(P*P+forward(h)**2))
    H0=H();source=-stress(E);sources=source.copy();rho0=matter(metric())
    def stepT(dt):
        nonlocal h
        h=h+dt*P
    def stepV(dt):
        nonlocal P
        P=P+dt*(np.roll(h,-1,axis=0)+np.roll(h,1,axis=0)-2*h)
    def stepE(dt):
        nonlocal B,P
        B=B-dt*curl(apply(metric(),E));P=P-dt*stress(E)
    def stepB(dt):
        nonlocal E,P
        E=E+dt*curlT(apply(metric(),B));P=P-dt*stress(B)
    maxerr=0;maxpos=0;rhos=[]
    for _ in range(round(dur/dt)):
        stepT(dt/2);stepV(dt/2);stepE(dt/2);stepB(dt);stepE(dt/2);stepV(dt/2);stepT(dt/2)
        maxerr=max(maxerr,abs(H()-H0)/H0);maxpos=max(maxpos,np.max(np.linalg.norm(h,axis=1))*kappa)
        rhos.append(matter(metric()))
    assert maxpos<.1
    return {'initial_density':rho0.tolist(),'initial_source':sources.tolist(),'max_relative_energy_error':float(maxerr),
            'max_metric_perturbation':float(maxpos),'h':h,'P':P,'rhos':np.array(rhos),'field_amplitude':float(max(abs(E).ravel()))}
def controls(L):
    angles=[0,np.pi/2,np.pi/4];rows=[]
    for dt in [.02,.01,.005]:
        res=[sim(L,a,dt) for a in angles]
        a,b,c=res
        # Same scalar histories exactly under transverse rotation; opposite plus, and pure cross.
        sr=max(np.max(abs(a['rhos']-b['rhos'])),np.max(abs(a['rhos']-c['rhos'])))
        s0=np.array(a['initial_source']);s1=np.array(b['initial_source']);s2=np.array(c['initial_source'])
        orient=max(np.max(abs(a['h']+b['h'])),np.max(abs(a['h'][:,0]-c['h'][:,1])),
            np.max(abs(a['h'][:,1])),np.max(abs(c['h'][:,0])))
        assert max(sr,orient)<1e-12
        assert np.max(abs(a['h']))>1e-4
        # In a transverse k=2k0 perturbation source is rank two across two orientations,
        # matching scalar energy source rank 1 (indeed identical).
        source_mode=np.array([np.fft.fft(s,axis=0)[2].real for s in (s0,s2)])
        assert np.linalg.matrix_rank(source_mode)==2
        rows.append({'dt':dt,'scalar_history_max_residual':float(sr),'tensor_orientation_relation_residual':float(orient),
                     'TT_source_rank_at_double_wavevector':2,'max_TT_amplitude':float(np.max(abs(a['h']))),
                     'max_relative_energy_error':float(max(r['max_relative_energy_error'] for r in res)),
                     'initial_TT_source_at_double_wavevector':source_mode.tolist()})
    assert rows[0]['max_relative_energy_error']/rows[-1]['max_relative_energy_error']>14
    return {'L':L,'cases':rows}
def scalar_ward(L):
    rng=np.random.default_rng(991);maxres=0;maxscalar=0;maxmatter=0;maxtransfer=0
    # Nonzero-momentum inverse Laplacian; constant-density mode excluded.
    D=np.roll(np.eye(L),-1,axis=0)-np.eye(L)
    # D matrix above acts roll up on row if transposed; use explicit columns.
    D=np.stack([forward(np.eye(L)[:,j]) for j in range(L)],axis=1)
    Ddag=D.T;K=Ddag@D;Kplus=np.linalg.pinv(K)
    for _ in range(20):
        E=rng.normal(size=(L,2))*.2;B=rng.normal(size=(L,2))*.2
        h=rng.normal(size=(L,2))*.05;P=rng.normal(size=(L,2))*.08
        g=np.eye(2)[None]+.2*np.einsum('ni,ijk->njk',h,S)
        F=np.einsum('nij,nj->ni',g,E);G=np.einsum('nij,nj->ni',g,B)
        Ed=curlT(G);Bd=-curl(F);hd=P
        stress=.2/2*(np.einsum('ni,aij,nj->na',E,S,E)+np.einsum('ni,aij,nj->na',B,S,B))
        Pd=-K@h-stress
        transfer=np.sum(P*stress,axis=1)
        rho_m_dot=np.sum(F*Ed+G*Bd,axis=1)+transfer
        rho_g_dot=np.sum(P*Pd+forward(h)*forward(P),axis=1)
        rho_dot=rho_m_dot+rho_g_dot
        jm=np.sum(np.roll(F,-1,axis=0)@R.T*G,axis=1)
        jg=-np.sum(forward(h)*np.roll(P,-1,axis=0),axis=1)
        j=jm+jg
        maxres=max(maxres,np.max(abs(rho_dot-Ddag@j)))
        # Differentiated supplied scalar Poisson constraint K s=rho−average:
        # gradient velocity of s is total current minus harmonic uniform current.
        sd=Kplus@rho_dot
        maxscalar=max(maxscalar,np.max(abs(D@sd-(j-j.mean()))))
        maxmatter=max(maxmatter,np.max(abs(rho_m_dot-Ddag@jm)))
        maxtransfer=max(maxtransfer,np.max(abs(transfer)))
        assert np.max(abs(rho_m_dot-Ddag@jm-transfer))<1e-14
    assert maxres<1e-14 and maxscalar<1e-12 and maxmatter>1e-5
    return {'L':L,'random_reciprocal_states':20,'total_local_energy_continuity_residual':float(maxres),
            'scalar_constraint_gradient_velocity_residual':float(maxscalar),
            'matter_only_source_continuity_defect':float(maxmatter),'metric_matter_local_transfer_max':float(maxtransfer),
            'scope':'scalar elliptic constraint propagation from total continuity; scalar force not included in Hamiltonian'}
def main():
    out={'meshes':[controls(L) for L in [12,24]],'scalar_constraint_ward':[scalar_ward(L) for L in [12,24]],'scope':'1D symmetry-reduced linear TT metric, supplied gradient kinetic term; no full 3D nonlinear HDA'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
if __name__=='__main__':main()
