"""Compressed unrestricted fourth-order exceptional RG: charge-resolved response.
Conditional on unique top singlet ground and representation branching.
Reproduce strong coefficients before iterating. No dense 2^32 Fock matrices."""
import json
from itertools import combinations,product
from collections import defaultdict
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix
from toe_20261212_spin11_induced import gamma
from toe_20261212_offsurface_gram import w

def sign(t):return (-1)**sum(a>b for i,a in enumerate(t) for b in t[i+1:])
def static():
    _,_,M=gamma()
    p=list(combinations(range(32),2));ix={a:i for i,a in enumerate(p)}
    V=np.zeros((496,10),complex);P0=np.zeros((496,496))
    for i,j in product(range(16),repeat=2):
        a=ix[i,16+j];b=ix[j,16+i];P0[a,a]+=.5;P0[a,b]+=.5;V[a]=M[:,i,j]
    P10=V@V.conj().T/16;Ps=[P10,P0-P10,np.eye(496)-P0]
    psi=defaultdict(complex)
    for a in range(10):
        z=np.flatnonzero(V[:,a])
        for i,j in product(z,repeat=2):
            t=p[i]+p[j]
            if len(set(t))==4:psi[tuple(sorted(t))]+=sign(t)*np.conj(V[i,a]*V[j,a])
    Z=np.zeros((496,496),complex)
    for t,v in psi.items():
        if not v:continue
        for a,b in combinations(range(4),2):
            x=(t[a],t[b]);y=tuple(t[k] for k in range(4) if k not in (a,b))
            Z[ix[x],ix[y]]=sign(x+y)*v
    assert np.max(abs(Z.conj().T@Z-(2304*Ps[0]+64*Ps[2])))<1e-10
    assert np.max(abs(Z@Z.conj().T-(2304*Ps[0].T+64*Ps[2].T)))<1e-10
    R=sum(float(z)*P for z,P in zip(w(1),Ps));R4=np.zeros((32,32,32,32),complex)
    for a,b in zip(*np.nonzero(R)):
        i,j=p[a];k,l=p[b];v=R[a,b]
        R4[i,j,k,l]=R4[j,i,l,k]=v;R4[j,i,k,l]=R4[i,j,l,k]=-v
    I=np.eye(32)
    E=(.125*np.einsum('ik,jl->ijkl',I,I)-R4.transpose(3,0,1,2)-(.125**2)*np.einsum('ij,kl->ijkl',I,I)).reshape(1024,1024)
    ev,U=np.linalg.eigh(E)
    ns=[7/30,3/20,1/12];Es=[]
    for v,m in zip(ns,[135,210,630]):
        u=U[:,abs(ev-v)<1e-9];assert u.shape[1]==m;Es.append(u@u.conj().T)
    # Verify the neutral eigenprojectors correspond to spin and internal representations.
    # Spin generators on End(32) by commutator, classify trace.
    for j,P in enumerate(Es):
        if j==1: # spin-singlet 210: all supported matrices commute with Pauli spin
            X=np.kron(np.array([[0,1],[1,0]]),np.eye(16));K=np.kron(X,np.eye(32))-np.kron(np.eye(32),X.T)
            assert np.max(abs(K@P))<1e-9
    states=[{0:1.0}]
    for P in Ps:
        i=int(np.argmax(P.diagonal().real));v=P[:,i].conj()/np.sqrt(P[i,i].real)
        states.append({(1<<a)|(1<<b):v[k] for k,(a,b) in enumerate(p) if abs(v[k])>1e-13})
    # For each sample state, precompute contractions of physical free operators
    # with bath representation projectors. Coefficient conventions checked by strong replay.
    def act(m,i,create):
        if bool(m>>i&1)==create:return None
        return m^(1<<i),(-1)**((m&((1<<i)-1)).bit_count())
    def opgram(state,ops):
        rows=defaultdict(dict)
        for k,op in enumerate(ops):
            for m,v in state.items():
                z=m;a=v
                for i,c in op:
                    u=act(z,i,c)
                    if u is None:break
                    z,s=u;a*=s
                else:rows[z][k]=rows[z].get(k,0)+a
        rr=[];cc=[];vv=[]
        for j,v in enumerate(rows.values()):
            for k,a in v.items():rr.append(j);cc.append(k);vv.append(a)
        L=coo_matrix((vv,(rr,cc)),shape=(len(rows),len(ops)),dtype=complex).tocsr()
        return (L.conj().T@L).toarray()
    samples=[]
    for state in states:
        C=opgram(state,[[(b,True),(a,True)] for a,b in p])
        A=opgram(state,[[(a,False),(b,False)] for a,b in p])
        N=opgram(state,[[(i,False),(j,True)] for i,j in product(range(32),repeat=2)])
        coeff=lambda G,PP:[float(np.sum(G*P).real) for P in PP]
        samples.append(dict(N=0 if len(samples)==0 else 2,create=coeff(C,Ps),annih=coeff(A,[P.T for P in Ps]),neutral=coeff(N,Es)))
    # Independent exact Gaussian-integer contraction certificate. Construct
    # the same neutral projectors as rational polynomials in the rung-1 Gram.
    from toe_20261212_spin11_induced import clean,mul
    from scipy.sparse import csr_matrix,eye
    C=clean(csr_matrix(np.rint((960*E).real)+1j*np.rint((960*E).imag)))
    assert np.max(abs(C.toarray()-960*E))<1e-12
    Id=eye(1024,dtype=complex,format='csr');vals=[0,224,144,80]
    eproj=[]
    for v in vals:
        P=Id;den=1
        for z in vals:
            if v!=z:P=mul(P,C-z*Id);den*=v-z
        assert not clean(mul(C,P)-v*P).nnz
        if den<0:P=-P;den=-den
        assert int(P.diagonal().sum().real)==den*{0:49,224:135,144:210,80:630}[v]
        eproj.append((P.toarray(),den))
    Pints=[(np.rint((16*P).real)+1j*np.rint((16*P).imag),16) for P in Ps]
    for (P,den),Q in zip(eproj[1:],Es):assert np.max(abs(P/den-Q))<1e-12
    exact_states=[{0:1}]
    for P,den in Pints:
        i=int(np.argmax(P.diagonal().real))
        exact_states.append({(1<<a)|(1<<b):P[k,i].conjugate() for k,(a,b) in enumerate(p) if P[k,i]})
    exact=[]
    for state in exact_states:
        n=int(sum(abs(v)**2 for v in state.values())+.5);assert n>0
        C=opgram(state,[[(b,True),(a,True)] for a,b in p])
        A=opgram(state,[[(a,False),(b,False)] for a,b in p])
        N=opgram(state,[[(i,False),(j,True)] for i,j in product(range(32),repeat=2)])
        def tr(G,PP):
            out=[]
            assert np.array_equal(G,np.rint(G.real)+1j*np.rint(G.imag))
            for P,d in PP:
                assert np.max(abs(P))*np.max(abs(G))*G.size*2<2**53
                z=np.sum(G*P);assert z.imag==0 and z.real==round(z.real)
                out.append(F(int(z.real),n*d))
            return out
        exact.append([tr(C,Pints),tr(A,[(P.T,d) for P,d in Pints]),tr(N,eproj[1:])])
    want=[[[10,126,360],[0,0,0],[0,0,0]],[[F(39,4),F(441,4),315],[1,0,0],[F(27,2),F(63,4),F(63,2)]],[[F(35,4),F(445,4),315],[0,1,0],[F(15,2),F(55,4),F(75,2)]],[[F(35,4),F(441,4),316],[0,0,1],[F(33,4),F(49,4),F(77,2)]]]
    assert exact==want,exact
    for row,r in zip(samples,exact):
        for key,cs in zip(('create','annih','neutral'),r):
            assert np.max(abs(np.array(row[key])-np.array(list(map(float,cs)))))<1e-10
            row[key+'_exact']=list(map(str,cs))
    return samples

def calc(beta,eps,eta,samples):
    q=np.arange(-8,9,2,dtype=float)
    a=np.sqrt((144-q[:-1]**2-10*q[:-1])*(144-q[1:]**2+10*q[1:]))
    e,U=eigh_tridiagonal(-144+beta*q*q,eps*a);E=e[0];g=U[:,0]
    if g[0]<0:g=-g
    assert np.max(abs(g-g[::-1]))<1e-10
    def mat(di,off):return np.diag(di)+np.diag(off,1)+np.diag(off,-1)
    norm=np.sqrt(np.arange(8,0,-1)/8)
    H=mat(-525/4+beta*(q[:-1]+.5)**2+.75*eta,eps*a[:-1]*norm[1:]/norm[:-1])-E*np.eye(8)
    assert np.linalg.eigvalsh(H)[0]>0
    v=norm*g[:-1];ov=np.linalg.solve(H,v)
    hp=np.r_[ov/norm,0.];hm=hp[::-1].copy()
    s=32*v@ov;rr=32*ov@ov
    def neutral(c,spin,div):
        r=np.arange(1,8);n=np.sqrt(r*(8-r)*div)
        a0=a[1:7]*r[:-1]/(r[:-1]+1)*n[1:]/n[:-1]
        H=mat(-c+beta*q[1:8]**2+eta*spin,eps*a0)-E*np.eye(7)
        assert np.linalg.eigvalsh(H)[0]>0
        v=(hp[1:8]+hm[1:8])*n
        return float(v@np.linalg.solve(H,v)),np.linalg.eigvalsh(H).tolist()
    neutral_rows=[neutral(124,2,1/30),neutral(120,0,3/140),neutral(116,2,1/84)]
    def charged(k,c,spin,ss):
        # columns A_r = pair-create|r>, D_r = paired-annihilate|r+1>.
        # CAR double commutator formula Qdag D_r = s A_{r+1}
        # + r/(r+2) a_{r+1} D_{r+1}, valid for arbitrary pair.
        L=[];starts=[0]
        for r in range(8):
            G=np.array([[float(w(8-r)[k]),ss*a[r]/7680],[ss*a[r]/7680,float(w(r+1)[k])]])
            ev,U=np.linalg.eigh(G);assert ev[0]>-1e-10
            M=np.sqrt(ev[ev>1e-11])[:,None]*U[:,ev>1e-11].T
            L.append(M);starts.append(starts[-1]+len(M))
        n=starts[-1];assert n==[8,14,14][k]
        H=np.zeros((n,n));v=np.zeros(n);z=np.zeros(n)
        for r in range(8):
            sl=slice(starts[r],starts[r+1]);H[sl,sl]=(-c+beta*(q[r]+1)**2+eta*spin-E)*np.eye(L[r].shape[0])
            v[sl]=L[r][:,0]*hp[r];z[sl]=L[r][:,1]*hm[r+1]
            if r==7:continue
            sr=slice(starts[r+1],starts[r+2])
            M=np.array([[a[r],ss],[0,r/(r+2)*a[r+1]]])
            X=L[r+1]@M@np.linalg.pinv(L[r])
            assert np.max(abs(X@L[r]-L[r+1]@M))<1e-9
            # Independent adjoint check: Q D_{r+1}=a_{r+1} D_r
            assert np.max(abs(X.T@L[r+1][:,1]-a[r+1]*L[r][:,1]))<1e-9
            H[sr,sl]=eps*X;H[sl,sr]=eps*X.T
        assert np.linalg.eigvalsh(H)[0]>0
        y=np.linalg.solve(H,v);zz=np.linalg.solve(H,z)
        return [float(v@y),float(z@zz),float(v@zz)],np.linalg.eigvalsh(H).tolist()
    ch=[charged(0,135,0,48),charged(1,119,0,0),charged(2,119,2,8)]
    out=[]
    for row in samples:
        nf=row['N'];u=(q+8)/16
        h=32*u*hm+nf*((1-u)*hp-u*hm)
        hh=U.T@h;scalar=sum(hh[1:]**2/(e[1:]-E))
        v=s*rr-scalar-sum(x*y[0] for x,y in zip(row['neutral'],neutral_rows))-4*sum(x*y[0][1]+z*y[0][0] for x,z,y in zip(row['create'],row['annih'],ch))
        out.append(float(v))
    E0,E10,E126,E360=out
    aa=(E10-E126)/16;dd=(E360-E126)/2;bb=(E0-E126-25*aa)/15;cc=E0-144*aa-64*bb
    ee=-4*(ch[0][0][2]*48*10+ch[2][0][2]*8*360)/7680
    return dict(input=[beta,eps,eta],coefficients=[cc,aa,bb,dd,ee],output=[-bb/aa,-ee/aa,-dd/aa],samples=out,
        odd_response=float(s),charged=ch,neutral=neutral_rows,ground=float(E))
def run():
    samples=static();r=calc(1,.5,0,samples)
    expected=np.array([float(F(x)) for x in ['54449956/71209416915','-821045/20214286092','117876929/3133214344260','-110941/18576369630','1241/65959630']])
    assert np.max(abs(np.array(r['coefficients'])-expected))<1e-10,(r,expected,samples)
    # Independent on-surface pole check, at several different u,eta.
    from pathlib import Path
    import sys
    root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
    terms=json.loads((root/'data/toe_20261212_pole_transfer_results.json').read_text(encoding='utf-8-sig'))['pole_terms']
    keys=['constant','C12_minus_C10','q_squared','spin_SU2_Casimir','quartet']
    cross=[]
    for u,eta in ((.9,-.2),(.95,-.15),(1.01,.01),(1.,.5),(1.2,1.)):
        E=29*u-51/4*(u-1)+.75*eta
        coef=np.zeros(5);coef[0]=256/E**3
        for row,inv in terms:
            p,k=row['B5_form'],row['D5_form'];spin=2 if p in (3,4) else 0
            d=u*row['energy_gap']+(u-1)*((140 if spin else 144)-k*(10-k)-144)+spin*eta
            coef+=np.array([float(F(inv[z])) for z in keys])/(E*E*d)
        actual=np.array(calc(u,u/2,eta,samples)['coefficients'])
        error=float(np.max(abs(actual-coef)));assert error<1e-11,(u,eta,actual,coef)
        cross.append(dict(u=u,eta=eta,max_error=error))
    # Orthogonal interlacing count in doubled highest weights.
    def branch(lam,nu):
        # D6 -> B5 -> D5, each step multiplicity-free.
        import itertools
        l=list(lam);l[-1]=abs(l[-1]);n=list(nu);n[-1]=abs(n[-1])
        return sum(all(m[i]>=n[i] and (i==4 or n[i]>=m[i+1]) for i in range(5))
            for m in itertools.product(*(range(l[i+1],l[i]+1,2) for i in range(5))))
    dims=[branch((15,1,1,1,1,-1),(1,1,1,1,1)),
          branch((16,0,0,0,0,0),(2,0,0,0,0)),
          branch((14,2,2,2,2,-2),(2,2,2,2,2)),
          branch((14,2,2,2,0,0),(2,2,2,0,0)),
          branch((14,2,2,2,2,-2),(2,2,2,2,0)),
          branch((14,2,2,2,0,0),(2,2,0,0,0)),
          branch((14,2,2,2,0,0),(2,2,2,2,0))]
    # triplet 210 may be in D6 lambda (7,1,1,1,0,0), B5 mu4=1.
    assert dims==[8,8,7,14,7,7,7],dims
    x=np.array([1.,.5,0.]);rows=[]
    for k in range(15):
        z=calc(*x,samples);rows.append(z);x=np.array(z['output'])
    assert np.linalg.norm(x-np.array(calc(*x,samples)['output']))<1e-9
    h=1e-5;J=np.column_stack([(np.array(calc(*(x+h*v),samples)['output'])-np.array(calc(*(x-h*v),samples)['output']))/(2*h) for v in np.eye(3)])
    # Rigorous rational comparison gap at rational rounded fixed point.
    # Every spin sector and charge parity included; see preceding proof.
    from fractions import Fraction as F0
    b,eps,eta=[F0(round(float(v)*10**9),10**9) for v in x]
    maxima=[144,142.5,140,136.5,132,126.5,120,112.5,104,94.5,84,72.5,60,46.5,32,16.5,0]
    def sturm(c,off,j,cut):
        q=[F0(-8)+off+2*k for k in range(9) if F0(-8)+off+2*k<=8]
        ds=[b*v*v-c+eta*F0(j,2)*(F0(j,2)+1)-cut for v in q]
        bs=[eps*eps*max(0,c-v*v-10*v)*max(0,c-z*z+10*z) for v,z in zip(q,q[1:])]
        n=0;prev=F0(1);cur=ds[0];assert cur;n+=cur<0
        for k in range(1,len(q)):
            if not bs[k-1]:prev,cur=F0(1),ds[k];assert cur;n+=cur<0
            else:
                nxt=ds[k]*cur-bs[k-1]*prev;assert nxt;n+=nxt*cur<0;prev,cur=cur,nxt
        return n
    E=calc(float(b),float(eps),float(eta),samples)['ground']
    hi=F0(int(np.ceil(E*10**7)),10**7);cut=hi+7
    assert sturm(F0(144),F0(0),0,hi)==1 and sturm(F0(144),F0(0),0,cut)==1
    for j,c in enumerate(maxima):
        c=F0(c if j else 140)-(F0(45,4) if j%2 else 0)
        for off in ((F0(1,2),F0(3,2)) if j%2 else (F0(0),F0(1))):
            assert sturm(c,off,j,cut)==0,(j,off,cut)
    # Any input within infinity-radius 1e-3 of rational center
    # has gap >=7-2*.001*(64+304+72) by Weyl.
    certificate=dict(center=list(map(str,[b,eps,eta])),ground_upper=str(hi),gap_at_center_lower=7,
        box_radius='1/1000',uniform_gap_lower='153/25')
    assert max(abs(np.linalg.eigvals(J)))<.2
    return dict(input_gap_certificate=certificate,on_surface_crosscheck=cross,branch_multiplicities=dims,strong_replay=r,fixed_point=x.tolist(),jacobian=J.tolist(),jacobian_eigenvalues=np.linalg.eigvals(J).tolist(),iterations=rows,sample_contractions=samples,
        scope='unrestricted numerical ladder map, representation selection and CAR identities; no interval fixed-point certificate yet')
if __name__=='__main__':print(json.dumps(run(),indent=2))
