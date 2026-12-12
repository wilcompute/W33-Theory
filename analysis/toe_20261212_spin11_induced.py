"""Full two-Nambu susceptibility and fourth-order induced Spin11 bath interaction.
Gaussian-integer sparse operator algebra; no 2^32 Fock diagonalization."""
from itertools import combinations,product
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import lcm
import numpy as np
from scipy.sparse import csr_matrix,coo_matrix,eye
import json

def clean(a):
    a=a.tocsr();a.sum_duplicates();a.eliminate_zeros();a.sort_indices();return a
def maxabs(a):return float(np.max(abs(a.data.real)+abs(a.data.imag))) if a.nnz else 0.
def mul(a,b):
    # Bound every intermediate Gaussian integer dot product by row norm times max entry.
    bound=float(np.max(np.asarray((abs(a.real)+abs(a.imag)).sum(axis=1))))*maxabs(b)
    assert bound<2**53,bound
    c=clean(a@b);assert np.all(c.data.real==np.rint(c.data.real)) and np.all(c.data.imag==np.rint(c.data.imag))
    return c
def scale_div(a,n):
    assert n and np.all(a.data.real%n==0) and np.all(a.data.imag%n==0),(n,maxabs(a))
    b=a.copy();b.data=(b.data.real//n)+1j*(b.data.imag//n);return clean(b)

def weights():
    W=[v for v in product((-1,1),repeat=6) if v.count(-1)%2==0];S={(0,)*6}
    for w in W:S|={tuple(a+b for a,b in zip(v,w)) for v in S}
    B={v[:5] for v in S if v[0]>=v[1]>=v[2]>=v[3]>=v[4]>=0}
    rho=(9,7,5,3,1);lam=(16,0,0,0,0)
    V=[(0,)*5]+[tuple(2*s*(i==j) for i in range(5)) for j in range(5) for s in (-1,1)]
    rows=[]
    for p in range(1,6):
        ws=Counter(tuple(map(sum,zip(*[V[i] for i in ix]))) for ix in combinations(range(11),p));ans=Counter()
        for w,m in ws.items():
            v=tuple(a+b+c for a,b,c in zip(lam,w,rho));a=list(map(abs,v))
            if 0 in a or len(set(a))<5:continue
            sg=(-1)**(sum(x<0 for x in v)+sum(a[i]<a[j] for i in range(5) for j in range(i+1,5)))
            u=tuple(x-y for x,y in zip(sorted(a,reverse=True),rho));ans[u]+=sg*m
        allowed=[v for v,m in ans.items() if m and v in B];rows.append(allowed)
    assert rows==[[(14,0,0,0,0)],[(16,0,0,0,0),(14,2,0,0,0)],[(14,2,2,0,0)],[(14,2,2,2,0)],[(14,2,2,2,2)]]
    return rows

def gamma():
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    def kron(ls):
        a=np.array([[1]])
        for x in ls:a=np.kron(a,x)
        return a
    G=[kron([Z]*i+[p]+[I]*(4-i)) for i in range(5) for p in (X,Y)];C=np.eye(32,dtype=complex)
    for g in G[1::2]:C=C@g
    idx=[k for k in range(32) if k.bit_count()%2==0]
    M=np.array([(C@g)[np.ix_(idx,idx)] for g in G])
    return G,idx,M

def run():
    reps=weights();G,idx,M=gamma()
    p2=list(combinations(range(32),2));ix2={p:i for i,p in enumerate(p2)}
    pN=list(combinations(range(64),2));ixN={p:i for i,p in enumerate(pN)};dim=len(pN)
    V=np.zeros((496,10),complex);P0=np.zeros((496,496),complex)
    for i,j in product(range(16),repeat=2):
        a=ix2[i,16+j];b=ix2[j,16+i]
        P0[a,a]+=.5;P0[a,b]+=.5;V[a,:]=M[:,i,j]
    assert np.array_equal(V.conj().T@V,16*np.eye(10))
    R=944*np.eye(496)-64*P0+144*V@V.conj().T
    # 3680 times normal pair RDM, exact from invariant pair-sector weights.
    assert np.trace(R)==3680*F(3016,23)
    # Qdag amplitudes and anomalous RDM, alpha=-2/115 -> scale -64.
    psi=defaultdict(complex)
    def sgn(x):return (-1)**sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))
    for a in range(10):
        ix=np.flatnonzero(V[:,a])
        for i,j in product(ix,repeat=2):
            z=p2[i]+p2[j]
            if len(set(z))==4:psi[tuple(sorted(z))]+=sgn(z)*np.conj(V[i,a]*V[j,a])
    psi={k:v for k,v in psi.items() if v}
    assert len(psi)==240 and sum(abs(z)**2 for z in psi.values())==7680
    A=np.zeros((496,496),complex)
    for z,v in psi.items():
        for a,b in combinations(range(4),2):
            x=(z[a],z[b]);y=tuple(z[i] for i in range(4) if i not in (a,b))
            A[ix2[x],ix2[y]]=-64*sgn(x+y)*np.conj(v)
    assert np.array_equal(A,A.T)
    assert np.array_equal(V.conj().T@R@V,np.eye(10)*3680*F(1592,115))
    # Gram in basis A_ij=c_j c_i, A†_ij, E_ij=c_i†c_j-delta/2.
    R4=np.zeros((32,32,32,32),complex)
    for a,b in zip(*np.nonzero(R)):
        i,j=p2[a];k,l=p2[b];v=R[a,b]
        R4[i,j,k,l]=R4[j,i,l,k]=v;R4[j,i,k,l]=R4[i,j,l,k]=-v
    n=32;I=np.eye(n)
    # <E_ij† E_kl>=.5 delta_ik delta_jl - R4[j,k,l,i] -.25 delta_ij delta_kl
    E=1840*np.einsum('ik,jl->ijkl',I,I)-R4.transpose(3,0,1,2)-920*np.einsum('ij,kl->ijkl',I,I)
    H=np.zeros((dim,dim),complex);H[:496,:496]=R;H[496:992,496:992]=R.T
    H[:496,496:992]=A;H[496:992,:496]=A.conj().T;H[992:,992:]=E.reshape(1024,1024)
    order=[];sg=[]
    for i,j in pN:
        if j<32:order.append(ix2[i,j]);sg.append(-1)
        elif i>=32:order.append(496+ix2[i-32,j-32]);sg.append(1)
        else:order.append(992+(j-32)*32+i);sg.append(-1)
    H=clean(csr_matrix(H[np.ix_(order,order)]*np.outer(sg,sg)))
    assert (H-H.conj().T).nnz==0
    # Adjoint action on Nambu bilinears; generator matrices are doubled.
    def lift(T):
        rr=[];cc=[];vv=[]
        cols=[[(int(k),T[k,i]) for k in np.flatnonzero(T[:,i])] for i in range(64)]
        for k,(i,j) in enumerate(pN):
            for a,b,v in [(a,j,v) for a,v in cols[i]]+[(i,b,v) for b,v in cols[j]]:
                if a!=b:rr.append(ixN[min(a,b),max(a,b)]);cc.append(k);vv.append(v if a<b else -v)
        return clean(coo_matrix((vv,(rr,cc)),shape=(dim,dim)))
    C10=csr_matrix((dim,dim),dtype=complex)
    for a,b in combinations(range(10),2):
        t=(G[a]@G[b]/1j)[np.ix_(idx,idx)]
        T=np.kron(np.eye(2),t);L=np.zeros((64,64),complex);L[:32,:32]=-T.T;L[32:,32:]=T
        U=lift(L);assert (U-U.conj().T).nnz==0;C10=clean(C10+mul(U,U))
    C11=C10.copy()
    for a in M:
        L=np.zeros((64,64),complex)
        L[48:,:16]=1j*a.conj().T;L[32:48,16:32]=-1j*a.conj()
        L[16:32,32:48]=1j*a.T;L[:16,48:]=-1j*a
        U=lift(L);assert (U-U.conj().T).nnz==0;C11=clean(C11+mul(U,U))
    assert clean(mul(C10,C11)-mul(C11,C10)).nnz==0
    assert clean(mul(H,C11)-mul(C11,H)).nnz==0 and clean(mul(H,C10)-mul(C10,H)).nnz==0
    Id=eye(dim,dtype=complex,format='csr')
    def project(C,vals,v):
        P=Id;den=1
        for w in vals:
            if w==v:continue
            P=mul(P,C-w*Id);den*=v-w
        return P,den
    vals11=[4*p*(11-p) for p in range(6)];vals10=[4*p*(10-p) for p in range(6)]
    # Use common integer denominator for response; projector applied to H gives integer in this basis?
    gaps=[18,48,66,52,62,54,60,56,58];Dden=lcm(*gaps)
    # fixed common denominator via exact rational division after multiplying by 2^? 
    # all projector entries dyadic; retain rational numerator with common denominator.
    out=csr_matrix((dim,dim),dtype=complex);outden=1;rows=[];check=csr_matrix((dim,dim),dtype=complex)
    terms=[]
    cs=[0,112,136,126,130,132]
    for p,v in enumerate(vals11):
        P,dp=project(C11,vals11,v);HP=mul(H,P)
        rank=int(round(P.diagonal().sum().real/dp))
        if p==0:
            assert HP.nnz==0;continue
        # D5 branching into p-1 and p forms; p5 splits into 126+126.
        for k in (p-1,p):
            z=vals10[k]
            # Within p space only two D5 eigenvalues, use linear projector.
            zz=vals10[p if k==p-1 else p-1]
            B=mul(HP,C10-zz*Id);db=dp*(z-zz)
            if not B.nnz:continue
            if db<0:B=-B;db=-db
            # divide gcd of Gaussian integer entries and denom
            from math import gcd
            from functools import reduce
            g=reduce(gcd,[db]+[abs(int(x)) for x in B.data.real]+[abs(int(x)) for x in B.data.imag])
            B=scale_div(B,g);db//=g
            gap=2*(136-cs[p]+z//4)
            assert gap>0 and gap in gaps
            terms.append((B,db,gap))
            rows.append(dict(B5_form=p,D5_form=k,operator_rank=rank,energy_gap=gap,weight_trace=str(F(int(B.diagonal().sum().real),db*3680))))
    # Sum exact fractions with common denominator; verify partition of H.
    hden=lcm(*(b for _,b,_ in terms));test=clean(sum((B*(hden//b) for B,b,_ in terms),csr_matrix((dim,dim),dtype=complex)))
    assert clean(test-H*hden).nnz==0,(hden,maxabs(clean(test-H*hden)),rows,maxabs(H),maxabs(test))
    den=lcm(*(b*gap for _,b,gap in terms))
    chi=clean(sum((B*(den//(b*gap)) for B,b,gap in terms),csr_matrix((dim,dim),dtype=complex)))
    assert (chi-chi.conj().T).nnz==0
    # Transform O_N to i beta_i beta_j with beta=(c+c†, i(c†-c)).
    L=np.zeros((64,64),complex)
    for i in range(32):
        L[i,i]=L[i+32,i]=1;L[i,i+32]=-1j;L[i+32,i+32]=1j
    rr=[];cc=[];vv=[]
    for k,(i,j) in enumerate(pN):
        for a,b in product(np.flatnonzero(L[:,i]),np.flatnonzero(L[:,j])):
            if a==b:continue
            rr.append(ixN[min(a,b),max(a,b)]);cc.append(k);vv.append(1j*L[a,i]*L[b,j]*(1 if a<b else -1))
    U=clean(coo_matrix((vv,(rr,cc)),shape=(dim,dim)));assert clean(mul(U.conj().T,U)-4*Id).nnz==0
    X=mul(mul(U.conj().T,chi),U);den*=3680
    # Coefficients H4 = 256/29^3 -sum chi_ab L_a L_b/(4*29^2).
    coeff=defaultdict(complex);abound=defaultdict(int);a,b=X.nonzero()
    for i,j in zip(a,b):
        v=X[i,j];z=pN[i]+pN[j];key=tuple(k for k,n0 in sorted(Counter(z).items()) if n0%2)
        abound[key]+=int(abs(v.real)+abs(v.imag));assert abound[key]<2**53
        coeff[key]+=sgn(z)*v # minus from two i's cancels Feshbach minus
    coefden=4*29**2*den
    assert all(abs(v.imag)==0 for v in coeff.values() if v)
    assert not any(v for k,v in coeff.items() if len(k)==2)
    constant=F(int(coeff.pop(()).real),coefden)+F(256,29**3)
    quartic={','.join(map(str,k)):str(F(int(v.real),coefden)) for k,v in coeff.items() if v}
    assert all(len(k.split(','))==4 for k in quartic)
    # Check vector and 120 pair channel exact susceptibility against derived weights.
    # Extract <A_i† R A_j> for up pairs and anomalous within conjugate down pair.
    i=ixN[0,1];j=ixN[0+32,1+32]
    normal120=F(int(chi[i,i].real),den)
    want=(F(27,230)/62+F(91,230)/54)/2
    assert normal120==want,(normal120,want)
    # Normal order in the physical probe modes f. alpha_i=-b_i, alpha_{32+i}=a_i.
    # Use integer numerator throughout, common coefden.
    from functools import lru_cache
    @lru_cache(None)
    def order_word(w):
        # creators indexed 0..31 ascending; annihilators indexed32..63
        # in descending physical mode order (63-i).
        for j in range(len(w)-1):
            a,b=w[j:j+2]
            if a==b:return {}
            if a>b:
                v=w[:j]+(b,a)+w[j+2:];r={k:-c for k,c in order_word(v).items()}
                if a>=32 and b<32 and a+b==63:
                    for k,c in order_word(w[:j]+w[j+2:]).items():r[k]=r.get(k,0)+c
                return {k:c for k,c in r.items() if c}
        return {w:1}
    nc=defaultdict(complex);nbound=defaultdict(int)
    for key,v in coeff.items():
        if not v:continue
        options=[((i,-1j),(63-i,1j)) if i<32 else ((i-32,1),(95-i,1)) for i in key]
        for term in product(*options):
            w=tuple(x[0] for x in term);z=v
            for _,a in term:z*=a
            for k,c in order_word(w).items():
                nbound[k]+=int(abs(z.real*c)+abs(z.imag*c));assert nbound[k]<2**53
                nc[k]+=z*c
    assert all(z.real==round(z.real) and z.imag==round(z.imag) for z in nc.values())
    nc={k:v for k,v in nc.items() if v}
    const0=constant+F(int(nc.pop((),0).real),coefden)
    linear=[nc.pop((i,63-i),0) for i in range(32)]
    assert len(set(linear))==1 and linear[0].imag==0
    lin=F(int(linear[0].real),coefden)
    # Qdag coefficient, compare every anomalous monomial.
    qcoef=next(F(int(nc.get(k,0).real),coefden*int(v.real)) for k,v in psi.items() if v.real)
    for k,v in psi.items():
        assert nc.pop(k,0)==v*int(qcoef*coefden)
        w=tuple(sorted(63-i for i in k));assert nc.pop(w,0)==v.conjugate()*int(qcoef*coefden)
    T=np.zeros((496,496),complex)
    for k,v in nc.items():
        assert len(k)==4 and k[0]<32 and k[1]<32 and k[2]>=32 and k[3]>=32
        a=ix2[k[0],k[1]];b=ix2[63-k[3],63-k[2]];T[a,b]=v
    assert np.array_equal(T,T.conj().T)
    P10=V.conj()@V.T/16;P126=P0-P10;P360=np.eye(496)-P0
    co=[]
    for P,rank in zip((P10,P126,P360),(10,126,360)):
        PP=csr_matrix(16*P);TT=csr_matrix(T);TP=mul(TT,PP)
        val=F(sum(int(x.real) for x in TP.diagonal()),16*rank)
        # Exact dyadic comparison; integer product bounds checked by mul.
        assert clean(TP*val.denominator-PP*val.numerator).nnz==0
        co.append(val/coefden)
    r10,r126,r360=co
    # n(n-1)/2*r360 + [n(n+2)/8-S²/2]*(r126-r360)+K/16*(r10-r126)
    kcoef=(r10-r126)/16;scoef=-(r126-r360)/2
    n2=r360/2+(r126-r360)/8;n1=lin-r360/2+(r126-r360)/4
    # K=C12-C10-q²+10q; n=16+2q. q-linear must cancel.
    assert 64*n2+2*n1+10*kcoef==0
    chargecoef=4*n2-kcoef
    shifted_const=const0+256*n2+16*n1
    # Compare H4=constant+kcoef(C12-C10)+chargecoef*q²+scoef*S²+qcoef(Qdag+Q).
    inv=dict(constant=str(shifted_const),C12_minus_C10=str(kcoef),q_squared=str(chargecoef),
        spin_SU2_Casimir=str(scoef),quartet=str(qcoef),pair_eigenvalues=list(map(str,co)),
        normal_order_constant=str(const0),normal_order_linear=str(lin))
    # Full Fock-space gap certificate for the induced Hamiltonian.
    # Particle-hole transform on down spin: quasiparticle occupation N'=16+2S_z.
    # Track possible cardinalities along with D6 weights using a bitset.
    W=[v for v in product((-1,1),repeat=6) if v.count(-1)%2==0]
    support={(0,)*6:1}
    for w in W:
        new=support.copy()
        for v,bits in support.items():
            v1=tuple(a+b for a,b in zip(v,w));new[v1]=new.get(v1,0)|(bits<<1)
        support=new
    maxima=[F(-1)]*17;second0=F(-1);top=[]
    for v,bits in support.items():
        if not(v[0]>=v[1]>=v[2]>=v[3]>=v[4]>=abs(v[5])):continue
        cas=F(sum(x*x+2*r*x for x,r in zip(v,(10,8,6,4,2,0))),4)
        for j in range(17):
            if bits>>(16+j)&1:
                maxima[j]=max(maxima[j],cas)
                if j==0 and cas==144:top.append(v)
                elif j==0:second0=max(second0,cas)
    assert maxima[0]==144 and [v for v in top if not any(v[2:])]==[(16,0,0,0,0,0)] and second0<=140,(maxima,top,second0)
    # Normalize by -kcoef. Comparison tridiagonal ladders, using c bounds.
    beta=chargecoef/(-kcoef);eps=qcoef/(-kcoef);eta=scoef/(-kcoef)
    # Exact Sturm counts at rational cutoffs; avoid zero minors by choosing nonroot cuts.
    def ladder(c,off,S):
        q=[F(-8)+off+2*j for j in range(9) if F(-8)+off+2*j<=8]
        diag=[beta*x*x-c+eta*S*(S+1) for x in q]
        offsq=[eps**2*max(0,c-x*x-10*x)*max(0,c-y*y+10*y) for x,y in zip(q,q[1:])]
        return diag,offsq
    def interval(diag,bs,j):
        def count(x):
            n=0;p0=F(1);p1=diag[0]-x;sg=1
            if p1<0:n+=1;sg=-1
            for k in range(1,len(diag)):
                if bs[k-1]==0:p0,p1=F(1),diag[k]-x;sg=1
                else:p0,p1=p1,(diag[k]-x)*p1-bs[k-1]*p0
                if p1:
                    s=1 if p1>0 else -1;n+=s!=sg;sg=s
            return n
        lo,hi=F(-1000),F(1000)
        while hi-lo>F(1,10**8):
            m=(lo+hi)/2
            if count(m)>j:hi=m
            else:lo=m
        return lo,hi
    ground=interval(*ladder(F(144),F(0),F(0)),0)
    first=interval(*ladder(F(144),F(0),F(0)),1)
    bounds=[dict(spin='0',c_bound=str(max(second0,F(135))),offset='0',energy_lower=float(interval(*ladder(max(second0,F(135)),F(0),F(0)),0)[0]))]
    competitors=[first[0]]
    for j,cm in enumerate(maxima):
        S=F(j,2)
        c= max(second0,F(135)) if j==0 else cm
        # Half-integral spin implies D5 spinorial representation C10>=45/4.
        if j%2:c-=F(45,4)
        # Top singlet has q even only. Other irreps may use either offset.
        for off in ((F(0),F(1)) if j%2==0 else (F(1,2),F(3,2))):
            e0=interval(*ladder(c,off,S),0)[0];competitors.append(e0)
            bounds.append(dict(spin=str(S),c_bound=str(c),offset=str(off),energy_lower=float(e0)))
    gap=min(competitors)-ground[1]
    assert gap>0,(float(gap),maxima,bounds)
    inv.update(normalized_beta=str(beta),normalized_epsilon=str(eps),normalized_spin_coeff=str(eta),
        ground_energy_interval_normalized=list(map(str,ground)),global_gap_lower_normalized=str(gap),
        induced_gap_lower_coefficient=float(gap*(-kcoef)),spin_C12_maxima=list(map(str,maxima)),competing_bounds=bounds)
    # Rigorous microscopic gap for H_bath+tT on the full 64-mode system.
    # E shifted by bath ground. Feshbach at E=-a t²+e t⁴.
    tmax=F(1,250);emax=F(1,50);a=F(16,29);b=F(16,9);r=F(1,18)
    d=(a+emax*tmax*tmax)*r;rho=b+d*tmax
    rem=a*(emax*r+d*d+3*b*b*d+d**3*tmax*tmax+rho**4/(1-rho*tmax))
    assert rem<6 and rho*tmax<1
    lo=shifted_const+(-kcoef)*ground[0];hi=shifted_const+(-kcoef)*ground[1]
    next_lower=hi+gap*(-kcoef)
    assert max(abs(lo),abs(hi),abs(next_lower))+6*tmax*tmax<emax
    certified=gap*(-kcoef)-12*tmax*tmax
    assert certified>F(97,10**6)
    inv['microscopic']=dict(t_max=str(tmax),energy_window_coefficient=str(emax),Feshbach_remainder_constant_upper='6',
        induced_ground_coefficient_interval=[str(lo),str(hi)],global_gap_lower_coefficient=str(certified),
        global_gap_lower_coefficient_float=float(certified),
        scope='actual 64 fermion modes with bare hopping t; unique ground and gap >= coefficient*t^4 for 0<t<=1/250, no chemical tuning')
    return dict(invariant_reduction=inv,B5_tensor_allowed=reps,operator_dimension=dim,response_sectors=rows,
        response_denominator=den,response_nonzero=X.nnz,normal120=str(normal120),constant=str(constant),
        quartic_monomials=len(quartic),quartic_coefficients=quartic,
        scope='complete fourth-order degenerate Feshbach interaction on 32 free fermions from exact strong Spin11 bath, in rotated free Majorana basis alpha=(-b,a); not diagonalized or spatial Weyl model')
if __name__=='__main__':print(json.dumps(run(),indent=2))
