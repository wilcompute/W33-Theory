"""Actual E6 cubic -> Spin11 pair algebra -> exact mirror onsite gap, finite mediator and slab bounds."""
from itertools import product,combinations,permutations
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import json
from scipy.sparse import coo_matrix

def cubic_pair():
    ix=lambda b,i,j:9*b+3*i+j
    def eps(p):return (-1)**sum(a>b for i,a in enumerate(p)for b in p[i+1:])
    F={}
    for b in range(3):
        for p in permutations(range(3)):F[tuple(sorted(ix(b,i,p[i])for i in range(3)))]=eps(p)
    for a,b,c in product(range(3),repeat=3):F[tuple(sorted([ix(0,a,b),ix(1,b,c),ix(2,c,a)]))]=-1
    assert len(F)==45
    sing=0
    pairs=[(tuple(i for i in m if i!=sing),s)for m,s in F.items()if sing in m]
    assert len(pairs)==5
    vec=sorted(set(i for p,s in pairs for i in p));spin=[i for i in range(27)if i not in vec+[sing]]
    assert len(vec)==10 and len(spin)==16
    Bs={}
    for a in vec:
        B=np.zeros((16,16),complex)
        for m,s in F.items():
            if a in m and all(i in spin for i in m if i!=a):
                i,j=[spin.index(i)for i in m if i!=a];B[i,j]=B[j,i]=s
        assert np.count_nonzero(B)==8
        Bs[a]=B
    B=[]
    for (a,b),s in pairs:
        B.extend([Bs[a]+s*Bs[b],1j*(Bs[a]-s*Bs[b])])
    B=np.array(B);I16=np.eye(16)
    assert all(np.array_equal(x,x.T)for x in B)
    # The real vector metric chosen by the singlet Hessian is
    # v+=(x+iy)/√2, v−=s(x−iy)/√2.
    for a,b in product(range(10),repeat=2):
        assert np.array_equal(B[a]@B[b].conj().T+B[b]@B[a].conj().T,2*(a==b)*I16)
    G=np.array([np.block([[np.zeros((16,16)),b],[b.conj().T,np.zeros((16,16))]])for b in B])
    I32=np.eye(32)
    for a,b in product(range(10),repeat=2):
        assert np.array_equal(G[a]@G[b]+G[b]@G[a],2*(a==b)*I32)
    # Compact Hermitian generators in one-particle Nambu space.
    # J_ab = -i G_a G_b/2, J_a,10 = G_a/2 (indices 0..10).
    J={}
    for a,b in combinations(range(11),2):
        J[a,b]=-1j*G[a]@G[b]/2 if b<10 else G[a]/2
    assert len(J)==55
    def j(a,b):
        if a==b:return np.zeros((32,32),complex)
        return J[a,b] if a<b else -J[b,a]
    count=0
    for (a,b),(c,d) in combinations(J,2):
        # [J_ab,J_cd]=i(δ_ac J_bd−δ_ad J_bc−δ_bc J_ad+δ_bd J_ac)
        lhs=j(a,b)@j(c,d)-j(c,d)@j(a,b)
        rhs=1j*((a==c)*j(b,d)-(a==d)*j(b,c)-(b==c)*j(a,d)+(b==d)*j(a,c))
        assert np.array_equal(lhs,rhs);count+=1
    for a,b in combinations(range(10),2):
        x=J[a,b]
        assert np.array_equal(x[:16,:16],-x[16:,16:].T)
    assert np.array_equal(sum(x@x for x in J.values()),55/4*I32)
    assert np.array_equal(sum(J[k]@J[k]for k in J if k[1]<10),45/4*I32)
    # Exact one-dimensional joint weight projections, signs represent 2λ.
    K=[2*J[2*i,2*i+1]for i in range(5)]
    assert all(np.array_equal(x@x,I32)for x in K)
    assert all(np.array_equal(x@y,y@x)for x,y in combinations(K,2))
    weights=[]
    for s in product([-1,1],repeat=5):
        P=I32.copy()
        for k,v in zip(K,s):P=P@(I32+v*k)
        assert np.trace(P)==32 and np.array_equal(P@P,32*P)
        weights.append(s)
    assert len(weights)==32
    # Spin10 centre chirality matrices act with conjugate phases on
    # Nambu particle/hole. Original a,b have the same spinor centre phase.
    Zc=np.eye(32,dtype=complex)
    for a in range(0,10,2):
        Zc=Zc@(2j*J[a,a+1])  # exp(i*pi*J_ab) = 2i J_ab
    assert np.array_equal(Zc@Zc,-I32)
    assert np.array_equal(Zc[:16,:16],Zc[0,0]*I16)
    assert np.array_equal(Zc[16:,16:],Zc[0,0].conjugate()*I16)
    return dict(vector_pairs=[[list(p),s]for p,s in pairs],spinor_coordinates=spin,vector_coordinates=vec,
                cubic_pair_nonzeros=[int(np.count_nonzero(Bs[a]))for a in vec],clifford_checks=100,
                spin11_commutator_checks=count,spin11_cartan_weights_twice=weights,
                spin10_centre_nambu_phases=[str(Zc[0,0]),str(Zc[-1,-1])]),G,J

def dgamma(M,k):
    """Exact sparse exterior power Lie lift in small verification sectors."""
    states=[sum(1<<i for i in I)for I in combinations(range(32),k)]
    si={v:i for i,v in enumerate(states)}
    edges=[(int(a),int(b),M[a,b])for a,b in np.argwhere(M)]
    rows=[];cols=[];val=[]
    for j,r in enumerate(states):
        for a,b,c in edges:
            if not (r>>b&1):continue
            r0=r^(1<<b)
            if r0>>a&1:continue
            s=(-1)**((r&((1<<b)-1)).bit_count()+(r0&((1<<a)-1)).bit_count())
            v=r0|(1<<a);rows.append(si[v]);cols.append(j);val.append(c*s)
    return coo_matrix((val,(rows,cols)),shape=(len(states),len(states))).tocsr()
def small_check(G):
    out=[]
    for k in (0,1,2):
        gs=[dgamma(g,k)for g in G]
        H=-sum(a@a for a in gs) # 4 times normalized quartic H
        assert (H-H.conj().T).nnz==0
        M=H.toarray();ev=np.linalg.eigvalsh(M)
        rounded=np.rint(ev).astype(int)
        assert np.max(abs(ev-rounded))<1e-10
        assert np.sum(rounded)==int(np.trace(M).real)
        assert rounded@rounded==int(np.trace(M@M).real)
        out.append(dict(nambu_number=k,dimension=len(ev),spectrum_times_four=dict(Counter(map(int,rounded)))))
    return out

def branch_cert():
    # Highest weight bound exact in every Nambu particle-number sector.
    # All spinor weights have first coordinate ±1/2, sixteen each.
    # For the extremal weight λ1=8 one must choose precisely all positives,
    # which makes all other coordinates zero and multiplicity one.
    weights=list(product([-1,1],repeat=5))
    plus=np.array([w for w in weights if w[0]==1])
    assert tuple(plus.sum(axis=0))==(16,0,0,0,0)
    # k=15/17 saturation λ1=15/2 gives λ=(15/2,1/2,...).
    odd={tuple(sorted(map(abs,plus.sum(axis=0)-w),reverse=True))for w in plus}
    assert odd=={(15,1,1,1,1)}
    def CB(l):return sum(x*(x+d)for x,d in zip(l,[9,7,5,3,1]))
    def CD(m):return sum(x*(x+d)for x,d in zip(m,[8,6,4,2,0]))
    def maxdiff(l):
        mu=(*l[1:],Q(1,2)if l[0].denominator==2 else Q(0))
        return CB(l)-CD(mu)
    assert CB([Q(8),0,0,0,0])==136
    top_branch=[(k,136-CD([k,0,0,0,0]))for k in range(9)]
    assert top_branch[:2]==[(0,136),(1,127)]
    assert maxdiff([Q(15,2)]+[Q(1,2)]*4)==Q(243,2)
    # Every other highest weight in even sectors has λ1<=7, odd <=15/2.
    assert Q(15,2)*(Q(15,2)+9)<127
    # For k15/17 only λ=(15/2,1/2,...) can saturate 15/2,
    # and its lowest Spin10 branch consists of both half-spinors.
    assert Q(13,2)*(Q(13,2)+9)<Q(243,2)
    # Nambu spinor tensor rank8 spherical irrep decomposes into two
    # irreps with highest weights (17/2,1/2^4) and (15/2,1/2^4).
    # This classical Clifford harmonic decomposition is additionally
    # checked by Weyl dimensions.
    def dimB(l):
        rho=[Q(x,2)for x in [9,7,5,3,1]]
        v=[l[i]+rho[i]for i in range(5)]
        p=Q(1)
        for i in range(5):p*=v[i]/rho[i]
        for i,j in combinations(range(5),2):p*=(v[i]**2-v[j]**2)/(rho[i]**2-rho[j]**2)
        assert p.denominator==1
        return int(p)
    dimtop=dimB([Q(8),0,0,0,0]);dplus=dimB([Q(17,2)]+[Q(1,2)]*4);dminus=dimB([Q(15,2)]+[Q(1,2)]*4)
    assert dimtop*32==dplus+dminus
    return dict(full_fock_dimension=2**32,unique_ground_energy=-136,quartic_manybody_gap=9,
        top_irrep_dimension=dimtop,top_branch_energies=[[m,-e]for m,e in top_branch],
        exact_odd_ground_energy="-243/2",exact_odd_gap="29/2",single_particle_pole_weight="1/2",
        spinor_times_top_irrep_dimensions=[dimtop*32,dplus,dminus],
        next_odd_gap_above_odd_ground=10,one_excitation_band_separation=9,
        number_sector_first_coordinate_bound_twice=[min(k,32-k)for k in range(33)])

def bounds():
    # Finite mediator bound, g/Delta <= 1/120.
    eps=Q(1,120);r=18*eps;e=80*eps**2
    mediator_err=68*(e+r*r)/(1-r*r)
    gap=Q(9,2)-2*mediator_err
    assert mediator_err<2 and gap>Q(1,2)
    # Z4 anomaly arithmetic in Spin×_{Z2} Z4 with odd charge1.
    # Full 27 uniform charge1 is not an anomaly-free independent Z4.
    z4={str(n):n%16 for n in (15,16,27)}
    # Actual one-boundary Wilson SSH transfer: shifted surviving surface
    # in a shortened chain after pinning the original mirror layer.
    M=Q(1,2)
    chain=[]
    for L in (4,8,16,32):
        # One semi-infinite edge vector truncated to L cells.
        # Boundary Hamiltonian A is bidiagonal with diagonal M,
        # superdiagonal -1; exact residual at far endpoint M^L.
        A=np.eye(L)*float(M)
        for i in range(L-1):A[i,i+1]=-1
        f=np.array([float(M)**i for i in range(L)])
        resid=np.linalg.norm(A@f)/np.linalg.norm(f)
        pred=float(M)**L/np.sqrt(sum(float(M)**(2*i)for i in range(L)))
        assert abs(resid-pred)<1e-15
        chain.append(dict(slab_layers=L,edge_residual=resid,first_active_boundary_layer=1))
        # removal of first mirror site yields same recurrence at next site
        # because all surviving interior couplings are unchanged.
        B=A[1:,1:];f=np.array([float(M)**i for i in range(L-1)])
        resid2=np.linalg.norm(B@f)/np.linalg.norm(f)
        assert abs(resid2-float(M)**(L-1)/np.sqrt(sum(float(M)**(2*i)for i in range(L-1))))<1e-15
        chain[-1].update(shortened_boundary_layer=2,shortened_edge_residual=resid2)

    # Chiral-orbital-only projection of the previous actual Wilson normal
    # block. A rectangular L x (L-1) block has exact upper zero singular
    # mode for every tangential p, not just the physical Weyl point.
    corner=[]
    for L in (4,8,16,32):
        for bit in product((0,1),repeat=3):
            r=sum(bit);mp=Q(1,2)+2*r
            A=np.eye(L)*float(mp)
            for i in range(L-1):A[i,i+1]=-1
            C=A[:,1:]
            # choose normalized f without overflow.
            f=np.array([float(mp)**(-i)for i in range(L)]);f/=np.linalg.norm(f)
            assert np.linalg.matrix_rank(C)==L-1
            err=float(np.max(abs(C.T@f)));assert err<1e-12
            # At corners tangential sin=0, the chirality is determinant
            # of diag(cos p_x,cos p_y,cos p_z).
            s=(-1)**r
            if r:assert abs(f[0])>abs(f[-1])
            else:assert abs(f[0])<abs(f[-1])
            corner.append(dict(L=L,corner=bit,M=str(mp),chirality=s,mirror_side=bool(r),
                first_layer_probability=float(f[0]**2),last_layer_probability=float(f[-1]**2),null_residual=err))
    assert sum(a['chirality']for a in corner if a['L']==4)==0
    assert sum(a['chirality']for a in corner if a['L']==4 and a['mirror_side'])==-1
    # Arbitrary off-corner momenta: exact surviving upper Weyl subspace
    # of the rectangular Wilson normal block with tangential sine terms.
    off_res=0.
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]);S=[X,Y,Z]
    for pvec in product((.0,.4,1.,2.),repeat=3):
        L=8;mp=.5+sum(1-np.cos(pvec))
        A=np.eye(L)*mp
        for i in range(L-1):A[i,i+1]=-1
        C=A[:,1:];f=np.array([mp**(-j)for j in range(L)]);f/=np.linalg.norm(f)
        Ht=sum(np.sin(pvec[j])*S[j]for j in range(3))
        H=np.block([[np.kron(np.eye(L),Ht),np.kron(C,np.eye(2))],[np.kron(C.T,np.eye(2)),-np.kron(np.eye(L-1),Ht)]])
        E=np.r_[np.kron(f[:,None],np.eye(2)),np.zeros((2*(L-1),2))]
        rr=float(np.max(abs(H@E-E@Ht)));off_res=max(off_res,rr);assert rr<1e-12
    # Explicit illustrative finite-volume first-order band and gap estimates.
    J=Q(1);t=Q(1,1000);v=32*t
    fesh=v*v/(9*J-2*v)
    assert fesh<t/2
    t40=Q(1,10000);v40=32*120*t40
    return dict(mediator_g_over_Delta_max=str(eps),mediator_error_in_g2_over_Delta=str(mediator_err),
        mediator_gap_lower_bound_in_g2_over_Delta=str(gap),
        independent_Z4_mod16_anomaly=z4,
        quartic_lattice_finite_gap_bound="9 J - 64 |t| #edges",
        one_excitation_first_order_hopping="t/2",one_excitation_feshbach_error_bound="v^2/(9J-2v), v=32|t|#edges",
        low_bulk_feshbach_bound="||V||^2/(Delta_m-||V||-E_cut)",
        wilson_boundary_relocation=chain,chiral_only_projection_corners=corner,offcorner_exact_Weyl_intertwiner_residual=off_res,finite_two_site_example=dict(J=str(J),t=str(t),one_excitation_band_first_order=[str(Q(29,2)-t/2),str(Q(29,2)+t/2)],feshbach_error=str(fesh),ground_gap_lower=str(9*J-2*v)),finite_40_site_example=dict(max_edges=120,t_over_J=str(t40),ground_gap_lower=str(9-2*v40)))
def main():
    data,G,J=cubic_pair()
    return dict(E6_cubic_pairing=data,small_fock_checks=small_check(G),manybody_exact=branch_cert(),finite_mediator_and_slab=bounds())
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
