#!/usr/bin/env python3
"""Finite Gauss-preserving quantum-record oscillator and source spectral shift."""
import json,itertools,math
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigvalsh
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from collections import deque

def geometry(shape):
    coords=list(itertools.product(*(range(n) for n in shape)))
    lut={x:i for i,x in enumerate(coords)}
    edges=[]
    ple=[]
    for x in coords:
      for a in range(len(shape)):
        y=list(x);y[a]+=1
        if y[a]<shape[a]: edges.append((lut[x],lut[tuple(y)]))
    edge_index={e:i for i,e in enumerate(edges)}
    for x in coords:
      for a,b in itertools.combinations(range(len(shape)),2):
        if x[a]+1>=shape[a] or x[b]+1>=shape[b]: continue
        y=list(x);y[a]+=1;y=tuple(y)
        z=list(x);z[b]+=1;z=tuple(z)
        w=list(y);w[b]+=1;w=tuple(w)
        f=np.zeros(len(edges),dtype=int)
        for u,v,s in [(x,y,1),(y,w,1),(z,w,-1),(x,z,-1)]:
            f[edge_index[lut[u],lut[v]]]=s
        ple.append(f)
    B=np.zeros((len(coords),len(edges)),dtype=int)
    for j,(u,v) in enumerate(edges): B[u,j]=1;B[v,j]=-1
    # spanning tree by union-find
    par=list(range(len(coords)))
    def root(i):
      while par[i]!=i:i=par[i]
      return i
    tree=[];ch=[]
    for j,(u,v) in enumerate(edges):
      a,b=root(u),root(v)
      if a!=b:par[a]=b;tree.append(j)
      else:ch.append(j)
    T=B[1:,tree]; L=B@B.T; G=np.linalg.pinv(L)
    C=np.zeros((len(edges),len(ch)),dtype=int)
    C[ch,:]=np.eye(len(ch),dtype=int)
    C[tree,:]=np.rint(np.linalg.solve(T,-B[1:,ch])).astype(int)
    assert np.array_equal(B@C,np.zeros((len(coords),len(ch)),dtype=int))
    F=np.array(ple).T
    assert np.array_equal(F,C@F[ch,:])
    A=C.T@C; D=F[ch,:]@F[ch,:].T
    assert np.linalg.matrix_rank(D)==len(ch)
    q=np.zeros(len(coords),int);q[0]=1;q[-1]=-1
    e0=np.zeros(len(edges),int); e0[tree]=np.rint(np.linalg.solve(T,q[1:])).astype(int)
    assert np.array_equal(B@e0,q)
    return B,C,F[ch,:],A,D,G,q,e0

def exact_sector(shape,S,R,Q,U=1.,K=1.,nev=6):
    B,C,P,A,D,G,q,e0=geometry(shape)
    b=C.shape[1]; width=2*R+1; N=width**b
    # enumerate chord electric records; tree values recovered exactly
    idx=np.arange(N,dtype=np.int64); powers=width**np.arange(b,dtype=np.int64)
    n=(idx[:,None]//powers[None,:])%width-R
    E=n@C.T+Q*e0
    allowed=np.max(abs(E),axis=1)<=R
    idx=idx[allowed]; n=n[allowed]; E=E[allowed]
    assert np.all(E@B.T==Q*q)
    m=len(idx);lookup=np.full(N,-1,dtype=np.int32);lookup[idx]=np.arange(m)
    Pcount=P.shape[1]
    diag=U*np.sum(E.astype(float)**2,axis=1)/(2*S)+K*S*Pcount
    row=[];col=[]
    for p in P.T:
       nn=n+p
       keep=np.flatnonzero(np.max(abs(nn),axis=1)<=R)
       target_idx=idx[keep]+p@powers
       target=lookup[target_idx]
       good=target>=0
       row.extend(keep[good]);col.extend(target[good])
    H=sparse.diags(diag,format='csr')-K*S/2*(sparse.coo_matrix((np.ones(len(row)),(row,col)),shape=(m,m)).tocsr()+sparse.coo_matrix((np.ones(len(row)),(col,row)),shape=(m,m)).tocsr())
    if m<=nev+2: vals=eigvalsh(H.toarray())[:nev]
    else: vals=np.sort(eigsh(H,k=nev,which='SA',tol=5e-12,return_eigenvectors=False,v0=np.cos(np.arange(m)+.25)))
    resist=float(q@G@q)
    offset=U*Q*Q*resist/(2*S)
    omega=np.sqrt(np.linalg.eigvals(A@D).real*U*K)
    harm0=omega.sum()/2
    harmonic=sorted(harm0+sum(np.array(w)*omega) for w in itertools.product(range(nev),repeat=b))[:nev]
    eta=Q*np.linalg.solve(A,C.T@e0)
    return {'states':m,'forward_plaquette_moves':len(row),'source_Q':Q,'source_offset':offset,
            'resistance':resist,'twist':(eta-np.round(eta)).tolist(),'frequencies':omega.tolist(),
            'raw_low_spectrum':vals.tolist(),'transverse_low_spectrum':(vals-offset).tolist(),
            'harmonic_low_spectrum':harmonic}

def critical_group(n,edges):
    B=Matrix.zeros(n,len(edges));par=list(range(n))
    def root(i):
        while par[i]!=i:i=par[i]
        return i
    tree=[];ch=[]
    for j,(u,v) in enumerate(edges):
        B[u,j]=1;B[v,j]=-1
        a,b=root(u),root(v)
        if a!=b:par[a]=b;tree.append(j)
        else:ch.append(j)
    T=B[1:,tree]; C=Matrix.zeros(len(edges),len(ch)); Ct=T.inv()*(-B[1:,ch])
    for k,j in enumerate(tree): C[j,:]=Ct[k,:]
    for k,j in enumerate(ch): C[j,k]=1
    assert B*C==Matrix.zeros(n,len(ch))
    assert abs(T.det())==1
    A=C.T*C;L=B*B.T;d=int(A.det());assert d==L[1:,1:].det()
    J=A.adjugate()*C.T
    generators=[]
    for v in range(1,n):
        q=Matrix.zeros(n,1);q[v]=1;q[0]=-1
        e=Matrix.zeros(len(edges),1);t=T.inv()*q[1:,:]
        for i,j in enumerate(tree): e[j]=t[i]
        assert B*e==q
        generators.append(tuple(int(x)%d for x in J*e))
    assert J*B.T==Matrix.zeros(len(ch),n)
    # Graph principal charges Lz map to zero since their integer gradient has twist zero.
    # Enumerate generated residue classes independently of the Smith form.
    zero=(0,)*len(ch);seen={zero};queue=deque([zero])
    while queue:
        x=queue.popleft()
        for g in generators:
            y=tuple((a+b)%d for a,b in zip(x,g))
            if y not in seen:seen.add(y);queue.append(y)
    assert len(seen)==d
    smith=smith_normal_form(L[1:,1:],domain=ZZ)
    smith2=smith_normal_form(A,domain=ZZ)
    invariants=lambda D:[abs(int(D[i,i])) for i in range(D.rows) if abs(int(D[i,i]))>1]
    assert invariants(smith)==invariants(smith2)
    # Cyclic order of every point-source contrast
    orders={}
    pair_orders=[]
    gg=[zero]+generators
    for i,j in itertools.combinations(range(n),2):
        x,y=gg[i],gg[j]
        v=tuple((a-b)%d for a,b in zip(x,y))
        order=math.lcm(*(d//math.gcd(d,k) for k in v))
        orders[str(order)]=orders.get(str(order),0)+1
        pair_orders.append((i,j,order))
    return {'vertices':n,'edges':len(edges),'cycle_rank':len(ch),'tree_count':d,
            'smith_invariants':invariants(smith),'enumerated_twist_classes':len(seen),
            'point_pair_twist_order_histogram':orders,'point_pair_twist_orders':pair_orders}

def grid_edges(shape):
    cs=list(itertools.product(*(range(n) for n in shape)));lut={x:i for i,x in enumerate(cs)}
    out=[]
    for x in cs:
      for a in range(len(shape)):
        y=list(x);y[a]+=1
        if y[a]<shape[a]:out.append((lut[x],lut[tuple(y)]))
    return len(cs),out

def critical_census():
    out={}
    for name,shape in [('square',(2,2)),('ladder',(2,3)),('cube',(2,2,2))]:
        out[name]=critical_group(*grid_edges(shape))
    out['tetrahedron']=critical_group(4,list(itertools.combinations(range(4),2)))
    # Native Heawood graph: Fano point/plane incidence via nonzero bit masks.
    edges=[(i-1,j+6) for i in range(1,8) for j in range(1,8) if (i&j).bit_count()%2==0]
    out['heawood']=critical_group(14,edges)
    assert all(order==(7 if (i<7)==(j<7) else 21) for i,j,order in out['heawood']['point_pair_twist_orders'])
    out['heawood']['same_fano_side_order']=7
    out['heawood']['opposite_fano_side_order']=21
    return out

def main():
  out=[]
  # Strong-coupling/weak-coupling crossover; odd integer Q controls nontrivial twist.
  for shape, scales in [((2,2),[.25,.5,1,2,4,8,16,32,64]),((2,3),[.5,1,2,4,8,16,32,64]),((2,2,2),[.5,1,2,4])]:
    for S in scales:
      # nearest odd integer to sqrt(S) so the square twist stays nontrivial
      Q=max(1,2*round((math.sqrt(S)-1)/2)+1)
      R=max(4,math.ceil((4 if len(shape)==3 else 9)*math.sqrt(S))+Q)
      if len(shape)==3: # cube dimension 5: manageable finite cutoff
         R=max(3,math.ceil(2.6*math.sqrt(S))+Q)
      a=exact_sector(shape,S,R,0);b=exact_sector(shape,S,R,Q)
      d=np.array(b['transverse_low_spectrum'])-np.array(a['transverse_low_spectrum'])
      h=np.array(a['harmonic_low_spectrum']); v=np.array(a['transverse_low_spectrum'])
      assert abs(a['resistance']-b['resistance'])<1e-12
      result={'shape':shape,'S':S,'R':R,'neutral':a,'charged':b,
              'transverse_shift_residual':float(max(abs(d))),
              'ground_shift_residual':float(abs(d[0])),
              'neutral_harmonic_residual':float(max(abs(h-v)))}
      out.append(result)
  print(json.dumps({'critical_group_census':critical_census(),'cases':out,'gauss_states_total':sum(x[s]['states'] for x in out for s in ['neutral','charged']),
     'plaquette_moves_total':sum(x[s]['forward_plaquette_moves'] for x in out for s in ['neutral','charged'])},indent=2))
if __name__=='__main__':main()
