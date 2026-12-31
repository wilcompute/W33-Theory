"""Dynamical Z3 gauge dressing of affine trion propagation, and two-trion repulsion.
Replay OPENBLAS_NUM_THREADS=1 python matter.py. No flux cutoff: Z3 links exact.
"""
import itertools as it, math, json
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh

def mx(v):return float(np.max(abs(v)))
def check(v,t=1e-9):assert mx(v)<t,mx(v)
def norm(v):return float(np.linalg.norm(v))
def centered(f):return (f+1)%3-1

class Graph:
    def __init__(self,d,e,K,J):
        self.d=d;self.e=e;self.K=K;self.J=J
        self.xyz=list(it.product(range(2),repeat=d));self.v=len(self.xyz);ix={x:i for i,x in enumerate(self.xyz)}
        self.edges=[];self.ei={}
        for x in self.xyz:
            for k in range(d):
                if x[k]==0:
                    y=list(x);y[k]=1;y=tuple(y)
                    self.ei[ix[x],ix[y]]=len(self.edges);self.edges.append((ix[x],ix[y]))
        self.l=len(self.edges)
        self.G=np.zeros((self.v,self.l),int)
        for l,(a,b) in enumerate(self.edges):self.G[a,l]=1;self.G[b,l]=-1
        self.p=np.zeros((self.v,self.l),int);tree=[]
        for x in self.xyz[1:]:
            k=max(i for i,y in enumerate(x) if y);y=list(x);y[k]=0;y=tuple(y)
            l=self.ei[ix[y],ix[x]];tree.append(l);self.p[ix[x]]=self.p[ix[y]];self.p[ix[x],l]+=1
        self.chords=[l for l in range(self.l) if l not in tree];self.r=len(self.chords)
        self.B=np.zeros((self.l,self.r),int)
        for j,l in enumerate(self.chords):
            a,b=self.edges[l];self.B[:,j]=self.p[a]-self.p[b];self.B[l,j]+=1
        assert not np.any(self.G@self.B) and np.array_equal(self.B[self.chords],np.eye(self.r))
        self.rows=np.array(list(it.product(range(3),repeat=self.r)),int);self.n=len(self.rows)
        self.E=centered(self.rows@self.B.T)
        self.power=3**np.arange(self.r-1,-1,-1)
        self.faces=[]
        for a,b in it.combinations(range(d),2):
            others=[i for i in range(d) if i not in (a,b)]
            for v in it.product(range(2),repeat=len(others)):
                x=[0]*d
                for j,w in zip(others,v):x[j]=w
                y=x.copy();y[a]=1;z=y.copy();z[b]=1;w=x.copy();w[b]=1
                f=np.zeros(self.l,int)
                for u,q,s in ((x,y,1),(y,z,1),(w,z,-1),(x,w,-1)):f[self.ei[ix[tuple(u)],ix[tuple(q)]]]=s
                assert not np.any(self.G@f)
                self.faces.append(f[self.chords])
        self.V=sum((-K/2)*(self.shift(f)+self.shift(-f)) for f in self.faces)
        self.Hfield=sp.diags(e*np.sum(self.E**2,axis=1)/2)+self.V
        ev,vec=eigh(self.Hfield.toarray());self.ev0=float(ev[0]);self.g=vec[:,0]
        if self.g[0]<0:self.g=-self.g
        self.gap=float(ev[1]-ev[0]);assert self.gap>1e-9
        assert self.g.min()>-1e-10
        self.delta=[]
        for l,(a,b) in enumerate(self.edges):
            p=self.p[a]-self.p[b];p[l]+=1
            assert np.array_equal(self.B@p[self.chords],p)
            self.delta.append(p[self.chords])
    def shift(self,d):
        r=((self.rows+d)%3)@self.power
        return sp.csr_matrix((np.ones(self.n),(r,np.arange(self.n))),shape=(self.n,self.n))
    def gauge(self,p):
        return sp.diags(self.e*np.sum(centered(self.E+p)**2,axis=1)/2)+self.V
    def resolvents(self):
        # Local split fluxes represented relative to identical neutral flux coordinates.
        # H_E(E + k e_l) and H_B are the exact physical split-sector operators.
        # The magnetic generator is stoquastic, resolvent inverse entrywise nonnegative.
        al=[];be=[];lo=[];hi=[];rho=[];polar=[]
        g=self.g;den=2*self.J
        assert den>self.e/2
        for l in range(self.l):
            unit=np.eye(self.l,dtype=int)[l]
            H1=self.gauge(unit).toarray();H2=self.gauge(2*unit).toarray()
            A1=H1+(den-self.ev0)*np.eye(self.n)
            A2=H2+(den-self.ev0)*np.eye(self.n)
            u=np.linalg.solve(A1,g);v=np.linalg.solve(A2,g)
            check(A1@u-g)
            assert min(u.min(),v.min())>-1e-9
            lower=g/(den+self.e/2);upper=g/(den-self.e/2)
            assert (u-lower).min()>-1e-9 and (upper-u).min()>-1e-9
            assert (v-lower).min()>-1e-9 and (upper-v).min()>-1e-9
            a=float(g@u);b=float(v@u)
            al.append(a);be.append(b);lo.append(6/(den+self.e/2)**2);hi.append(6/(den-self.e/2)**2)
            rho.append(float(abs(g@u)**2/(u@u)))
            # A virtual single split field is U_l times u; local link electric
            # excitation compared with neutral ground. This is a reciprocal dressing witness.
            pol=float(np.sum(u*u*centered(self.E[:,l]+1)**2)/(u@u)-np.sum(g*g*self.E[:,l]**2))
            polar.append(pol)
        check(np.array(al)-al[0]);check(np.array(be)-be[0])
        assert min(6*np.array(be)-lo)>-1e-9 and min(np.array(hi)-6*np.array(be))>-1e-9
        return dict(a=al[0],b=be[0],hop_coefficient=6*be[0],diag_per_edge_coefficient=3*al[0],
                    repulsion_coefficient=6*al[0],uniform_lower=lo[0],uniform_upper=hi[0],
                    split_field_overlap_min=min(rho),split_electric_delta_mean=float(np.mean(polar)))
    def matter_one(self):
        # Three particles in permutation-symmetric spatial occupation basis.
        occ=list(it.combinations_with_replacement(range(self.v),3));oi={x:i for i,x in enumerate(occ)}
        self.occ=occ
        H0=[];rr=[];cc=[];vv=[]
        for i,x in enumerate(occ):
            p=self.p[list(x)].sum(axis=0)
            q=np.bincount(x,minlength=self.v)
            assert np.all((self.G@p+q)%3==0)
            H0.append(self.gauge(p)-self.J*sum(a==b for a,b in it.combinations(x,2))*sp.eye(self.n))
            for l,(a,b) in enumerate(self.edges):
                for u,v,sgn in ((a,b,1),(b,a,-1)):
                    if q[u]==0:continue
                    y=list(x);y.remove(u);y.append(v);j=oi[tuple(sorted(y))]
                    # Bosonic occupancy coefficient is the restriction of three
                    # distinct orbital particles to S3-symmetric position amplitudes.
                    S=self.shift(sgn*self.delta[l]).tocoo()
                    rr.extend(j*self.n+S.row);cc.extend(i*self.n+S.col)
                    vv.extend(-math.sqrt(q[u]*(q[v]+1))*S.data)
                    assert np.all((self.G@(self.p[y].sum(axis=0)-p)-self.G@(sgn*np.eye(self.l,dtype=int)[l]))%3==0)
        H0=sp.block_diag(H0,format='csr')
        V=sp.csr_matrix((vv,(rr,cc)),shape=H0.shape)
        assert (V-V.T).nnz==0
        P=np.zeros((H0.shape[0],self.v))
        for x in range(self.v):P[oi[(x,x,x)]*self.n: (oi[(x,x,x)]+1)*self.n,x]=self.g
        E0=self.ev0-3*self.J;check(H0@P-E0*P)
        return H0,V,P
    def run_one(self,ts):
        res=self.resolvents();H0,V,P=self.matter_one();E0=self.ev0-3*self.J
        data=[]
        # Dense/small exact block Feshbach coefficient from one-hop history.
        # H0 is block diagonal; all one- and two-hop split histories in third order.
        # no direct same-P term for order 1; the second and third are P V R V P etc.
        Rv=np.zeros_like(P);W=V@P
        for i,x in enumerate(self.occ):
            if len(set(x))==1:continue
            sl=slice(i*self.n,(i+1)*self.n)
            if np.max(abs(W[sl]))>1e-14:
                A=H0[sl,sl].toarray()-E0*np.eye(self.n)
                Rv[sl]=np.linalg.solve(A,W[sl])
        B2=-W.T@Rv;B3=Rv.T@(V@Rv)
        adjacency=np.zeros((self.v,self.v))
        for x,y in self.edges:adjacency[x,y]=adjacency[y,x]=1
        check(B2+np.eye(self.v)*self.d*res['diag_per_edge_coefficient'],2e-9)
        check(B3+adjacency*res['hop_coefficient'],2e-9)
        for t in ts:
            H=H0+t*V
            # Symmetry degeneracies can frustrate scalar eigsh for tiny t.
            vals,U=eigsh(H,k=self.v+2,which='SA',tol=2e-12,ncv=max(4*self.v+4,40),
                        v0=np.random.default_rng(32).normal(size=H.shape[0]))
            order=np.argsort(vals);vals=vals[order];U=U[:,order]
            low=vals[:self.v];pred=np.linalg.eigvalsh(E0*np.eye(self.v)+t*t*B2+t**3*B3)
            centered_low=low-low.mean();centered_pred=pred-pred.mean()
            # cube adjacency multiplicities 1,3,3,1.
            spread=float((low[-1]-low[0])/(2*self.d*t**3))
            gap=float(vals[self.v]-low[-1])
            weight=float(np.linalg.norm(P.T@U[:,:self.v])**2/self.v)
            rel=mx(centered_low-centered_pred)/(self.d*res['hop_coefficient']*t**3)
            assert rel<.15,(t,rel)
            data.append(dict(t=t,levels=low.tolist(),predicted=pred.tolist(),separation_gap=gap,
                             mean_bare_ground_band_weight=weight,hop_coefficient_from_spread=spread,
                             centered_relative_error=rel))
        return dict(d=self.d,K=self.K,e=self.e,J=self.J,vertices=self.v,links=self.l,plaquettes=len(self.faces),
                    cycle_states=self.n,symmetric_spatial_states=len(self.occ),dimension=H0.shape[0],
                    full_labelled_spatial_field_dim=self.v**3*self.n,neutral_gap=self.gap,resolvents=res,
                    second_order_matrix=B2.tolist(),third_order_matrix=B3.tolist(),levels=data)
    def run_two(self,ts):
        # Two copies of each of 3 identical fermionic orbital species. 4-site square.
        # Full ordered determinant per species with two particles. Fermionic trion exchange
        # signs preserved by actual CAR signs of each elementary hop.
        assert self.d==2
        pairs=list(it.combinations(range(self.v),2));states=list(it.product(pairs,repeat=3));si={x:i for i,x in enumerate(states)}
        blocks=[];rr=[];cc=[];vv=[];sign_counts=[0,0]
        P=np.zeros((len(states)*self.n,len(pairs)))
        for i,s in enumerate(states):
            x=sum((list(z) for z in s),[]);q=np.bincount(x,minlength=self.v);p=self.p[x].sum(axis=0)
            assert np.all((self.G@p+q)%3==0)
            blocks.append(self.gauge(p)-self.J*sum(int(a*(a-1)/2) for a in q)*sp.eye(self.n))
            if s[0]==s[1]==s[2]:
                P[i*self.n:(i+1)*self.n,pairs.index(s[0])]=self.g
            for l,(a,b) in enumerate(self.edges):
                for u,v,sgn in ((a,b,1),(b,a,-1)):
                    for c,pair in enumerate(s):
                        if u not in pair or v in pair:continue
                        sign=(-1)**sum(min(u,v)<x<max(u,v) for x in pair)
                        y=list(s);y[c]=tuple(sorted([x for x in pair if x!=u]+[v]));j=si[tuple(y)]
                        S=self.shift(sgn*self.delta[l]).tocoo();rr.extend(j*self.n+S.row);cc.extend(i*self.n+S.col)
                        vv.extend(-sign*S.data);sign_counts[(sign+1)//2]+=1
        H0=sp.block_diag(blocks,format='csr');V=sp.csr_matrix((vv,(rr,cc)),shape=H0.shape)
        assert (V-V.T).nnz==0
        E0=self.ev0-6*self.J;check(H0@P-E0*P)
        W=V@P;Rv=np.zeros_like(P)
        for i,s in enumerate(states):
            if s[0]==s[1]==s[2]:continue
            sl=slice(i*self.n,(i+1)*self.n)
            if np.max(abs(W[sl]))>1e-14:Rv[sl]=np.linalg.solve(H0[sl,sl].toarray()-E0*np.eye(self.n),W[sl])
        B2=-W.T@Rv;B3=Rv.T@(V@Rv)
        res=self.resolvents();alpha=res['a'];bcoef=res['hop_coefficient']
        adjpairs=[];trionH=np.zeros_like(B3)
        for i,pair in enumerate(pairs):
            adj=int(pair in self.edges);adjpairs.append(adj)
            correct=-2*self.d*3*alpha+adj*6*alpha
            assert abs(B2[i,i]-correct)<1e-8,(self.K,pair,B2[i,i],correct,adj)
            for a,b in self.edges:
                for u,v in ((a,b),(b,a)):
                    if u not in pair or v in pair:continue
                    sign=(-1)**sum(min(u,v)<x<max(u,v) for x in pair)
                    j=pairs.index(tuple(sorted([x for x in pair if x!=u]+[v])))
                    trionH[j,i]=-sign*bcoef
        check(B2-np.diag(np.diag(B2)))
        check(B3-trionH)
        data=[]
        for t in ts:
            H=(H0+t*V).toarray();ev,U=eigh(H,subset_by_index=(0,len(pairs)))
            low=ev[:len(pairs)];pred=np.linalg.eigvalsh(E0*np.eye(len(pairs))+t*t*B2+t**3*B3)
            rel=mx((low-low.mean())-(pred-pred.mean()))/(6*res['a']*t*t)
            assert rel<.15
            weight=float(np.linalg.norm(P.T@U[:,:len(pairs)])**2/len(pairs))
            data.append(dict(t=t,levels=low.tolist(),pred=pred.tolist(),relative_centered_error=rel,
                            gap_to_split_field_band=float(ev[len(pairs)]-low[-1]),bound_weight=weight))
        return dict(K=self.K,J=self.J,e=self.e,dimension=H0.shape[0],states=len(states),
                    negative_positive_hop_CAR_signs=sign_counts,bound_pair_labels=[list(x) for x in pairs],
                    adjacent_pair_indicator=adjpairs,second_order=B2.tolist(),third_order=B3.tolist(),
                    effective_repulsion=res['repulsion_coefficient'],effective_hop=res['hop_coefficient'],
                    spectra=data)
def affine_scattering():
    # Two 9-orbital affine carriers, actual N_A=N_B=3 space. One-constituent
    # virtual hopping goes to (2,4) or (4,2), with four-body repulsion W>J.
    pts=list(it.product(range(3),repeat=2));ix={x:i for i,x in enumerate(pts)}
    dirs=[x for x in pts if any(x) and next(z for z in x if z)!=2]
    triples=list(it.combinations(range(9),3));ti={x:i for i,x in enumerate(triples)}
    C=np.zeros((84,4))
    for j,d in enumerate(dirs):
        unused=set(pts)
        while unused:
            x=min(unused);line=[tuple((x[k]+r*d[k])%3 for k in range(2)) for r in range(3)]
            I=[ix[x] for x in line]
            s=(-1)**sum(a>b for a,b in it.combinations(I,2))
            C[ti[tuple(sorted(I))],j]=s/np.sqrt(3)
            unused.difference_update(line)
    P=np.kron(C,C)
    states=[tuple(I)+tuple(9+j for j in K) for I in triples for K in triples]
    rs={};rr=[];cc=[];vv=[]
    for col,st in enumerate(states):
        for i in range(9):
            for u,v in ((i,9+i),(9+i,i)):
                if u not in st or v in st:continue
                # CAR sign from ordered indices strictly between source and destination.
                sign=(-1)**sum(min(u,v)<q<max(u,v) for q in st)
                new=tuple(sorted([q for q in st if q!=u]+[v]))
                row=rs.setdefault(new,len(rs));rr.append(row);cc.append(col);vv.append(sign)
    T=sp.csr_matrix((vv,(rr,cc)),shape=(len(rs),len(states)))
    Fp=T.T@(T@P);H=P.T@Fp;L=Fp-P@H;G=L.T@L;ev=np.linalg.eigvalsh(G)
    check(H-4*np.eye(16))
    swap=np.zeros((16,16))
    for i in range(4):
        for j in range(4):swap[4*i+j,4*j+i]=1
    # Fit symmetry commutant where possible; no assertion of extra symmetry.
    fit=np.linalg.lstsq(np.array([np.eye(16).ravel(),swap.ravel()]).T,G.ravel(),rcond=None)[0]
    fitres=mx(G-fit[0]*np.eye(16)-fit[1]*swap)
    check(G-16*(np.eye(16)+swap))
    overlap=np.array([[len(set(I)&set(K)) for K in triples] for I in triples]).reshape(-1)
    O=P.T@(overlap[:,None]*P);OS=P.T@((overlap**2)[:,None]*P)
    check(O-np.eye(16));check(OS-np.diag([3 if i==j else 1 for i in range(4) for j in range(4)]))
    # Two distinct triples from same species pool can be disjoint. Finite
    # occupancy penalty W*C(n,4) with W>J makes bound 3+3 global minimum.
    profiles=[]
    for k in range(1,7):
        for ns in it.combinations_with_replacement(range(1,7),k):
            if sum(ns)!=6:continue
            a=-sum(math.comb(x,2) for x in ns);b=sum(math.comb(x,4) for x in ns)
            profiles.append((ns,a,b))
    # For every non-target occupancy E=-A J+B W > -6J iff W>J (max over profiles).
    threshold=max((-6-a)/b for ns,a,b in profiles if b>0)
    assert threshold==1 and all(a>-6 or ns==(3,3) for ns,a,b in profiles if b==0)
    return dict(physical_two_code_dimension=len(states),intermediate_size=len(rs),elementary_hop_entries=len(rr),
                projected_response=H.tolist(),leakage_gram=G.tolist(),leakage_singular_values=np.sqrt(np.maximum(ev,0)).tolist(),
                mean_square_leakage=float(np.trace(G)/16),swap_fit_coefficients=fit.tolist(),swap_fit_residual=fitres,
                overlap_variance_diag=(np.diag(OS)-1).tolist(),overcrowding_threshold_W_over_J=threshold,
                occupancy_profiles=[dict(occupancy=list(ns),J_coefficient=a,W_coefficient=b) for ns,a,b in profiles])

def collision_gate():
    # Exact full two-site dynamics by total site pseudospin. In S-sector
    # with m=0 the two-site CAR generators are J+,J- and H0 depends on m.
    # For S=0,1,2,3 all m=-S..S included. Physical gauge link E=m (mod3)
    # is fixed by Gauss, with no plaquette on this two-site control.
    from scipy.linalg import expm
    J=1.;W=4.;e=1.;delta=W-J+e/2
    def diagonal(m):
        a=3+m;b=3-m
        return -J*(math.comb(a,2)+math.comb(b,2))+W*(math.comb(a,4)+math.comb(b,4))+e*centered(m)**2/2+6*J
    check(diagonal(1)-delta)
    runs=[]
    for t in (.2,.1,.05,.025,.0125):
        tau=math.pi*delta/(6*t*t)
        a=[]
        for S in (0,1,2):
            ms=np.arange(-S,S+1)
            H=np.diag([diagonal(int(m)) for m in ms]).astype(complex)
            for i,m in enumerate(ms[:-1]):
                H[i,i+1]=H[i+1,i]=-t*math.sqrt(S*(S+1)-m*(m+1))
            a.append(expm(-1j*tau*H)[S,S])
        sym=2*a[0]/3+a[2]/3;antisym=a[1];target=np.exp(2j*np.pi/3)
        z=antisym/target
        # minimal squared state fidelity over any normalized logical input:
        # convex combination of symmetric and antisymmetric sector amplitudes.
        u=sym-z;w=float(np.clip(-np.real(z.conjugate()*u)/(abs(u)**2) if abs(u)>1e-15 else 0,0,1))
        worst=float(abs(z+w*u)**2)
        leak=1-min(abs(sym)**2,abs(antisym)**2)
        runs.append(dict(t=t,tau=tau,S0=[a[0].real,a[0].imag],S1=[a[1].real,a[1].imag],
                         S2=[a[2].real,a[2].imag],worst_fidelity=worst,
                         worst_code_leakage=float(leak),sym_residual=float(abs(sym-1)),
                         antisym_residual=float(abs(antisym-target))))
    assert runs[-1]['worst_fidelity']>.999
    # Exact elementary two-site arithmetic obstruction: S1 normalized eigenvalues
    # (3k+s)/3,(3l+s)/3, s=+/-1 for order-three phase; S2 trace integer N.
    # det S2 = 3*prodS1*(N-tr S1) = ((3k+s)(3l+s)(3N-3k-3l-2s))/9
    # numerator is ±1 mod3, so cannot be integer. Mod 3 exhaustive certificate.
    mods=[]
    for s in (-1,1):
        for k,l,N in it.product(range(3),repeat=3):
            num=(3*k+s)*(3*l+s)*(3*N-3*k-3*l-2*s)
            assert num%3!=0
            mods.append(num%3)
    return dict(J=J,W=W,e=e,delta4=delta,phase_target=2*math.pi/3,
                full_pseudospin_pulses=runs,determinant_residue_checks=len(mods),
                determinant_residues=sorted(set(mods)))

if __name__=='__main__':
    # Same three-dimensional cube, all 6 plaquettes; no magnetic cutoff.
    one=[Graph(3,1.,K,2.).run_one((.06,.12)) for K in (0.,.35,1.5)]
    two=[Graph(2,1.,K,2.).run_two((.04,.10)) for K in (0.,.35,1.5)]
    out=dict(cube=one,two_cluster_square=two,affine_collision=affine_scattering(),collision_pulse=collision_gate())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    for r in one:print('cube',r['K'],r['dimension'],r['resolvents'],r['levels'][-1],flush=True)
    for r in two:print('two',r['K'],r['dimension'],r['effective_repulsion'],r['effective_hop'],r['spectra'][-1],flush=True)
