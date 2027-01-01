"""Compressed ideal-path tape, local erasure-transparent diamond control, causal depth bound."""
import itertools,json,math
from fractions import Fraction as F
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.linalg import expm,eigh
from scipy.sparse.linalg import expm_multiply

def ideals(pred):
    seen={0};edges=[];todo=[0]
    while todo:
        I=todo.pop()
        for k,p in enumerate(pred):
            if I>>k&1 or I&p!=p:continue
            J=I|1<<k;edges.append((I,J,k))
            if J not in seen:seen.add(J);todo.append(J)
    return sorted(seen,key=lambda z:(z.bit_count(),z)),edges

def lift(pred):
    s,_=ideals(pred)
    return [sum(1<<k for k,x in enumerate(s) if x!=I and x&I==x) for I in s]

def counts(pred):
    s,e=ideals(pred);ins={I:[] for I in s};out={I:[] for I in s}
    for I,J,k in e:ins[J].append(I);out[I].append(J)
    a={0:1};b={s[-1]:1}
    for I in s[1:]:a[I]=sum(a[J] for J in ins[I])
    for I in s[-2::-1]:b[I]=sum(b[J] for J in out[I])
    return s,e,a,b,ins,out

def compressed(pred,enumerate_paths=True):
    R=len(pred);s,e,a,b,ins,out=counts(pred);layers=[[I for I in s if I.bit_count()==r] for r in range(R+1)]
    sym={I:(I.bit_count(),layers[I.bit_count()].index(I)) for I in s}
    diamonds=[];table={};total_edges=0
    for P in s:
        if P.bit_count()>R-2:continue
        middle={}
        for Q in out[P]:
            for S in out[Q]:middle.setdefault(S,[]).append(Q)
        for S,qs in middle.items():
            assert len(qs) in (1,2)
            if len(qs)==2:
                Q,Q2=sorted(qs);k=P.bit_count()+1
                diamonds.append((k,sym[P][1],sym[Q][1],sym[Q2][1],sym[S][1]))
                total_edges+=a[P]*b[S]
                table[(k,sym[P][1],sym[Q][1],sym[S][1])]=sym[Q2][1]
                table[(k,sym[P][1],sym[Q2][1],sym[S][1])]=sym[Q][1]
    ranks=[len(z) for z in layers]
    # Exact physical storage in rank-specific qutrit blocks. Marker one qutrit per rank (none/cut/right-left).
    qdat=sum(math.ceil(math.log(d,3)-1e-12) if d>1 else 0 for d in ranks)
    qtoken=(R+1)*math.ceil(math.log(R+2,3)-1e-12)
    outdata=dict(events=R,histories=len(s),max_local_rank_alphabet=max(ranks),rank_widths=ranks,
                 compressed_data_qutrits=qdat,compressed_marker_qutrits=R+1,
                 total_compressed_qutrits=qdat+R+1,token_tape_qutrits=qtoken,
                 complete_extensions=str(a[s[-1]]),local_diamond_patterns=len(diamonds),
                 undirected_path_flip_edges=str(total_edges),full_tape_flip_edges=str(total_edges*R),
                 max_triple_alphabet_product=max(ranks[i-1]*ranks[i]*ranks[i+1] for i in range(1,R)))
    if not enumerate_paths:return outdata,diamonds,layers
    paths=[]
    def visit(seq):
        I=seq[-1]
        if I==s[-1]:
            paths.append(tuple(sym[J][1] for J in seq));return
        for J in out[I]:visit(seq+[J])
    visit([0]);assert len(paths)==a[s[-1]] and len(set(paths))==len(paths)
    ix={p:k for k,p in enumerate(paths)};checks=0;flip_edges=[]
    for k,p in enumerate(paths):
        actual=[layers[r][x] for r,x in enumerate(p)]
        token=[(actual[r]^actual[r+1]).bit_length()-1 for r in range(R)]
        assert len(set(token))==R
        for r in range(1,R):
            key=(r,p[r-1],p[r],p[r+1]);v=table.get(key)
            before=token[r-1];after=token[r]
            # Adjacent token swap allowed iff incomparable. Both forms tested.
            valid=not(pred[after]>>before&1 or pred[before]>>after&1)
            assert (v is not None)==valid
            checks+=1
            if v is not None:
                t=list(p);t[r]=v;l=ix[tuple(t)]
                if k<l:flip_edges.append((k,l,r))
    assert len(flip_edges)==total_edges
    outdata.update(enumerated_paths=len(paths),path_vs_token_checks=checks)
    if R>16:return outdata,diamonds,layers
    # Build actual compressed path H0 and marker V from local diamond patterns.
    N=len(paths)*(R+1);ii=[];jj=[];ww=[]
    for k,l,r in flip_edges:
        for cut in range(R+1):
            if cut==r:continue
            x=k*(R+1)+cut;y=l*(R+1)+cut
            ii.extend((x,y,x,y));jj.extend((x,y,y,x));ww.extend((1.,1.,-1.,-1.))
    H0=coo_matrix((ww,(ii,jj)),shape=(N,N)).tocsr()
    off=H0.copy();off.setdiag(0);off.eliminate_zeros()
    nc,labels=connected_components(off);assert nc==len(s)
    P=np.zeros((N,len(s)));G=np.zeros((N,R+1));ind={I:i for i,I in enumerate(s)}
    vi=[];vj=[];vw=[]
    for k,p in enumerate(paths):
        for r,x in enumerate(p):
            I=layers[r][x];j=k*(R+1)+r;P[j,ind[I]]=1/math.sqrt(a[I]*b[I]);G[j,r]=1/math.sqrt(len(paths))
            if r<R:vi.extend((j,j+1));vj.extend((j+1,j));vw.extend((math.sqrt((r+1)*(R-r))/R,)*2)
    V=coo_matrix((vw,(vi,vj)),shape=(N,N)).tocsr()
    target=np.zeros((len(s),len(s)))
    for I,J,k in e:
        r=I.bit_count();h=math.sqrt(float(F((r+1)*(R-r)*a[I]*b[J],b[I]*a[J])))/R
        target[ind[I],ind[J]]=target[ind[J],ind[I]]=h
    res=float(np.max(abs(P.T@(V@P)-target)))
    assert res<1e-11 and np.max(abs(H0@P))<1e-11
    T=math.pi*R/2;u=expm_multiply(-1j*T*(H0+V),G[:,0])
    tr=float(abs(np.vdot(G[:,-1],u)-(-1j)**R));assert tr<1e-9
    outdata.update(explicit_tape_dimension=N,projection_residual=res,full_transfer_residual=tr)
    return outdata,diamonds,layers

def exact_rank01(A):
    a=[[F(int(x)) for x in row] for row in A];n=len(a);m=len(a[0]);r=0
    for j in range(m):
        k=next((k for k in range(r,n) if a[k][j]),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r];p=a[r][j]
        for q in range(r+1,n):
            t=a[q][j]/p
            if t:a[q]=[u-t*v for u,v in zip(a[q],a[r])]
        r+=1
    return r

def mps(pred):
    R=len(pred);s,e,a,b,ins,out=counts(pred);Z=b[0];layers=[[I for I in s if I.bit_count()==r] for r in range(R+1)]
    # Reversible local counts via rank sweeps. Allocate worst-case bit width from R! only.
    bits=math.factorial(R).bit_length();mod=1<<bits;workspace={I:0 for I in s};workspace[s[-1]]=1
    additions=[]
    for r in range(R-1,-1,-1):
        for I in layers[r]:
            for J in out[I]:
                assert workspace[I]+workspace[J]<mod
                workspace[I]=(workspace[I]+workspace[J])%mod;additions.append((I,J))
    assert workspace==b
    # Reverse the same local additions, while preserving independent emitted path state.
    for I,J in reversed(additions):workspace[I]=(workspace[I]-workspace[J])%mod
    assert all(x==0 for I,x in workspace.items() if I!=s[-1]) and workspace[s[-1]]==1
    prob={0:1.};masserr=0.;schmidt=[]
    max_bond=0;max_entropy=0.
    for r in range(R):
        cur,nxt=layers[r:r+2]
        W=np.zeros((len(cur),len(nxt)))
        new={J:0. for J in nxt}
        for i,I in enumerate(cur):
            assert sum(b[J] for J in out[I])==b[I]
            for j,J in enumerate(nxt):
                if J in out[I]:
                    new[J]+=prob[I]*float(F(b[J],b[I]))
                    W[i,j]=math.sqrt(float(F(a[I]*b[J],Z)))
        prob=new
        masserr=max(masserr,max(abs(prob[J]-float(F(a[J]*b[J],Z))) for J in nxt))
        # Exact Schmidt because prefix states ending I and suffix states beginning J are mutually orthogonal.
        v=np.linalg.svd(W,compute_uv=False)**2
        assert abs(sum(v)-1)<1e-10
        entropy=float(-sum(x*math.log2(x) for x in v if x>1e-26))
        rank=exact_rank01(W!=0);assert rank==sum(x>1e-24 for x in v);max_bond=int(max(max_bond,rank));max_entropy=max(max_entropy,entropy)
        schmidt.append(dict(cut=r,schmidt_rank=int(rank),entropy_bits=entropy,probabilities=[float(x) for x in v]))
    assert masserr<1e-10
    return dict(events=R,histories=len(s),extensions=str(Z),max_mps_memory=max(map(len,layers)),
                max_observed_schmidt_rank=max_bond,max_entropy_bits=max_entropy,
                exact_adder_checks=2*len(additions),count_width_without_global_counts=bits,
                actual_required_width=Z.bit_length(),max_possible_count_workspace_bits=bits*len(s),
                actual_min_width_workspace_bits=Z.bit_length()*len(s),
                max_probability_residual=masserr,local_cut_spectra=schmidt)

def longest_chain(pred):
    h=[];paths=[]
    for i,p in enumerate(pred):
        choices=[j for j in range(i) if p>>j&1]
        if not choices:paths.append([i]);h.append(1)
        else:
            j=max(choices,key=lambda k:h[k]);paths.append(paths[j]+[i]);h.append(h[j]+1)
    return paths[int(np.argmax(h))]

def depth(pred):
    s,e,a,b,_,_=counts(pred);R=len(pred);D=len(s);C=longest_chain(pred);mask=sum(1<<k for k in C)
    ix={I:j for j,I in enumerate(s)};A=np.zeros((D,D))
    for I,J,k in e:
        r=I.bit_count();h=math.sqrt(float(F((r+1)*(R-r)*a[I]*b[J],b[I]*a[J])))
        A[ix[I],ix[J]]=A[ix[J],ix[I]]=h
    hmax=float(np.max(A));A/=hmax;rank=np.array([(I&mask).bit_count() for I in s])
    Q=A*(rank[np.newaxis,:]-rank[:,np.newaxis]);norm=float(np.linalg.norm(Q,2))
    assert norm<=2*math.cos(math.pi/(len(C)+2))+1e-10
    T=math.pi*hmax/2
    # Classical rank FI equals pure-state QFI; opposite-time counts alias exactly.
    g=1/hmax;QFI=4*R*g*g;var=float(np.dot(A[:,0],A[:,0])-A[0,0]**2)
    assert abs(4*var-QFI)<1e-10
    ferr=0.;overlaperr=0.;base=np.eye(D)[:,0]
    for x in (.17,.31,.5,.79):
        t=x*T;z=math.sin(g*t)**2
        p=np.array([math.comb(R,k)*z**k*(1-z)**(R-k) for k in range(R+1)])
        dp=2*g*math.sin(g*t)*math.cos(g*t)
        score=np.array([dp*(k/z-(R-k)/(1-z)) for k in range(R+1)])
        ferr=max(ferr,abs(float(np.dot(p,score**2))-QFI))
        fwd=expm_multiply(-1j*t*coo_matrix(A).tocsr(),base)
        rev=expm_multiply(1j*t*coo_matrix(A).tocsr(),base)
        overlaperr=max(overlaperr,abs(abs(np.vdot(fwd,rev))-abs(math.cos(2*g*t))**R))
        # same eigenvalue populations in every ideal, despite opposite current.
        overlaperr=max(overlaperr,float(np.max(abs(abs(fwd)**2-abs(rev)**2))))
    assert max(ferr,overlaperr)<1e-9
    # Direct rate bound and finite-time completion from exact corrected clock.
    p=expm_multiply(-1j*T*coo_matrix(A).tocsr(),np.eye(D)[:,0]);f=float(abs(p[-1])**2)
    assert abs(f-1)<1e-9 and T+1e-10>=len(C)*f/2
    return dict(events=R,histories=D,causal_chain_depth=len(C),chain=C,normalized_max_hop=1,
                commutator_norm=norm,refined_norm_bound=2*math.cos(math.pi/(len(C)+2)),universal_bound=len(C)/2,refined_time_bound=len(C)/(2*math.cos(math.pi/(len(C)+2))),actual_transfer_time=T,QFI=QFI,max_count_FI_error=ferr,opposite_time_alias_residual=overlaperr,single_shot_cramer_rao_sd=1/math.sqrt(QFI),
                actual_ratio_to_bound=2*T/len(C),completion_probability=f)

def encoding():
    E=np.zeros((27,3),complex)
    for j in range(3):
        for a in range(3):E[9*a+3*((a+j)%3)+(a+2*j)%3,j]=1/math.sqrt(3)
    return E

def decoder_perm(k):
    """Map pair of retained shares to (logical j, missing coordinate a+kj)."""
    p,q=[i for i in range(3) if i!=k];v=[]
    for j in range(3):
        for b in range(3):
            a=(b-k*j)%3;v.append(3*((a+p*j)%3)+(a+q*j)%3)
    return np.array(v) # output order indexes input

def apply_pair_unitary(v,U,missing):
    # 9 axes, each a physical qutrit; retained pairs decoded and logical axes contracted.
    kept=[3*g+i for g,k in enumerate(missing) for i in range(3) if i!=k]
    erased=[3*g+k for g,k in enumerate(missing)]
    perm=kept+erased;arr=np.transpose(v.reshape((3,)*9),perm).reshape(9,9,9,3,3,3)
    ds=[decoder_perm(k) for k in missing]
    for ax,d in enumerate(ds):arr=np.take(arr,d,axis=ax)
    arr=arr.reshape((3,)*9)
    axes=[0,2,4,1,3,5,6,7,8]
    arr=np.transpose(arr,axes).reshape(27,-1)
    arr=(U@arr).reshape((3,)*9)
    arr=np.transpose(arr,np.argsort(axes)).reshape(9,9,9,3,3,3)
    for ax,d in enumerate(ds):arr=np.take(arr,np.argsort(d),axis=ax)
    arr=np.transpose(arr.reshape((3,)*9),np.argsort(perm)).reshape(-1)
    return arr

def protected_diamond(diamonds,layers):
    # Select rank with largest number of diamond controls, all local symbols fit qutrit.
    counts_r={r:sum(d[0]==r for d in diamonds) for r in range(1,len(layers)-1)}
    r=max(counts_r,key=counts_r.get);H=np.zeros((27,27),complex)
    for k,a,b,c,d in diamonds:
        if k!=r:continue
        x=9*a+3*b+d;y=9*a+3*c+d
        H[x,x]+=1;H[y,y]+=1;H[x,y]-=1;H[y,x]-=1
    # Fully centered three-block component removes all identity factors.
    T=H.reshape((3,)*6)
    for k in range(3):
        tr=np.trace(T,axis1=k,axis2=k+3)
        # expand returned axes at original row/column positions
        shape=[3]*6;shape[k]=shape[k+3]=1
        idshape=[1]*6;idshape[k]=idshape[k+3]=3
        T=T-tr.reshape(shape)*np.eye(3).reshape(idshape)/3
    centered=float(np.linalg.norm(T));assert centered>1e-12
    E=encoding();EE=np.kron(np.kron(E,E),E)
    assert np.max(abs(EE.conj().T@EE-np.eye(27)))<1e-12
    # Verify full logical 27-column maps via random states plus complete basis for elementary support theorem.
    rng=np.random.default_rng(3301)
    timings=[.13,.37,.61];res=0.;allpair=[]
    for t in timings:
        U=expm(-1j*t*H);psi=rng.normal(size=27)+1j*rng.normal(size=27);psi/=np.linalg.norm(psi)
        v=EE@psi;ideal=EE@(U@psi)
        for k in itertools.product(range(3),repeat=3):
            out=apply_pair_unitary(v,U,k)
            a=float(np.linalg.norm(out-ideal));res=max(res,a)
            allpair.append(a)
    assert res<1e-11
    # Every physical one-share traceless operator projects to zero, for full single-block basis.
    one=0.
    for j in range(3):
        for a,b in itertools.product(range(3),repeat=2):
            M=np.zeros((3,3));M[a,b]=1
            A=np.kron(np.kron(M if j==0 else np.eye(3),M if j==1 else np.eye(3)),M if j==2 else np.eye(3))
            one=max(one,float(np.max(abs(E.T@A@E-(a==b)*np.eye(3)/3))))
    assert one<1e-12
    # Actual loss at intermediate arbitrary time on each block, environment retained only for purification.
    err=0.;checks=0
    for k in itertools.product(range(3),repeat=3):
        psi=rng.normal(size=27)+1j*rng.normal(size=27);psi/=np.linalg.norm(psi);v=EE@psi
        t=float(rng.uniform(0,.8));U1=expm(-1j*t*H);U2=expm(-1j*(.8-t)*H)
        pre=apply_pair_unitary(v,U1,(0,1,2))
        # k-th share per block now erased: lifted action never accesses missing axes.
        post=apply_pair_unitary(pre,U2,k)
        err=max(err,float(np.linalg.norm(post-EE@(expm(-.8j*H)@psi))));checks+=1
    assert err<1e-11
    psi=rng.normal(size=27)+1j*rng.normal(size=27);psi/=np.linalg.norm(psi);v=EE@psi
    target=EE@(H@psi);weighted_err=0.;weighted_support_checks=0
    # -1 denotes no erasure, 0..2 denotes located lost share. Occupancy only changes local support average.
    for flags in itertools.product([-1,0,1,2],repeat=3):
        combos=list(itertools.product(*[range(3) if k==-1 else [k] for k in flags]))
        out=sum(apply_pair_unitary(v,H,k) for k in combos)/len(combos)
        weighted_err=max(weighted_err,float(np.linalg.norm(out-target)));weighted_support_checks+=len(combos)
    assert weighted_err<1e-10
    return dict(diamond_rank=r,local_symbol_sizes=[len(layers[r-1]),len(layers[r]),len(layers[r+1])],
                nonzero_diamond_patterns=counts_r[r],logical_dimension=27,physical_dimension=3**9,
                triple_centered_norm=centered,six_share_direct_support_lower_bound=6,
                pair_choice_unitary_checks=len(allpair),max_unitary_residual=res,
                exact_one_share_detection_residual=one,arbitrary_time_three_flagged_loss_checks=checks,
                arbitrary_time_loss_purification_error=err,occupancy_patterns=64,occupancy_pair_lift_checks=weighted_support_checks,occupancy_weighted_generator_error=weighted_err)

def homogeneous_head():
    # Uniform nearest-neighbor continuous-time Hamiltonian on a periodic chain.
    # Center momentum at pi/2; remove known carrier/global phase.
    L=4096;k=2*np.pi*np.arange(L)/L
    kap=(k-np.pi/2+np.pi)%(2*np.pi)-np.pi
    out=[]
    for d in [1,32,128,512,1024]:
        for sigma in [0.,4.,8.,16.,32.]:
            w=np.exp(-2*sigma*sigma*kap*kap);w/=sum(w)
            z=np.exp(1j*d*(kap-np.sin(kap)))
            err=float(np.sqrt(np.dot(w,abs(z-1)**2)))
            bound=d/6*math.sqrt(float(np.dot(w,kap**6)))
            fid=float(abs(np.dot(w,z))**2)
            assert err<=bound+1e-12
            out.append(dict(sites=L,distance=d,position_width_parameter=sigma,time=d/2,
                            target_translation_fidelity=fid,norm_error=err,cubic_dispersion_bound=bound))
    return out

def main():
    rect=[sum(1<<k for k,(a,b) in enumerate(itertools.product(range(2),range(3))) if (a,b)!=(i,j) and a<=i and b<=j) for i,j in itertools.product(range(2),range(3))]
    seq=[rect]
    for k in range(4):seq.append(lift(seq[-1]))
    result=[];protection=[]
    for k,p in enumerate(seq):
        x,di,lay=compressed(p,k<4);result.append(x)
        if k in (2,3):protection.append(protected_diamond(di,lay))
    return dict(compression=result,MPS=[mps(p) for p in seq],protected=protection,causal_depth=[depth(p) for p in seq],homogeneous_head=homogeneous_head())
if __name__=='__main__':print(json.dumps(main(),indent=2))
