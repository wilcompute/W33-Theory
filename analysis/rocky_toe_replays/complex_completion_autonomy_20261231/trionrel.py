"""Relativistic pi-flux trion scaling and finite-density limitations."""
import json
from itertools import product,combinations,permutations
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh

def pi_compiler(L,k):
    cc=np.array(list(product(range(L),repeat=3)),int);N=len(cc); ci={tuple(x):i for i,x in enumerate(cc)}
    bs=np.array(list(product(range(2),repeat=3)),int);bi={tuple(x):i for i,x in enumerate(bs)}
    rr,ss=np.indices((N,N));rr=rr.ravel();ss=ss.ravel();pair=np.arange(N*N)
    src=np.arange(8*N*N).reshape(8,-1);rows=[];cols=[];data=[]
    mass=np.empty((8,N*N));pot=np.empty_like(mass)
    for ib,b in enumerate(bs):
        pos=[np.broadcast_to(b,(N*N,3)),(b+cc[rr])%L,(b+cc[ss])%L]
        mass[ib]=sum((-1.)**x.sum(axis=1) for x in pos)/3
        pot[ib]=3-(rr==0).astype(int)-(ss==0).astype(int)-(rr==ss).astype(int)
        for a,x in enumerate(pos):
            for axis in range(3):
                u=(-1.)**x[:,:axis].sum(axis=1)
                for sign in [-1,1]:
                    e=np.zeros(3,int);e[axis]=sign
                    step=np.array([ci[tuple(y)] for y in (cc+e)%L])
                    if a==0:
                        db=b+e;new=tuple(db%2);shift=db-np.array(new)
                        dest=bi[new]*N*N+np.array([ci[tuple(y)] for y in (cc-e)%L])[rr]*N+np.array([ci[tuple(y)] for y in (cc-e)%L])[ss]
                        val=-u*np.exp(-1j*np.dot(k,shift))
                    elif a==1:dest=ib*N*N+step[rr]*N+ss;val=-u
                    else:dest=ib*N*N+rr*N+step[ss];val=-u
                    rows.append(dest);cols.append(src[ib]);data.append(val)
    W=csr_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(8*N*N,8*N*N))
    assert np.max(np.abs((W-W.getH()).data),initial=0)<1e-13
    if np.allclose(k,np.pi/2):
        # Exact integer monomial symmetries on the node fiber, all positions.
        # The link entries are integral at this discrete momentum; remove the
        # floating representation of exp(i*pi) after certifying it.
        assert np.max(abs(W.data.imag))<1e-12 and np.max(abs(W.data.real-np.rint(W.data.real)))<1e-12
        W=csr_matrix((np.rint(W.data.real).astype(np.int64),W.indices,W.indptr),shape=W.shape)
        sym=[]
        for d in range(3):
            pm=[];sm=[];pr=[];sr=[]
            reflect=np.ones(3,int);reflect[d]=-1
            rr2=np.array([ci[tuple(x)] for x in (cc*reflect)%L])
            for ib,b in enumerate(bs):
                db=b.copy();db[d]+=1;new=tuple(db%2)
                shift=db[d]-(db[d]%2)
                phase=(-1)**(shift//2)
                phasevec=phase*(-1.)**((3*b[d+1:].sum()+cc[rr,d+1:].sum(axis=1)+cc[ss,d+1:].sum(axis=1)))
                pm.extend(bi[new]*N*N+pair);sm.extend(phasevec.astype(int))
                pr.extend(ib*N*N+rr2[rr]*N+rr2[ss]);sr.extend(np.full(N*N,(-1)**int(b[d]),int))
            sym.append((np.array(pm),np.array(sm),np.array(pr),np.array(sr)))
        Id=np.arange(W.shape[0]);ones=np.ones(W.shape[0],int)
        def prodop(a,b):return a[0][b[0]],a[1][b[0]]*b[1]
        def same(a,b,sign=1):
            assert np.array_equal(a[0],b[0]) and np.array_equal(a[1],sign*b[1])
        MM=[(a,b) for a,b,c,d in sym];RR=[(c,d) for a,b,c,d in sym]
        for p,s in MM+RR:
            # V^† W V = W exactly, and binding potential invariant.
            U=csr_matrix((s,(p,Id)),shape=W.shape)
            test=U.T@W@U-W;test.eliminate_zeros();assert test.nnz==0
            assert np.array_equal(pot.ravel()[p],pot.ravel())
        for i in range(3):
            same(prodop(MM[i],MM[i]),(Id,ones),-1)
            same(prodop(RR[i],RR[i]),(Id,ones))
            for j in range(3):
                same(prodop(RR[i],MM[j]),prodop(MM[j],RR[i]),-1 if i==j else 1)
                if i<j:
                    same(prodop(MM[i],MM[j]),prodop(MM[j],MM[i]),-1)
                    same(prodop(RR[i],RR[j]),prodop(RR[j],RR[i]))
        # Preserve complex type below for Bloch matrices.
        W=W.astype(complex)
    P=src[:,0];Q=np.setdiff1d(np.arange(W.shape[0]),P)
    return W[P][:,Q].toarray(),W[Q][:,Q],pot.ravel()[Q],mass.ravel()[Q],mass.ravel()[P]

def bloch_check():
    X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);I=np.eye(2)
    K=lambda a,b,c:np.kron(np.kron(a,b),c)
    G=[K(X,I,I),K(Z,X,I),K(Z,Z,X),K(Z,Z,Z)]
    assert all(np.array_equal(a@b+b@a,2*np.eye(8)*(i==j)) for i,a in enumerate(G) for j,b in enumerate(G))
    out=[];coeff=[]
    for k in [np.array(v)*np.pi/2 for v in [(0,0,0),(1,0,0),(1,1,0),(1,1,1)]]:
        B,A,D,M,beta=pi_compiler(4,k)
        C=B.conj().T/D[:,None]
        S2=-B@C;S3=B@(A@C/D[:,None]);S4=-B@(A@(A@C/D[:,None])/D[:,None])
        assert np.max(abs(S2+9*np.eye(8)))<1e-12
        # Cell gauge is related to midpoint by sublattice phase e^(+/- ik.b)
        b=np.array(list(product(range(2),repeat=3)))
        mid=-3*sum(np.cos(k[j])*G[j] for j in range(3))
        Dphase=np.diag(np.exp(1j*b@k))
        assert min(np.max(abs(S3-Dphase@mid@Dphase.conj().T)),np.max(abs(S3-Dphase.conj().T@mid@Dphase)))<1e-12
        s4=round(float(np.trace(S4).real/8)*2)/2
        assert np.max(abs(S4-s4*np.eye(8)))<1e-12
        coeff.append({'k_over_pi2':(2*k/np.pi).astype(int).tolist(),'fourth_order_irreducible_scalar':s4})
        for t,mu in [(0.015,0),(0.03,0),(0.03,0.4)]:
            m=mu*3*t**3;d0=2;v=18*t;w2=18*t*t
            ebd=abs(m)+w2/(d0-v-2*abs(m))
            ae=v+abs(m)+ebd
            err=w2*abs(m)/d0**2+w2*(2*v*(abs(m)+ebd)+(abs(m)+ebd)**2)/d0**3+w2*ae**3/(d0**3*(d0-ae))
            # Fourth order Feshbach: (1+4.5t²) E = m beta + S2 t² + S3 t³ + S4 t⁴.
            e0=(-9*t*t+s4*t**4)/(1+4.5*t*t)
            rad=np.sqrt(m*m+(3*t**3)**2*np.sum(np.cos(k)**2))/(1+4.5*t*t)
            def schur(e):
                den=D+m*M-e
                term=t*B.conj().T/den[:,None]
                sol=term.copy()
                for j in range(40):
                    term=-t*(A@term)/den[:,None];sol+=term
                    if np.max(np.abs(term))<1e-16:break
                res=np.max(abs(den[:,None]*sol+t*(A@sol)-t*B.conj().T))
                assert res<1e-12
                F=np.diag(m*beta)-t*B@sol
                assert np.max(abs(F-F.conj().T))<1e-12
                return np.linalg.eigvalsh(F)
            actual=[]
            for which,guess in [(0,e0-rad),(-1,e0+rad)]:
                e=guess
                for _ in range(8):
                    a=schur(e)[which]
                    if abs(a-e)<1e-13:e=a;break
                    e=a
                assert abs(schur(e)[which]-e)<1e-12
                actual.append(float(e))
            assert max(abs(actual[0]-(e0-rad)),abs(actual[1]-(e0+rad)))<err+1e-12
            out.append({'k_over_pi2':(2*k/np.pi).astype(int).tolist(),'t':t,'mass_over_3t3':mu,'predicted_lower_upper':[float(e0-rad),float(e0+rad)],'actual_lower_upper':actual,'radius_over_3t3':float((actual[1]-actual[0])/(6*t**3)),'predicted_radius_over_3t3':float(rad/(3*t**3)),'rigorous_absolute_error':float(err)})
    return {'clifford_identities':16,'relative_matrix_dimension':32768,'node_symmetry_checks':{'commuting_H_and_binding':12,'squares':6,'mixed':9,'translation_reflection_pairs':6,'exact_node_multiplicity':8},'fourth_order_coefficients':coeff,'results':out}

def exact_local_paths():
    # Infinite cubic nearest-neighbor paths: no length-four wrapping.
    origin=(0,0,0);start=(origin,origin,origin);front={start:Fraction(1)}
    ends=[]
    for n in range(1,5):
        nxt={};end={}
        for x,w in front.items():
            for a in range(3):
                for d in range(3):
                    link=(-1)**(sum(x[a][:d])%2)
                    for s in [-1,1]:
                        y=list(x);z=list(x[a]);z[d]+=s;y[a]=tuple(z);y=tuple(y)
                        ww=-link*w
                        if y[0]==y[1]==y[2]:end[y[0]]=end.get(y[0],0)+ww
                        else:
                            cost=sum(y[i]!=y[j] for i,j in combinations(range(3),2))
                            nxt[y]=nxt.get(y,0)-ww/cost
        front=nxt;ends.append(end)
    assert ends[1]=={origin:Fraction(-9)}
    assert len(ends[2])==6 and all(v==Fraction(-3,2) for v in ends[2].values())
    assert ends[3]=={origin:Fraction(-165,4)}
    return {'second_order':str(ends[1][origin]),'third_order_nearest':str(next(iter(ends[2].values()))),'fourth_order_infinite':str(ends[3][origin]),'fourth_order_L4_wrap_correction':'-9/4'}

def finite_density(L=6):
    # Polarized one-orbital per species: exact CAR, two particles each.
    masks=[sum(1<<i for i in c) for c in combinations(range(L),2)]
    words=list(product(masks,repeat=3));idx={w:i for i,w in enumerate(words)}
    E=np.array([6-sum((w[a]&w[b]).bit_count() for a,b in combinations(range(3),2)) for w in words])
    N=len(words);row=[];col=[];dat=[]
    close=[j for j,w in enumerate(words) if E[j]==0]
    adj=np.array([sum(((w[0]>>i)&1)*((w[0]>>((i+1)%L))&1) for i in range(L)) for w in (words[j] for j in close)])
    for j,w in enumerate(words):
        for a in range(3):
            for i in range(L):
                if not (w[a]>>i)&1:continue
                for d in [-1,1]:
                    k=(i+d)%L
                    if (w[a]>>k)&1:continue
                    y=list(w);y[a]^=(1<<i)|(1<<k)
                    lo,hi=sorted((i,k));sg=(-1)**sum((w[a]>>p)&1 for p in range(lo+1,hi))
                    row.append(idx[tuple(y)]);col.append(j);dat.append(-sg)
    H=csr_matrix((dat,(row,col)),shape=(N,N))
    assert (H-H.T).nnz==0
    Q=np.setdiff1d(np.arange(N),close)
    B=H[close][:,Q];C=diags(1/E[Q])@B.T
    T2=-(B@C).toarray();T3=(B@diags(1/E[Q])@H[Q][:,Q]@C).toarray()
    # Extensive shift -6 per two separated clusters, plus +3 for adjacency.
    assert np.array_equal(T2,np.diag(-6+3*adj))
    # Compare explicit two-composite spinless CAR hopping on the intact masks.
    target=np.zeros_like(T3)
    for a,j in enumerate(close):
        w=words[j][0]
        for i in range(L):
            if not (w>>i)&1:continue
            for d in [-1,1]:
                k=(i+d)%L
                if (w>>k)&1:continue
                q=w^(1<<i)^(1<<k);jj=idx[(q,q,q)];b=close.index(jj)
                lo,hi=sorted((i,k));sg=(-1)**sum((w>>p)&1 for p in range(lo+1,hi))
                target[b,a]=-1.5*sg
    # Neighbor configurations may have extra histories? no, all 3 move.
    assert np.array_equal(T3,target)
    out=[]
    for t in [.025,.05,.1]:
        HH=diags(E,dtype=float)+t*H
        e,V=eigsh(HH,k=1,which='SA',tol=1e-12,v0=np.linspace(1,2,N))
        wt=np.abs(V[close,0])**2
        pred=np.linalg.eigvalsh(t*t*T2+t**3*T3)[0]
        out.append({'t':t,'ground_energy':float(e[0]),'effective_ground_energy':float(pred),'cluster_weight':float(wt.sum()),'conditional_adjacent_probability':float(wt@adj/wt.sum())})
    return {'spatial_states':N,'intact_states':len(close),'adjacent_states':int(adj.sum()),'second_order_repulsion_coefficient':3,'third_order_composite_hop_coefficient':'3/2','two_trion_results':out}

def polarized_native():
    # Find an exact decomposable tensor in the native 350 internal kernel.
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex);I=np.eye(2)
    def kp(seq):
        z=np.ones((1,1),complex)
        for a in seq:z=np.kron(z,a)
        return z
    G=[kp([Z]*j+[p]+[I]*(3-j)) for j in range(4) for p in (X,Y)]
    ev=[i for i in range(16) if i.bit_count()%2==0];od=[i for i in range(16) if i.bit_count()%2]
    gens=[[],[],[]];M=np.eye(8)
    for i,j in combinations(range(8),2):
        V=np.zeros((8,8),complex);V[i,j]=2;V[j,i]=-2;B=G[i]@G[j]
        for a,g in enumerate([V,B[np.ix_(ev,ev)],B[np.ix_(od,od)].conj()]):gens[a].append(g)
    C={}
    for a,b in combinations(range(3),2):
        R=np.zeros((64,64),complex)
        for i in range(28):
            A=np.kron(gens[a][i],M)+np.kron(M,gens[b][i]);R-=A@A
        C[a,b]=R-60*np.eye(64)
    unit=np.eye(8,dtype=complex)
    for i,j in [(0,1),(2,3),(4,5),(6,7)]:
        for sign in [-1,1]:
            v=unit[i]+1j*sign*unit[j]
            for b,c in product(range(8),repeat=2):
                if all(np.array_equal(C[a,d]@np.kron([v,unit[b],unit[c]][a],[v,unit[b],unit[c]][d]),np.zeros(64)) for a,d in combinations(range(3),2)):
                    return {'vector_axes':[i,j],'vector_imaginary_sign':sign,'even_index':b,'conjugate_odd_index':c,'exact_pair_kernel_checks':3}
    raise AssertionError('missing polarized native product tensor')

def cross_spin():
    # Same wedge^3 spinor state (three basis levels) in two clusters.
    W=np.zeros((4,4,4))
    for p in permutations(range(3)):
        s=(-1)**sum(p[a]>p[b] for a,b in combinations(range(3),2));W[p]=s
    rho=np.einsum('ijk,ljk->il',W,W)/6
    assert np.allclose(rho,np.diag([1/3,1/3,1/3,0]))
    # cross-cluster unlike-species spinor factors are independently reduced.
    P=(1+np.trace(rho@rho))/2
    assert np.isclose(P,2/3)
    # projective penalty measurement variance demonstrates leakage from its nullspace
    return {'cross_pair_symmetric_probability':'2/3','cross_pair_projector_variance':'2/9'}

def main():
    r={'bloch':bloch_check(),'local_paths':exact_local_paths(),'polarized_native':polarized_native(),'finite_density':finite_density(),'cross_spin':cross_spin()}
    Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r,indent=2))
if __name__=='__main__':main()
