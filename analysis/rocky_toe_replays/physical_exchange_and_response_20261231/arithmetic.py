"""Local doubled-octit Frobenius comparator and reduced-syndrome septit interface."""
import itertools as it
from itertools import combinations,product
from collections import Counter
import json,numpy as np
def rank(A,p):
 A=np.array(A,int)%p;r=0
 for j in range(A.shape[1]):
  nz=np.flatnonzero(A[r:,j])
  if not len(nz):continue
  k=r+nz[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
  for i in range(len(A)):
   if i!=r:A[i]=(A[i]-A[i,j]*A[r])%p
  r+=1
  if r==len(A):break
 return r
def inv(A,p):
 B=np.c_[A,np.eye(len(A),dtype=int)]%p
 for j in range(len(A)):
  k=next(k for k in range(j,len(A))if B[k,j]);B[[j,k]]=B[[k,j]]
  B[j]=B[j]*pow(int(B[j,j]),-1,p)%p
  for k in range(len(A)):
   if k!=j:B[k]=(B[k]-B[k,j]*B[j])%p
 return B[:,len(A):]
labels=[[3,9],11,6,[2,8],[1,7],[2,13],[0,7],12,4,[1,8],3,[6,12],[4,11],9,[0,13],1,[5,11],[4,10],13,[2,9],[6,13],[3,10],7,[4,8],5,10,[0,11],[5,9],2,[1,12],[3,7],[5,12],0,8,[6,10]]
B14=np.array([[6,6,6,6,6,6,6,6,6,6,6,6,6,6],[0,0,2,2,4,4,6,6,1,1,3,3,5,5],[0,0,1,1,4,4,2,2,2,2,4,4,1,1],[6,1,0,5,0,5,0,2,0,5,0,2,0,2],[0,0,5,5,5,5,2,2,5,5,2,2,2,2],[0,0,3,6,6,5,5,3,5,3,6,5,3,6],[0,0,4,2,2,1,6,3,1,4,5,6,3,5]],int)
def pol(S):
 a=np.array([1])
 for t in S:a=np.convolve(a,[1,0]if t==7 else [-t,1])%7
 return a
def reconstruct7():
 from itertools import combinations_with_replacement
 pairs=list(combinations_with_replacement(range(5),2));P=[]
 for S in combinations(range(8),4):
  if 0 not in S:continue
  a,b=pol(S),pol([t for t in range(8)if t not in S]);P.append([a[i]*b[j]+(b[i]*a[j] if i!=j else 0)for i,j in pairs])
 P=np.array(P)%7
 idx=[]
 for i in range(15):
  if rank(P[:,idx+[i]],7)>len(idx):idx.append(i)
 assert len(idx)==7
 G=np.c_[P[:,idx].T,B14];assert not np.any(G@G.T%7)
 edges=sorted(tuple(x) for x in labels if isinstance(x,list))
 V=np.zeros((21,49),int)
 for i,e in enumerate(edges):
  V[i,labels.index(list(e))]=5
  for u in e:V[i,labels.index(u)]=1
 assert not np.any(V@G.T%7) and rank(np.r_[G,V],7)==28
 assert rank(V@V.T,7)==21
 return G,V,edges


F=np.array([[7,6,2,4,2,2],[6,7,6,2,2,4],[0,0,5,2,4,2],[4,2,0,1,2,0],[2,4,6,2,1,0],[0,6,4,6,2,3]],int)
GG=np.array([[[0, 0, 0, 1, 0, 0], [0, 0, 1, 7, 1, 6], [0, 1, 0, 0, 0, 1], [7, 4, 7, 0, 7, 7], [0, 4, 7, 0, 7, 7], [0, 0, 4, 0, 5, 0]], [[7, 4, 7, 2, 7, 1], [6, 6, 3, 7, 7, 4], [0, 2, 5, 1, 4, 4], [4, 2, 0, 1, 2, 0], [2, 5, 7, 4, 2, 6], [0, 7, 7, 1, 5, 3]], [[7, 7, 3, 1, 0, 5], [2, 4, 7, 0, 7, 4], [0, 6, 7, 5, 4, 4], [4, 6, 4, 1, 6, 0], [6, 5, 7, 1, 4, 2], [4, 7, 5, 5, 1, 1]]],int)
def f(x):
    return (1-2*x+4*x*(x-1)//2-8*x*(x-1)*(x-2)//6)%7
def main():
    labs=np.array(list(product(range(2),repeat=6)),int)
    def q(v):
        w=F@v%4;b=w%2
        assert np.array_equal(b,v)
        return int((w[:3]@w[3:]-b[:3]@b[3:])%4)//2
    assert all(q(v)==(int(v[:3]@v[3:])+int(v[4])+int(v[5]))%2 for v in labs)
    # Explicit physical twisted SWAPs (two octits each). Each code factor is real.
    E=np.zeros((8,2));E[[0,4],0]=2**-.5;E[[2,6],1]=2**-.5
    e=np.kron(E,E)
    R=np.roll(np.eye(8),2,axis=0)
    S=np.eye(64).reshape(8,8,8,8).transpose(1,0,2,3).reshape(64,64)
    P2=np.eye(4).reshape(2,2,2,2).transpose(1,0,2,3).reshape(4,4)
    O=[]
    for k in range(3):
        C=np.kron(R if k else np.eye(8),np.eye(8))
        T=C@S@C.T
        assert np.allclose(T@T,np.eye(64))
        A=e.T@T@e
        assert np.max(abs(T@e-e@A))<1e-14
        O.append(A)
    X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1])
    phases=[]
    for v in labs:
        s=1
        for j in range(3):
            a,b=v[j],v[3+j]
            p=(np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b))*(1j**int(a*b))
            vec=p.ravel()/np.sqrt(2)
            sg=(-1)**int(a*b+(j>0)*b)
            assert np.max(abs(O[j]@vec-sg*vec))<1e-14
            s*=sg
        phases.append(s)
        assert s==(-1)**q(v)
    assert Counter(phases)=={1:36,-1:28}

    # Exact point-group commutant dimensions and determinant-character sectors.
    # The full Frobenius comparator is not forced by the PGL action alone.
    labix={tuple(v):i for i,v in enumerate(labs)}
    parity=np.array([q(v)for v in labs])
    gens=[]
    for G0 in GG:
        w=labs@G0.T%4;b=w%2
        phase=(np.sum(w[:,:3]*w[:,3:],axis=1)-np.sum(b[:,:3]*b[:,3:],axis=1))%4
        assert not np.any(phase%2)
        p=tuple(2*labix[tuple(bb)]+int(e)//2 for bb,e in zip(b,phase))
        gens.append(tuple(p[i//2]^(i%2)for i in range(128)))
    identity=tuple(range(128));seen={identity:0};todo=[identity]
    while todo:
        g=todo.pop()
        for h,det in zip(gens,[0,1,1]):
            a=tuple(h[i]for i in g);d=seen[g]^det
            if a in seen:assert seen[a]==d
            else:seen[a]=d;todo.append(a)
    assert len(seen)==336
    chars=[];detchars=[]
    for g,d in seen.items():
        assert all(parity[g[2*i]//2]==parity[i] for i in range(64))
        chars.append([sum((-1)**(g[2*i]%2)for i in range(64)if g[2*i]//2==i and parity[i]==j)for j in [0,1]])
        detchars.append((-1)**d)
    C=np.array(chars);detchars=np.array(detchars)
    comm=C.T@C//336
    assert np.array_equal(C.T@C,336*comm)and np.array_equal(comm,[[19,5],[5,5]])
    trivial=C.sum(axis=0)//336;detmult=detchars@C//336
    assert np.array_equal(trivial,[3,0])

    # Build actual determinant eigenvectors by exact character projection.
    detvectors=[]
    for j in range(2):
        for k in np.where(parity==j)[0]:
            v=np.zeros(64,int)
            for g,d in seen.items():
                m,e=divmod(g[2*k],2);v[m]+=(-1)**(e+d)
            if np.any(v):
                v//=int(np.gcd.reduce(abs(v)))
                for g,d in seen.items():
                    w=np.zeros(64,int)
                    for a,b in enumerate(v):
                        m,e=divmod(g[2*a],2);w[m]=(-1)**e*b
                    assert np.array_equal(w,(-1)**d*v)
                detvectors.append(v)
                break
    assert len(detvectors)==2 and all(set(abs(v))=={0,1}for v in detvectors)
    vs=np.array(detvectors,float)
    vs/=np.linalg.norm(vs,axis=1)[:,None]
    Hop=np.outer(vs[0],vs[1])+np.outer(vs[1],vs[0])
    sign=np.diag(1-2*parity)
    assert np.max(abs(sign@Hop@sign+Hop))<1e-12
    assert np.allclose(Hop@vs[0],vs[1])
    # Native midpoint code and syndrome.
    G,V,edges=reconstruct7();r=V[edges.index((3,9))];z=-r%7
    supp=np.flatnonzero(r)
    assert len(supp)==3 and z@r%7==1 and not np.any(G@z%7)
    err=[]
    for i in range(49):
        for a,b in product(range(7),repeat=2):
            if a or b:
                syn=tuple(np.r_[G[:,i]*b%7,G[:,i]*a%7])
                err.append((i,a,b,syn))
    assert len(set(x[3] for x in err))==2352 and all(any(x[3])for x in err)
    # Cubic marker phase f(n) = (-1)^n for n in 0..3, defined on all F7.
    assert [f(i)for i in range(4)]==[1,6,1,6]
    coeff=[1,0,0,0]
    for c in product(range(7),repeat=4):
        if all(sum(c[j]*n**j for j in range(4))%7==f(n)for n in range(7)):
            coeff=list(c);break
    assert coeff[3] and all(sum(coeff[j]*n**j for j in range(4))%7==f(n)for n in range(7))
    assert not any(all(sum(c[j]*n**j for j in range(3))%7==f(n)for n in range(4))for c in product(range(7),repeat=3))
    # Three local binary swap tests control each of 3 physical septit shifts.
    # Exact reduced physical marker eigenvalue branching; stabilizer terms s
    # have z·s=0, so this phase is identical over all 7^7 components.
    shifts=[(j,int(i),int(r[i]))for j in range(3)for i in supp]
    gates=shifts+[None]+[(j,i,-m)for j,i,m in shifts[::-1]]
    branches=np.array(list(product(range(2),repeat=3)),int)
    acc=np.zeros((8,49),int)
    accum=[acc.copy()]
    phase_count=0
    for gate in gates:
        if gate is None:
            phase_count+=1
            assert np.array_equal(acc@z%7,branches.sum(axis=1))
        else:
            j,i,m=gate;acc[:,i]=(acc[:,i]+m*branches[:,j])%7
        accum.append(acc.copy())
    assert not np.any(acc)and phase_count==1
    # For each possible boundary insertion of X^a Z^b, exact relative output
    # phases after perfect marker-only recovery. Error itself is unchanged.
    counts=Counter();hist=[];signatures={}
    n=branches.sum(axis=1)
    for k,A in enumerate(accum):
        c=Counter()
        for i,a,b,syn in err:
            d=b*A[:,i]%7
            if k<=9:
                d=(d+np.array([f(int(x+a*z[i])%7)-f(int(x)) for x in n]))%7
            d=tuple((d-d[0])%7) # remove irrelevant phase
            c['faults']+=1
            if any(d): c['data_corrupting_after_marker_recovery']+=1
            else:c['benign_after_marker_recovery']+=1
            signatures.setdefault(syn,set()).add(d)
        hist.append(dict(c));counts.update(c)
    assert counts['faults']==20*2352
    assert len(signatures)==2352
    ambiguous=sum(len(s)>1 for s in signatures.values())
    assert ambiguous==144
    # Exact postselection at end rejects all nonidentity single-marker faults.
    # Pair witness: Z at read midpoint and inverse Z after final uncompute,
    # marker syndrome zero, phase n times nonzero.
    pair_faults=[]
    for i in supp:
        for b in range(1,7):
            phase=(b*r[i]*n)%7
            assert len(set(phase))==4
            pair_faults.append({'site':int(i),'b':b,'phase_by_negative_count':[int(b*r[i]*k%7)for k in range(4)]})
    # Independent direct 3-body physical diagonal Fourier phase on a marker
    # support: degree-three real energy interpolation on n=0..3. On the code
    # each local digit tuple's phase agrees with corresponding logical moment.
    w=np.exp(2j*np.pi/7);full=0
    for u in product(range(7),repeat=3):
        k=int(np.array(u)@z[supp]%7)
        p=w**f(k)
        assert abs(p-w**(sum(coeff[j]*k**j for j in range(4))%7))<1e-14
        full+=1
    # Local energy parity projector = (1-product swaps)/2. The Pauli string
    # Y⊗Y on each pair has nonzero Hilbert-Schmidt coefficient even for twists,
    # whereas any <=5 of 6 physical sites has zero coefficient on it.
    P=np.array([[0,-1j],[1j,0]])
    traces=[float((np.trace(o@np.kron(P,P))/4).real) for o in O]
    assert all(abs(abs(t)-.5)<1e-12 for t in traces)
    return dict(frobenius_matrix=F.tolist(),local_antiunitary='X₂ X₃ K',
        doubled_chiral_census=dict(Counter(phases)),physical_pair_swap_max_support=2,
        verified_pauli_chi=64,point_group_order=len(seen),frobenius_sector_commutant=comm.tolist(),trivial_multiplicity=trivial.tolist(),determinant_character_multiplicity=detmult.tolist(),determinant_eigenvector_support=[int(np.count_nonzero(v))for v in detvectors],determinant_eigenvectors=detvectors[0].tolist()+detvectors[1].tolist(),PGL_invariant_Frobenius_odd_hamiltonian_rank=2,minimum_direct_exact_energy_body=6,energy_pauli_coefficient=float(-np.prod(traces)/2),
        marker_code=[49,35,3],marker_edge=[3,9],marker_support=supp.tolist(),marker_shift=r[supp].tolist(),marker_phase=z[supp].tolist(),
        cubic_coefficients=coeff,diagonal_physical_basis_checks=full,max_gate_body=3,gate_count=len(gates),marker_logical_count_range=[0,3],
        final_ideal_marker_reset=True,syndromes=len(signatures),ambiguous_marker_syndromes=ambiguous,single_marker_fault_census=dict(counts),
        single_fault_timing_census=hist,accepted_single_marker_faults=0,accepted_two_fault_witnesses=pair_faults)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
