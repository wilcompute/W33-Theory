"""Actual first-order light-carrier/quantum-link Gauss sector (env3 frozen).
Pure-heavy square ring is added only as a comparator; mixed third/fourth-order
processes with mobile light charges are NOT silently included or claimed absent.
"""
import itertools as it,json,math
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh,expm_multiply
from scipy.sparse.csgraph import connected_components

def setup(shape):
    coords=list(it.product(*(range(n)for n in shape)));N=len(coords);ix={v:i for i,v in enumerate(coords)}
    edges=[];edgeid={};start=0
    for u,p in enumerate(coords):
        for a in range(3):
            q=tuple(x+int(i==a)for i,x in enumerate(p))
            if q not in ix:continue
            k=len(edges);v=ix[q];edgeid[u,a]=k;edges.append((u,v))
            if (-1)**(sum(p[i]for i in range(3)if i!=a)+int(a==1))>0:start|=1<<k
    M=len(edges);inc=[[]for _ in coords]
    for k,(u,v) in enumerate(edges):inc[u].append((k,0));inc[v].append((k,1))
    b=np.array([sum(p)%2 for p in coords],int)
    refs=np.array([sum(((start>>k)&1)^fl for k,fl in l)for l in inc],int)
    # n_u=b_u + [outdegree(E) - outdegree(reference)].
    configs=[];occupations=[]
    def recurse(i,known,state,occ):
        if i==N:configs.append(state);occupations.append(occ);return
        fixed=sum(((state>>k)&1)^fl for k,fl in inc[i] if (known>>k)&1)
        unknown=[(k,fl)for k,fl in inc[i] if not((known>>k)&1)]
        mask=sum(1<<k for k,_ in unknown)
        for n in (0,1):
            need=int(refs[i]+n-b[i]-fixed)
            if need<0 or need>len(unknown):continue
            for subset in it.combinations(range(len(unknown)),need):
                yes=set(subset)
                new=state|sum(1<<k for j,(k,fl)in enumerate(unknown)if int(j in yes)^fl); kn=known|mask
                ok=True
                for k,_ in unknown:
                    u,v=edges[k];j=v if u==i else u
                    f=sum(((new>>k2)&1)^fl for k2,fl in inc[j]if(kn>>k2)&1)
                    nu=sum(not((kn>>k2)&1)for k2,_ in inc[j])
                    if f>refs[j]+1-b[j]or f+nu<refs[j]-b[j]:ok=False;break
                if ok:recurse(i+1,kn,new,occ|(n<<i))
    recurse(0,0,0,0)
    d=dict(zip(configs,occupations));assert len(d)==len(configs)
    configs=sorted(d);occs=np.array([d[s]for s in configs],dtype=object);indx={s:i for i,s in enumerate(configs)}
    assert start in indx
    assert all(int(n).bit_count()==sum(b) for n in occs)
    faces=[]
    for u,p in enumerate(coords):
        for a,bb in it.combinations(range(3),2):
            va=tuple(x+int(i==a)for i,x in enumerate(p));vb=tuple(x+int(i==bb)for i,x in enumerate(p))
            if (u,a)not in edgeid or (u,bb)not in edgeid or (ix[va],bb)not in edgeid or (ix[vb],a)not in edgeid:continue
            faces.append((edgeid[u,a],edgeid[ix[va],bb],edgeid[ix[vb],a],edgeid[u,bb]))
    rows=[];cols=[];data=[];pr=[];pc=[]
    for j,s in enumerate(configs):
        n=int(occs[j])
        # Exact Gauss-law physical CAR hopping. Raising E creates at u.
        for k,(u,v) in enumerate(edges):
            if (s>>k)&1:u,v=v,u
            if not((n>>v)&1)or((n>>u)&1):continue
            sign=(-1)**((n&((1<<v)-1)).bit_count());inter=n^(1<<v)
            sign*=(-1)**((inter&((1<<u)-1)).bit_count());fin=inter^(1<<u)
            ss=s^(1<<k);i=indx[ss];assert int(occs[i])==fin
            rows.append(i);cols.append(j);data.append(-sign)
        for face in faces:
            x=[(s>>k)&1 for k in face]
            if x in ([0,0,1,1],[1,1,0,0]):
                ss=s^sum(1<<k for k in face);i=indx[ss];assert int(occs[i])==n
                pr.append(i);pc.append(j)
    dim=len(configs)
    H=coo_matrix((data,(rows,cols)),shape=(dim,dim)).tocsr()
    P=coo_matrix((np.ones(len(pr)),(pr,pc)),shape=(dim,dim)).tocsr()
    assert (H-H.T).nnz==0 and (P-P.T).nnz==0
    # Static pi background free carrier comparator on the supplied graph.
    A=np.zeros((N,N))
    for u,v in edges:
        p=coords[u];q=coords[v];a=next(i for i in range(3)if p[i]!=q[i])
        sign=(-1)**sum(p[:a]);A[u,v]=A[v,u]=-sign
    static=float(np.linalg.eigvalsh(A)[:sum(b)].sum())
    comps,labels=connected_components(abs(H),directed=False)
    # A dynamical light carrier and curl both change under leading O(t).
    return H,P,configs,occs,indx[start],faces,static,dict(shape=shape,sites=N,links=M,states=dim,
          leading_hop_transitions=len(rows),ring_transitions=len(pr),kinetic_components=int(comps),
          largest_component=int(np.bincount(labels).max()),matter_particles=int(sum(b)),negative_CAR_fraction=float(sum(x<0 for x in data)/len(data)))

def run(shape):
    H,P,configs,occs,j0,faces,static,out=setup(shape)
    dim=H.shape[0]
    # Largest component may differ from physical reference; eigenvalues fullsector.
    rng=np.random.default_rng(128)
    v0=rng.normal(size=dim)
    r=[]
    for lam in (0,33/470596,.01):
        A=H+lam*P;vals,V=eigsh(A,k=min(4,dim-1),which='SA',v0=v0,tol=1e-10);idx=np.argsort(vals);vals=vals[idx];V=V[:,idx]
        e=vals[0];v=V[:,0];face=faces[len(faces)//2]
        curl=np.array([sum(sg*((s>>k)&1) for sg,k in zip((1,1,-1,-1),face))for s in configs],float)
        O=curl; b=(O-(v*v)@O)*v;variance=float(b@b);a=A@b-e*b
        freq=float((b@a)/variance)if variance>1e-12 else 0
        second=float((a@a)/variance) if variance>1e-12 else 0
        assert variance>=0 and freq>=-1e-8
        # Energy-weighted sum rule = 1/2 <[O,[H,O]]>.
        dbl=float(v@(2*O*(A@(O*v))-O**2*(A@v)-A@(O**2*v)))/2
        assert abs(dbl-b@a)<1e-8
        # Each physical hopping transition flips one gauge link. Thus the
        # gauge-electric curl f-sum for the leading kinetic is exactly
        # minus half the expectation of the four face bonds.
        co=H.tocoo();support=set(face);mask=np.array([(configs[i]^configs[j]).bit_length()-1 in support for i,j in zip(co.row,co.col)])
        face_hop=float(np.dot(co.data[mask]*v[co.row[mask]],v[co.col[mask]]))
        AH=H@v; fsum_H=float((O*v)@(H@(O*v))-(O**2*v)@AH)
        assert abs(fsum_H+face_hop/2)<1e-8
        init=np.eye(1,dim,j0).ravel();prob=[]
        for tau in (0.,.5,1.,2.):
            psi=expm_multiply(-1j*tau*A,init);w=abs(psi)**2
            assert abs(w.sum()-1)<1e-9
            # Coupled exchange: changes in native uniform charges and gauge spins.
            s0=configs[j0];n0=int(occs[j0]);fl=np.array([(s^s0).bit_count() for s in configs]);mt=np.array([(int(n)^n0).bit_count() for n in occs])
            prob.append(dict(tau=tau,expected_link_changes=float(w@fl),expected_matter_changes=float(w@mt)))
        r.append(dict(pure_heavy_ring_over_t=lam,ground=float(e),levels=vals.tolist(),curl_variance=variance,
               curl_mean_transition_frequency_over_t=freq,curl_rms_frequency_over_t=math.sqrt(max(0,second)),
               sum_rule_residual=abs(dbl-b@a),light_only_face_fsum=fsum_H,light_only_face_kinetic=face_hop,face_fsum_residual=abs(fsum_H+face_hop/2),reciprocal_time_controls=prob))
    out.update(static_free_pi_ground=static,results=r)
    return out

def main():
    out=dict(scope='exact projected leading O(t) light carrier/gauge model. Optional pure-heavy ring comparator does not include mixed O(t^3), O(t^4) terms.',controls=[run(shape)for shape in [(2,2,2),(3,2,2)]])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print('PASS',[(x['states'],x['leading_hop_transitions'],x['results'][0]['curl_mean_transition_frequency_over_t'])for x in out['controls']])
if __name__=='__main__':main()
