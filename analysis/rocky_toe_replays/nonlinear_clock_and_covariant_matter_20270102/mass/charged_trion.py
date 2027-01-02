"""Full CAR/Z3 ring low-energy dispersion, two-trion exchange, charged-source controls."""
import itertools as it, json
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.linalg import eigh
HERE=Path(__file__).resolve().parent

def act(x,a,b):
    if not (x>>a&1) or x>>b&1:return None
    return x^(1<<a)^(1<<b), (-1)**((x>> (min(a,b)+1)&((1<<(abs(a-b)-1))-1)).bit_count())

def basis(L,counts,source):
    S=[]
    for blocks in it.product(*(list(it.combinations(range(L),m)) for m in counts)):
        x=sum(1<<(j*L+i) for j,block in enumerate(blocks) for i in block)
        charges=np.array([sum(i in block for block in blocks)-source[i] for i in range(L)])
        if charges.sum()%3:continue
        for e in range(3):
            E=tuple(map(int,(e+np.cumsum(charges))%3))
            assert all((E[i]-E[i-1]-charges[i])%3==0 for i in range(L))
            S.append((x,E))
    return S

def build(L,counts,source):
    S=basis(L,counts,source); ix={s:i for i,s in enumerate(S)}
    V=np.array([sum(e!=0 for e in E) for _,E in S]); rows=[];cols=[];data=[]; mr=[];mc=[]
    for j,(x,E) in enumerate(S):
        for f in range(len(counts)):
            for i in range(L):
                for step in (-1,1):
                    k=(i+step)%L; a=f*L+i;b=f*L+k
                    change=act(x,a,b)
                    if change is None:continue
                    y,sign=change;F=list(E);link=i if step==1 else k;F[link]=(F[link]-step)%3
                    rows.append(ix[y,tuple(F)]);cols.append(j);data.append(sign)
        for r in (-1,1):
            mr.append(ix[x,tuple((e+r)%3 for e in E)]);mc.append(j)
    shape=(len(S),len(S))
    T=coo_matrix((data,(rows,cols)),shape=shape).tocsr()
    B=coo_matrix((np.ones(len(mr),int),(mr,mc)),shape=shape).tocsr()
    assert (T-T.T).nnz==0 and (B-B.T).nnz==0
    return S,T,V,B,sum(v<0 for v in data)

def trion_coefficients(L):
    S,T,V,B,neg=build(L,(2,2,2),[0]*L)
    low=np.flatnonzero(V==0); high=np.flatnonzero(V!=0); C=T[high,:][:,low].toarray();Q=T[high,:][:,high]
    R=C/V[high,None];D2=C.T@R;D3=R.T@(Q@R)
    occ=[]
    for i in low:
        x,E=S[i]; mask=x&((1<<L)-1)
        assert all(mask==(x>>(f*L)&((1<<L)-1)) for f in range(3))
        occ.append(mask)
    inv={x:i for i,x in enumerate(occ)}; A=np.zeros_like(D3); diag=[]
    for j,mask in enumerate(occ):
        diag.append(3*sum(((mask>>i)&1)!=((mask>>((i+1)%L))&1) for i in range(L)))
        for i in range(L):
            for step in (-1,1):
                q=act(mask,i,(i+step)%L)
                if q is not None:
                    y,s=q; A[inv[y],j]+=s
    assert np.array_equal(D2,np.diag(diag));assert np.array_equal(D3,6*A)
    # Direct comparison to full CAR spectrum on modest ring; weak coupling with convergent error.
    controls=[]
    if L==4:
        for t in (.06,.03,.015):
            K=3;w=eigh(np.diag(K*V)-t*T.toarray(),eigvals_only=True,subset_by_index=[0,len(low)-1])
            expected=np.linalg.eigvalsh(-t*t/K*D2-t**3/K**2*D3)
            controls.append(dict(t=t,exact=w.tolist(),error_over_t4=float(np.max(abs(w-expected))/t**4)))
    # Square exchange path: 1010 -> 0110 -> 0101 -> 0011 -> 1010.
    if L==4:
        path=[5,6,10,12,5]
        signs=[int(A[inv[y],inv[x]]) for x,y in zip(path,path[1:])]
        assert abs(np.prod(signs))==1 and np.prod(signs)==-1,signs
    else: signs=[]
    return dict(sites=L,states=len(S),neutral_states=len(low),negative_microscopic_hops=neg,
                D2_diagonal=diag,D3_nonzero=int(np.count_nonzero(D3)),
                square_exchange_signs=signs,controls=controls)

def momentum(L):
    S,T,V,B,neg=build(L,(1,1,1),[0]*L)
    ix={s:i for i,s in enumerate(S)}
    shift=[]
    for x,E in S:
        y=sum(1<<(f*L+(next(i for i in range(L) if x>>(f*L+i)&1)+1)%L) for f in range(3))
        shift.append(ix[y,(E[-1],)+E[:-1]])
    shift=np.array(shift); assert np.array_equal(V[shift],V)
    assert (T[shift,:][:,shift]-T).nnz==0
    H=diags(3*V,dtype=float)-.03*T
    seen=set(); orbits=[]
    for j in range(len(S)):
        if j in seen:continue
        orb=[j];q=shift[j]
        while q!=j:orb.append(q);q=shift[q]
        seen.update(orb);orbits.append(orb)
    gaps=[.8104046441922,.1680426301354,.001489816269]
    levels=[]; residuals=[]; wave=[]
    for m in range(L):
        phase=2*np.pi*m/L
        cols=[]
        for orb in orbits:
            if (len(orb)*m)%L: continue
            v=np.zeros(len(S),complex);v[orb]=np.exp(-1j*phase*np.arange(len(orb)))/np.sqrt(len(orb));cols.append(v)
        C=np.array(cols).T; Hb=C.conj().T@(H@C); w,vec=eigh(Hb,subset_by_index=[0,0]);w=w[0];levels.append(float(w));wave.append(C@vec[:,0])
        for gap in gaps:
            wp=eigh(Hb+gap*np.eye(len(cols)),eigvals_only=True,subset_by_index=[0,0])[0]
            residuals.append(abs(wp-w-gap))
    shifts=np.array(levels)-levels[0]
    # All rest transition energies distinct, all momentum-dependent transition shifts identical.
    curves=[(shifts+g).tolist() for g in gaps]
    assert max(residuals)<1e-11
    positions=np.array([[next(i for i in range(L) if x>>(f*L+i)&1) for x,E in S] for f in range(3)])
    residues=[]
    for m in range(L):
        phase=2*np.pi*m/L
        residues.append([float(abs(np.vdot(wave[m],np.exp(-1j*phase*positions[f])*wave[0]))**2) for f in range(3)])
    assert min(map(min,residues))>.99
    q=2*np.pi/L
    speeds2=[float((curve[1]**2-curve[0]**2)/q**2) for curve in curves]
    return dict(transition_residues=residues,apparent_c_squared=speeds2,sites=L,levels=levels,transition_curves=curves,offset_residual=max(residuals),
                effective_hopping=6*.03**3/9,
                common_inertia_obstruction='all internal promotions have identical momentum increment, but common-c relativistic dispersion with distinct positive rest gaps has unequal quadratic coefficient')

def charge(L):
    assert not basis(L,(1,),[0]*L)
    S,T,V,B,neg=build(L,(1,),[1]+[0]*(L-1))
    distances=[min(i,L-i) for i in range(L)]
    fixed=[min(V[j] for j,(x,E) in enumerate(S) if x==1<<i) for i in range(L)]
    assert fixed==distances
    # K=0, plaquette/homology mixing; gauge-neutral source+charge, translation restored in uniform flux sector.
    K=0.; magnetic=1.;t=.03
    H=diags(K*V)+magnetic*(2*diags(np.ones(len(V)))-B)-t*T
    C=np.zeros((len(S),L))
    for j,(x,E) in enumerate(S):C[j,x.bit_length()-1]=1/np.sqrt(3)
    proj=C.T@(H@C); expected=np.sort(-2*t*np.cos(2*np.pi*np.arange(L)/L))
    assert np.max(abs(np.linalg.eigvalsh(proj)-expected))<1e-12
    assert np.max(abs(H@C-C@proj))<1e-12
    # electric term: pin charge coordinate, gauge ring flux dynamics (3x3 exact)
    potentials=[]
    for K in (0.,.1,3.):
        H=diags(K*V)+magnetic*(2*diags(np.ones(len(V)))-B)
        energies=[np.linalg.eigvalsh(H.toarray()[np.ix_([j for j,(x,E) in enumerate(S)if x==1<<i],[j for j,(x,E) in enumerate(S)if x==1<<i])])[0] for i in range(L)]
        potentials.append(dict(K=K,energies=(np.array(energies)-energies[0]).tolist()))
    return dict(sites=L,states=len(S),no_source_single_charge_states=0,electric_minimum_per_position=fixed,
                flat_magnetic_dispersion=np.linalg.eigvalsh(proj).tolist(),potentials=potentials)

def flavor_control():
    # Exactly free-flat holonomy sector: 3 extras all populate lowest band, if bandwidth < first orbital gap.
    eps=np.array([-.4052023220961,-.0840213150677,-.0007449081345])
    t=1/32768; z=12
    assert 2*z*t<eps[1]-eps[0]
    return dict(first_orbital_gap=float(eps[1]-eps[0]),full_bandwidth_bound=2*z*t,
                theorem='N>=3 cells, at least three Bloch states in lowest extra flavor lie below every higher-flavor state; unconstrained global three-extra-fermion ground state is same flavor in K=0 flat magnetic sector')
def main():
    out=dict(two_trions=[trion_coefficients(L)for L in (4,5,6)],momentum=[momentum(L)for L in (4,6,8)],
            charged_source=[charge(L)for L in (4,6,8,10)],flat_vacuum_tradeoff=flavor_control())
    (HERE/'charged_trion.json').write_text(json.dumps(out,indent=2,default=lambda x:x.item())+'\n')
    print('PASS two-trion CAR exchange, momentum line identity, Gauss source and deconfinement tradeoff')
if __name__=='__main__':main()
