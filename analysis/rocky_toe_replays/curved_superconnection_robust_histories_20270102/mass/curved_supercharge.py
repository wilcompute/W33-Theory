"""Finite filled configuration-space supercharge with nonflat excitation connection.
Local matter differential q=r|odd><even| and curvature homotopy.
All validation is finite dimensional; no inferred continuum gauge theory.
"""
from pathlib import Path
from itertools import product
import numpy as np
import json
from scipy.linalg import expm

X=np.array([[0,1],[1,0]],complex); Z=np.diag([1.,-1.]); I=np.eye(2,dtype=complex)

def matrices(n,periodic,ux,uy):
    vertices=list(product(range(n),repeat=2)); vid={v:k for k,v in enumerate(vertices)}
    def step(v,axis):
        w=list(v);w[axis]+=1
        if periodic:w[axis]%=n
        return tuple(w)
    edges=[(v,a) for v in vertices for a in (0,1) if step(v,a) in vid]
    eid={e:k for k,e in enumerate(edges)}
    faces=[v for v in vertices if (v,0) in eid and (v,1) in eid and (step(v,0),1) in eid and (step(v,1),0) in eid]
    c=ux.shape[0]; d0=np.zeros((len(edges)*c,len(vertices)*c),complex)
    d1=np.zeros((len(faces)*c,len(edges)*c),complex)
    for (v,a),i in eid.items():
        d0[c*i:c*(i+1),c*vid[v]:c*(vid[v]+1)]-=np.eye(c)
        j=vid[step(v,a)]
        d0[c*i:c*(i+1),c*j:c*(j+1)]+=(ux,uy)[a]
    for i,v in enumerate(faces):
        for label,mat in [((step(v,0),1),ux),((v,1),-np.eye(c)),((step(v,1),0),-uy),((v,0),np.eye(c))]:
            j=eid[label];d1[c*i:c*(i+1),c*j:c*(j+1)]+=mat
    return d0,d1,vertices,edges,faces

def pair_complex(d0,d1,r):
    n1,n0=d0.shape;n2=d1.shape[0]
    # total degree order (0,+); (0,-),(1,+); (1,-),(2,+); (2,-)
    F=d1@d0
    A=np.vstack((r*np.eye(n0),d0))
    B=np.block([[-d0,r*np.eye(n1)],[-F/r,d1]])
    C=np.hstack((-d1,r*np.eye(n2)))
    return A,B,C

def laplacians(blocks):
    # Laplacians 1/2 (D†D+DD†) on degrees, no matrix truncation.
    A,B,C=blocks
    return [A.conj().T@A/2,(A@A.conj().T+B.conj().T@B)/2,
            (B@B.conj().T+C.conj().T@C)/2,C@C.conj().T/2]

def nonzero(a,eps=1e-9):
    return a[a>eps]

def verify_full(n,periodic,angle,g,r):
    ux=expm(1j*angle*X);uy=expm(1j*angle*Z)
    d0,d1,verts,edges,faces=matrices(n,periodic,ux,uy)
    d0*=np.sqrt(2*g);d1*=np.sqrt(2*g)
    A,B,C=pair_complex(d0,d1,r)
    H=laplacians((A,B,C)); E=[np.linalg.eigvalsh(a) for a in H]
    residual=max(np.linalg.norm(B@A),np.linalg.norm(C@B))
    assert residual<1e-10
    even=np.sort(np.r_[E[0],E[2]]);odd=np.sort(np.r_[E[1],E[3]])
    assert np.max(abs(even-odd))<1e-9
    assert min(even)>r*r/2*(1-1e-8)
    # Vacuum-line restriction flat and independent of excitation holonomy.
    v0,v1,*_=matrices(n,periodic,np.ones((1,1)),np.ones((1,1)))
    assert np.linalg.norm(v1@v0)<1e-12
    ve=[np.linalg.eigvalsh(g*v0.conj().T@v0),np.linalg.eigvalsh(g*(v0@v0.conj().T+v1.conj().T@v1)),np.linalg.eigvalsh(g*v1@v1.conj().T)]
    zero=[int(sum(abs(z)<1e-9))for z in ve]
    assert zero==([1,2,1] if periodic else [1,0,0])
    # Gauge-covariance: independent rotations in each site excitation doublet.
    gs=[expm(1j*(.13+i*.21)*(X+Z)) for i in range(len(verts))]
    vid={v:k for k,v in enumerate(verts)}
    def diag(gs):
        size=len(gs); G=np.zeros((size*2,size*2),complex)
        for j,a in enumerate(gs):G[2*j:2*j+2,2*j:2*j+2]=a
        return G
    G0=diag(gs);G1=diag([gs[vid[v]]for v,a in edges]);G2=diag([gs[vid[v]]for v in faces])
    b0=G1@d0@G0.conj().T;b1=G2@d1@G1.conj().T
    E2=[np.linalg.eigvalsh(h)for h in laplacians(pair_complex(b0,b1,r))]
    ge=max(np.max(abs(a-b))for a,b in zip(E,E2));assert ge<2e-9
    # At fixed total degree, off-diagonal matter parity/flux-form transitions
    # demonstrate non-product coupling. Diagonal static spectator would have zero.
    n0=d0.shape[1];n1=d0.shape[0]
    parity1=np.diag(np.r_[-np.ones(n0),np.ones(n1)])
    coupling=float(np.linalg.norm(H[1]@parity1-parity1@H[1],2))
    if abs(angle)>1e-8:assert coupling>1e-7
    else:assert coupling<1e-10
    # Exact reciprocal mixing at finite time in a normalized basis state.
    tau=.07; U=expm(-1j*tau*H[1]);transition=float(np.linalg.norm(U[n0:,:n0],2)**2)
    return dict(n=n,periodic=periodic,angle=angle,g=g,r=r,dimensions=[len(z)for z in E],
                zero_counts=zero,excitation_gap=float(min(even)),maximum_excitation=float(max(even)),
                nilpotence_residual=float(residual),parity_residual=float(np.max(abs(even-odd))),
                gauge_covariance_residual=float(ge),curvature_norm=float(np.linalg.norm(d1@d0,2)),
                curvature_correction_norm=float(np.linalg.norm(d1@d0,2)/r),
                matter_parity_commutator_norm=coupling,max_transfer_probability=transition)

def soft_limit(theta,g, kx=0.,ky=0.):
    U=expm(1j*theta*X);V=expm(1j*theta*Z)
    a=np.sqrt(2*g)*(np.exp(1j*kx)*U-I)
    b=np.sqrt(2*g)*(np.exp(1j*ky)*V-I)
    d0=np.vstack((a,b));d1=np.hstack((-b,a));F=d1@d0
    Fsv=np.linalg.svd(F,compute_uv=False)
    assert min(Fsv)>1e-9
    rows=[]
    # Nonzero singular values of exact middle block, numerically stable even at degeneracy.
    for r in (.5,.2,.08,.03,.01,.003):
        _,B,_=pair_complex(d0,d1,r)
        s=np.linalg.svd(B,compute_uv=False)[:4]**2
        s.sort()
        prod_exact=np.linalg.det(r*r*I+d0.conj().T@d0)*np.linalg.det(r*r*I+d1@d1.conj().T)
        # equivalent to Sylvester reduction of det(AA†)det(BB†), dimensions cancel
        # check expression itself in 2-color momentum block.
        assert abs(np.prod(s)/prod_exact.real-1)<2e-8
        assert s[0]>=r*r*(1-1e-8)
        rows.append(dict(r=r,soft_ratio=(s[:2]/r**2).tolist(),stiff_scaled=(s[2:]*r**2).tolist(),
                         product_ratio=float(np.prod(s)/prod_exact.real),product=float(np.prod(s))))
    stiff=rows[-1]['stiff_scaled']
    assert np.max(abs(np.sort(Fsv**2)-stiff))<2e-4
    return dict(theta=theta,g=g,kx=kx,ky=ky,curvature_singular_squared=sorted((Fsv**2).tolist()),rows=rows)

def gauss_quotient():
    # Two triangular loops joined at root. Six link angles in F3; four
    # independent vertex gauge transformations. Exact gauge-invariant orbit basis.
    ed=[(0,1),(1,2),(2,0),(0,3),(3,4),(4,0)]
    B=np.zeros((6,5),int)
    for i,(a,b) in enumerate(ed):B[i,a]=1;B[i,b]=-1
    all_angles=list(product(range(3),repeat=6))
    flux=lambda a:(sum(a[:3])%3,sum(a[3:])%3)
    orbit={v:set() for v in product(range(3),repeat=2)}
    for a in all_angles:orbit[flux(a)].add(a)
    checks=0
    for (x,y),vs in orbit.items():
        rep=np.array((x,0,0,y,0,0))
        actual={tuple((rep+B@np.array((0,)+v))%3) for v in product(range(3),repeat=4)}
        assert actual==vs and len(vs)==81
        for a in vs:
            for j in range(6):
                b=list(a);b[j]=(b[j]+1)%3
                assert flux(b)==((x+int(j<3))%3,(y+int(j>=3))%3);checks+=1
    return dict(raw_configs=len(all_angles),orbit_count=len(orbit),orbit_size=81,electric_shift_checks=checks)

def main():
    rows=[verify_full(n,p,t,g,r) for n in (2,3) for p in (False,True) if not(n==2 and p)
          for t in (0.,.47,1.15) for g,r in ((.17,.31),(.08,.12))]
    soft=[soft_limit(t,g,kx,ky)for t in (.47,1.15)for g in (.08,.17)for kx,ky in ((0.,0.),(2*np.pi/3,0.),(2*np.pi/3,4*np.pi/3))]
    out=dict(full=rows,soft=soft,gauss=gauss_quotient(),
      scope='Finite gauge-configuration cochains with supplied SU2 transport, neutral vacuum and exact homotopy repair; no continuum gauge photon, cosmic constant or soft partner removal.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(len(rows),'full controls,',len(soft),'soft blocks',out['gauss'])
    print('nonflat sample',rows[-1]);print('soft sample',soft[-1]['rows'][-1])
if __name__=='__main__':main()
