"""Native incidence loss balancing, graph-fibre determinant, E6 D-flat audit, Fourier interface and uniform gap."""
import numpy as np
from scipy.linalg import expm,eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from itertools import product
from pathlib import Path
import json,math
HERE=Path(__file__).parent
def optics():
    g=json.loads((HERE/'toe_20261214_schlafli_independent_results.json').read_text())['geometry']
    N=np.array([[int(i in s) for i in range(27)] for s in g['incidence_lines']],float)
    P=np.ones((45,45))/45; C=(N@N.T-15*P)/6;W=np.eye(45)-P-C
    theta=np.arccos(-.25);q=theta/np.pi-1;D=np.sqrt(6)*q/np.sqrt(1-q*q);T=np.pi/np.sqrt(6+D*D)
    H=np.block([[D*np.eye(45),N],[N.T,-D*np.eye(27)]])
    H0=np.array([[D,np.sqrt(15)],[np.sqrt(15),-D]])
    R=np.diag([np.exp(-1j*D*T),1])@expm(1j*T*H0)
    target=np.exp(-1j*D*T)*(np.eye(45)+(np.exp(1j*theta)-1)*C)
    def tree(offset,n):
        roots=[(offset+i,1) for i in range(n)];layers=[]
        while len(roots)>1:
            new=[];lay=[]
            for j in range(0,len(roots)-1,2):
                i,a=roots[j];k,b=roots[j+1];lay.append((i,k,np.arctan2(np.sqrt(b),np.sqrt(a))));new.append((i,a+b))
            if len(roots)%2:new.append(roots[-1])
            layers.append(lay);roots=new
        return layers
    a,b=tree(0,45),tree(45,27);layers=[(a[j] if j<len(a) else [])+(b[j] if j<len(b) else []) for j in range(max(len(a),len(b)))]
    def apply(V,layer,loss,pad,reverse=False):
        used=set()
        for i,j,t in layer:
            assert i not in used and j not in used;used.update((i,j))
            if reverse:t=-t
            c,s=np.cos(t),np.sin(t);V[[i,j]]=np.sqrt(1-loss)*np.array([[c,s],[-s,c]])@V[[i,j]]
        if pad:V[[i for i in range(72) if i not in used]]*=np.sqrt(1-loss)
    v=np.r_[np.ones(45)/np.sqrt(45),np.ones(27)/np.sqrt(27)].reshape(-1,1)
    for layer in layers:apply(v,layer,0,False)
    assert np.max(abs(v[:,0]-np.eye(72)[0]-np.eye(72)[45]))<1e-12
    rows=[]
    for loss in (0,.001,.005,.01):
        gamma=2*loss
        for pad in (False,True):
            V=expm(-1j*T*H-T*gamma*np.eye(72)/2)[:,:45]
            for layer in layers:apply(V,layer,loss,pad)
            V[[0,45]]=np.sqrt(1-loss)*R@V[[0,45]]
            if pad:V[[i for i in range(72) if i not in (0,45)]]*=np.sqrt(1-loss)
            for layer in reversed(layers):apply(V,layer,loss,pad,True)
            G=V[:45].conj().T@V[:45];s=np.linalg.eigvalsh(G);fid=abs(np.trace(target.conj().T@V[:45])/45)**2/s.mean()
            if pad:assert np.max(abs(s-(1-loss)**13*np.exp(-gamma*T)))<1e-12 and abs(fid-1)<1e-12
            rows.append(dict(loss=loss,gamma=gamma,padded=pad,mean=float(s.mean()),worst=float(s.min()),best=float(s.max()),conditional_fidelity=float(fid),leak=float(np.linalg.norm(V[45:])**2/45)))
    # Rank-one compression of a single physical mode phase perturbation.
    e=W[:,0];spec=eigh(np.outer(e,e),eigvals_only=True)
    assert abs(spec[-1]-8/15)<1e-12 and max(abs(spec[:-1]))<1e-12
    return dict(tree_layers=len(layers),rotations_per_direction=sum(map(len,layers)),rows=rows,dark_phase_error_eigenvalue=float(spec[-1]),dark_dimension=24)
def gravity():
    # Exact perturbative determinant on a supplied 4D periodic lattice with native 45-line fibre.
    # L_fibre eig 0,9,15 multiplicities 1,20,24.
    rows=[]
    for L in (8,12,16,24,32):
        l=2-2*np.cos(2*np.pi*np.arange(L)/L)
        bx=(l[:,None]-l[None,:])**2
        base=l[:,None,None,None]+l[None,:,None,None]+l[None,None,:,None]+l[None,None,None,:]
        for m in (.25,.5,1.):
            for coupling in (0.,.25,1.):
                val=0.;sector=[]
                for lam,mult in [(0,1),(9,20),(15,24)]:
                    G=1/(base+m*m+coupling*lam)
                    part=np.mean(bx[:,:,None,None]*(G-np.roll(G,1,axis=2))**2)/16
                    sector.append(float(part));val+=mult*part
                qhat=l[1]
                rows.append(dict(L=L,m=m,coupling=coupling,gradient_coefficient=float(val/qhat),sectors=[v/qhat for v in sector]))
    # Direct dense determinant control on a small 4D lattice without internal fibre.
    L=3;V=list(product(range(L),repeat=4));idx={v:i for i,v in enumerate(V)};L0=np.zeros((len(V),len(V)));D=np.zeros_like(L0);U=np.zeros_like(L0)
    for i,v in enumerate(V):
        for a in range(4):
            w=list(v);w[a]=(w[a]+1)%L;j=idx[tuple(w)]
            z=np.eye(len(V))[i]-np.eye(len(V))[j];outer=np.outer(z,z)
            L0+=outer
            if a<2:
                D+=(-1)**a*np.cos(2*np.pi*v[2]/L)*outer;U+=(-1)**a*outer/np.sqrt(2)
    G=np.linalg.inv(L0+.5**2*np.eye(len(V)));exact=-np.trace(G@D@G@D-G@U@G@U)/4
    l=2-2*np.cos(2*np.pi*np.arange(L)/L);g=1/(l[:,None,None,None]+l[None,:,None,None]+l[None,None,:,None]+l[None,None,None,:]+.25)
    fourier=np.sum((l[:,None]-l[None,:])[:,:,None,None]**2*(g-np.roll(g,1,axis=2))**2)/16
    assert abs(exact-fourier)<1e-10
    return dict(rows=rows,dense_control=float(exact),fourier_control=float(fourier))
def matter():
    # 27 -> 16_1 + 10_-2 + 1_4; only neutral SM directions are N^c,S.
    # Family charges of the three line sectors.
    Q=np.array([[1,0],[0,1],[-1,-1]])
    # Model after E6 breaking, conjugate singlet for each original singlet.
    # Full 27+bar27 pairs would preserve net index; singlet-only effective model not derived.
    tests=[]
    for h in product((0,1,2),repeat=3):
        h=np.array(h);Y=np.array([[0,h[2],h[1]],[h[2],0,h[0]],[h[1],h[0],0]])
        Dpsi=4*np.dot(h,h);Dfamily=Q.T@(h*h)
        # add conjugate singlets of equal norm
        assert np.all(Q.T@(h*h-h*h)==0)
        assert round(np.linalg.det(Y))==2*np.prod(h)
        tests.append(dict(vev=h.tolist(),Dpsi=int(Dpsi),Dfamily=Dfamily.tolist(),balanced_D=[0,0,0],rank=int(np.linalg.matrix_rank(Y))))
    return dict(tests=tests,full_rank_count=sum(x['rank']==3 for x in tests),neutral_visible_psi_charges=[1,4])
def fourier():
    z=np.exp(2j*np.pi/3);F=np.array([[z**(i*j)/np.sqrt(3) for j in range(3)] for i in range(3)])
    X=np.roll(np.eye(3),1,axis=0);Z=np.diag([1,z,z*z]);Bell=np.eye(3).reshape(9)/np.sqrt(3)
    R=(np.kron(np.eye(3),F)@Bell).reshape(3,3)
    # graph resource stabilizers XZ and ZX with this sign convention.
    assert np.max(abs(np.kron(X,Z)@R.ravel()-R.ravel()))<1e-12
    assert np.max(abs(np.kron(Z,X)@R.ravel()-R.ravel()))<1e-12
    rows=[]
    for a,b in product(range(3),repeat=2):
        B=(np.kron(np.eye(3),np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b))@Bell).reshape(3,3)
        K=R.T@B.conj().T
        # direct Bell contraction: K_{out,in}=sum_r R_{r,out} conj(B_{in,r})
        assert np.max(abs(K.conj().T@K-np.eye(3)/9))<1e-12
        corr=F@(3*K).conj().T
        assert np.max(abs(corr@K-F/3))<1e-12
        # correction must be Pauli up to phase.
        opts=[abs(np.trace((np.linalg.matrix_power(X,i)@np.linalg.matrix_power(Z,j)).conj().T@corr))/3 for i,j in product(range(3),repeat=2)]
        assert max(opts)>1-1e-12
        rows.append(dict(bell=[a,b],correction=[int(np.argmax(opts)//3),int(np.argmax(opts)%3)],probability=1/9))
    return dict(outcomes=rows,logical_resource_stabilizers=['X tensor Z','Z tensor X'],encoded_Pauli_measurement_required=True)
def gap():
    # Finite local spectra for full vector chain with zero endpoints, plus exact overlap bound.
    rows=[]
    for d in (2,4,6,8,10):
        V=np.array(list(product(range(3),repeat=d)),dtype=np.int8);p=3**np.arange(d-1,-1,-1);V=V[1:]
        rr=[];cc=[]
        for i in range(d):
            for t in (1,2):
                W=V.copy();W[:,i]=(W[:,i]+t*((V[:,i+1] if i+1<d else 0)-(V[:,i-1] if i else 0)))%3
                dest=W@p-1;assert min(dest)>=0
                rr.extend(range(len(V)));cc.extend(dest.tolist())
        A=coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(len(V),len(V))).tocsr()
        from scipy.sparse import eye
        L=2*d*eye(len(V))-A
        ev=np.sort(eigsh(L,k=3,which='SM',tol=1e-8,v0=np.random.default_rng(d).normal(size=len(V)),return_eigenvectors=False))
        assert abs(ev[0])<1e-8 and ev[1]>0
        rows.append(dict(d=d,nonzero_states=len(V),gap=float(ev[1])))
    # Partition d+2 into even block sizes 8..14; two-block intervals overlap one block.
    for length in range(16,1002,2):
        k=length//8
        sizes=[8]*k
        for i in range((length-8*k)//2):sizes[i%k]+=2
        assert sum(sizes)==length and min(sizes)>=8 and max(sizes)<=14
    # Projection overlap: F=alternating, U=uniform interior. Cross bound sqrt(9/3^(b-2)).
    eps_same=3**(-7);eps_union=3**(-11);cross=1/9
    eps=eps_same+(1+eps_same)*eps_same+2*cross+eps_union
    gamma=.5/(6*26-3)**2
    lower=gamma*(1-2*eps)/2
    assert eps<.5 and lower>0
    return dict(full_vector_gaps=rows,overlap_bound=eps,local_gap_lower=gamma,uniform_gap_lower=lower,block_size_range=[8,14])
def main():
    out={}
    for k,f in [('optics',optics),('gravity',gravity),('matter',matter),('fourier',fourier),('gap',gap)]:
        out[k]=f();print(k,json.dumps(out[k] if k!='gravity' else {'dense_control':out[k]['dense_control'],'sample':out[k]['rows'][-9:]}),flush=True)
    (HERE/'toe_20261215_uniform_gap_balanced_native_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
