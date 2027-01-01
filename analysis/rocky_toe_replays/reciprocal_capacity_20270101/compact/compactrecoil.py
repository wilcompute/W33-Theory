#!/usr/bin/env python3
"""Compact correction-force sum rule, integral rounding, Jacobian lower bound."""
import itertools,math,json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from scipy.optimize import linprog
from fractions import Fraction

def grid(shape):
    coords=list(itertools.product(*(range(a) for a in shape))); lut={x:i for i,x in enumerate(coords)}
    edges=[]
    for x in coords:
      for a in range(len(shape)):
        y=list(x);y[a]+=1
        if y[a]<shape[a]:edges.append((lut[x],lut[tuple(y)]))
    lut_e={e:i for i,e in enumerate(edges)}
    F=[]
    for x in coords:
      for a,b in itertools.combinations(range(len(shape)),2):
        if x[a]+1>=shape[a] or x[b]+1>=shape[b]:continue
        y=list(x);y[a]+=1;y=tuple(y); z=list(x);z[b]+=1;z=tuple(z); w=list(y);w[b]+=1;w=tuple(w)
        f=np.zeros(len(edges),int)
        for u,v,s in [(x,y,1),(y,w,1),(z,w,-1),(x,z,-1)]: f[lut_e[lut[u],lut[v]]]=s
        F.append(f)
    F=np.array(F).T
    B=np.zeros((len(coords),len(edges)),int); par=list(range(len(coords))); tree=[];ch=[]
    def root(x):
      while par[x]!=x:x=par[x]
      return x
    for j,(u,v) in enumerate(edges):
      B[u,j]=1;B[v,j]=-1
      a,b=root(u),root(v)
      if a!=b:tree.append(j);par[a]=b
      else:ch.append(j)
    C=np.zeros((len(edges),len(ch)),int);C[ch,:]=np.eye(len(ch),dtype=int);C[tree,:]=np.rint(np.linalg.solve(B[1:,tree],-B[1:,ch])).astype(int)
    assert not np.any(B@C) and np.array_equal(F,C@F[ch,:])
    P=F[ch,:]; G=np.linalg.pinv(B@B.T); PT=np.eye(len(edges))-B.T@G@B
    d,W=np.linalg.eigh(F@F.T); good=d>1e-9
    assert max(abs((W[:,good]@W[:,good].T-PT).ravel()))<1e-10
    invroot=(W[:,good]/np.sqrt(d[good]))@W[:,good].T
    return B,F,C,P,G,PT,invroot,tree,ch,edges,np.sqrt(d[good])

def sector(B,C,P,tree,ch,S,R,Q,v,U,K):
    b=C.shape[1]; width=2*R+1;N=width**b;idx=np.arange(N,dtype=np.int64);powers=width**np.arange(b,dtype=np.int64)
    n=idx[:,None]//powers[None,:]%width-R
    q=np.zeros(B.shape[0],int);q[0]+=Q;q[v]-=Q
    e0=np.zeros(B.shape[1],int);e0[tree]=np.rint(np.linalg.solve(B[1:,tree],q[1:])).astype(int)
    E=n@C.T+e0;keep=np.max(abs(E),axis=1)<=R;idx=idx[keep];n=n[keep];E=E[keep]
    assert np.all(E@B.T==q)
    m=len(idx);lookup=np.full(N,-1,np.int32);lookup[idx]=np.arange(m)
    rr=[];cc=[]
    for p in P.T:
      good=np.max(abs(n+p),axis=1)<=R;ids=np.flatnonzero(good);dst=lookup[idx[ids]+p@powers];good=dst>=0
      rr.extend(ids[good]);cc.extend(dst[good])
    M=sparse.coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(m,m)).tocsr()
    H=sparse.diags(U*np.sum(E.astype(float)**2,axis=1)/(2*S)+K*S*P.shape[1])-(K*S/2)*(M+M.T)
    vals,vec=eigsh(H,k=2,which='SA',tol=1e-12,v0=np.ones(m))
    vec0=vec[:,0];vec0*=np.sign(vec0[np.argmax(abs(vec0))])
    return dict(idx=idx,n=n,E=E,lookup=lookup,powers=powers,H=H,evals=vals,ground=vec0,plaquette=len(rr),v=v,q=q)

def transfer(src,dst,J,R,ch):
    n2=src['n']+J[ch];ids=np.flatnonzero(np.max(abs(n2),axis=1)<=R)
    target=dst['lookup'][src['idx'][ids]+J[ch]@src['powers']]
    good=target>=0;ids=ids[good];target=target[good]
    assert np.all(src['E'][ids]+J==dst['E'][target])
    phi=np.zeros(len(dst['idx']));phi[target]=src['ground'][ids]
    return ids,target,phi

def recoil_case(shape,S,Q,R,U=1.0,K=1.0):
    B,F,C,P,G,PT,Z,tree,ch,edges,freq=grid(shape); n,m=B.shape
    ss=[sector(B,C,P,tree,ch,S,R,Q,v,U,K) for v in range(n)]
    e0=ss[0]['evals'][0];g=U*Q*Q/S
    eL=[B.T@G@s['q'] for s in ss]
    eps=[float(s['evals'][0]-e0-U/(2*S)*p@p) for s,p in zip(ss,eL)]
    mu=[abs(s['ground'])**2@s['E']-p for s,p in zip(ss,eL)]
    result=[];max_gauss=0
    for v in range(n):
        max_gauss=max(max_gauss,float(max(abs(B@mu[v]))))
    for l,(i,j) in enumerate(edges):
      for v,w,sgn in [(i,j,1),(j,i,-1)]:
        J=np.zeros(m,int);J[l]=sgn*Q
        _,_,phi=transfer(ss[v],ss[w],J,R,ch)
        norm=float(phi@phi);assert norm>0
        rec=float(phi@(ss[w]['H']@phi)/norm-ss[w]['evals'][0])
        treeval=g*PT[l,l]/2
        identity=treeval+sgn*U*Q/S*mu[v][l]+eps[v]-eps[w]
        result.append(dict(v=v,w=w,edge=l,sgn=sgn,recoil=rec,tree_recoil=treeval,mean_correction=sgn*U*Q/S*mu[v][l],
              vacuum_correction=eps[v]-eps[w],identity=identity,finite_cutoff_error=rec-identity,retained_probability=norm))
    b=m-n+1;avg=float(np.mean([x['recoil'] for x in result]));theory=g*b/(2*m)
    star=np.array([sum(x['recoil']-x['tree_recoil'] for x in result if x['v']==v) for v in range(n)])
    rec_eps=G@star;rec_eps-=rec_eps[0]
    star_error=float(max(abs(rec_eps-np.array(eps))))
    local_sum=[]
    for v in range(n):
        p=[x for x in result if x['v']==v]
        local_sum.append(float(sum(x['mean_correction'] for x in p)))
    assert max(abs(np.array(local_sum)))<1e-9
    assert abs(np.mean([x['identity'] for x in result])-theory)<1e-10
    return dict(shape=shape,S=S,Q=Q,R=R,U=U,K=K,states=sum(len(s['ground']) for s in ss),
         averaged_recoil=avg,exact_infinite_sum_rule=theory,avg_cutoff_error=avg-theory,
         max_cutoff_error=max(abs(x['finite_cutoff_error']) for x in result),
         max_individual_departure=max(abs(x['recoil']-x['tree_recoil']) for x in result),
         min_retained_probability=min(x['retained_probability'] for x in result),
         max_divergence_residual=max_gauss,local_mean_correction_sums=local_sum,
         charge_excess_min=min(eps),charge_excess_max=max(eps),star_reconstructed_epsilon=rec_eps.tolist(),
         direct_epsilon=eps,star_reconstruction_error=star_error,
         moment_norm_max=max(float(np.linalg.norm(x)) for x in mu),
         universal_excess_bound=U*m/(8*S),
         universal_recoil_bound=U*abs(Q)*math.sqrt(m)/(2*S)+U*m/(8*S),
         directed_hops=result)

def massive_cycle(L,a):
    # Solve a w_j−w_(j−1)−w_(j+1)=δ_0−δ_1 over Q using affine recurrence.
    prev=(0,1,0);cur=(1,0,0);forms=[]
    for j in range(L):
      forms.append(cur)
      src=1 if j==0 else -1 if j==1 else 0
      nxt=tuple(a*cur[i]-prev[i]-(src if i==2 else 0) for i in range(3))
      prev,cur=cur,nxt
    A,B,C=cur[0]-1,cur[1],-cur[2];D,E,F=prev[0],prev[1]-1,-prev[2]
    det=A*E-B*D;assert det
    w0=Fraction(C*E-B*F,det);wm=Fraction(A*F-C*D,det)
    w=[x*w0+y*wm+z for x,y,z in forms]
    assert all(a*w[j]-w[(j-1)%L]-w[(j+1)%L]==(1 if j==0 else -1 if j==1 else 0) for j in range(L))
    order=math.lcm(*(x.denominator for x in w))
    alpha=2/(a+math.sqrt(a*a-4));D=1/alpha-alpha
    midpoint_bound=D*(1-alpha**L)/((1-alpha)**2*alpha**(L//2-1))
    assert order>=midpoint_bound*(1-1e-12)
    return dict(a=a,order=str(order),order_bits=order.bit_length(),
         midpoint_numerator=str(w[L//2].numerator),midpoint_denominator=str(w[L//2].denominator),
         irrational_lower_bound=midpoint_bound)

def torsion_bound():
    tests=[]
    for L in [2,4,6,8,12,16,24,32,48,64,96,128]:
      x=massive_cycle(L,6);y=massive_cycle(L,10)
      primary=math.lcm(L,int(x['order']),int(y['order']))
      tests.append(dict(L=L,one_alternating_direction=x,two_alternating_directions=y,
                        necessary_charge_multiple=str(primary),necessary_charge_bits=primary.bit_length(),
                        necessary_S_fixed_unit_charge_bits=(primary**2).bit_length()))
    return tests

def torus_rounding(L,Q,displacement):
    n=L**3;m=3*n
    # positive-edge toroidal records, including distinct oppositely directed edges at L=2
    ind=np.arange(n).reshape((L,L,L))
    tails=[];heads=[]
    for axis in range(3):
        tails.extend(ind.ravel());heads.extend(np.roll(ind,-1,axis=axis).ravel())
    tails=np.array(tails);heads=np.array(heads);cols=np.arange(m)
    B=sparse.coo_matrix((np.r_[np.ones(m),-np.ones(m)],(np.r_[tails,heads],np.r_[cols,cols])),shape=(n,m)).tocsr()
    q=np.zeros((L,L,L));q[0,0,0]=Q;q[displacement]-=Q
    k=4*np.sin(np.pi*np.arange(L)/L)**2
    lam=k[:,None,None]+k[None,:,None]+k[None,None,:]
    z=np.fft.fftn(q);z[0,0,0]=0;lam[0,0,0]=1
    potential=np.fft.ifftn(z/lam).real
    E=potential.ravel()[tails]-potential.ravel()[heads]
    assert max(abs(B@E-q.ravel()))<1e-8
    E=np.where(abs(E-np.rint(E))<1e-9,np.rint(E),E)
    lo=np.floor(E).astype(int);f=E-lo
    b=q.ravel()-B@lo
    # Minimize deterministic linear extension of squared rounding cost.
    lp=linprog(1-2*f,A_eq=B[1:,:],b_eq=b[1:],bounds=np.c_[np.zeros(m),np.where(f>0,1,0)],
               method='highs-ds')
    assert lp.success
    x=np.rint(lp.x).astype(int)
    assert max(abs(lp.x-x))<1e-7
    integer=lo+x
    assert np.array_equal(B@integer,q.ravel())
    cost=float(np.sum((integer-E)**2));var=float(np.sum(f*(1-f)))
    assert cost<=var+1e-7 and var<=m/4+1e-7
    S=Q**2;g=1
    return dict(L=L,Q=Q,S=S,displacement=displacement,
          minimum_integer_rounding_cost=cost,variance_bound=var,m_over_four=m/4,
          electrostatic_energy=float(E@E/(2*S)),rounding_excess_upper=cost/(2*S),
          universal_excess_upper=m/(8*S),nontrivial_remainder_links=int(np.count_nonzero(f)),
          unit_charge_recoil_sum_rule=g*(m-n+1)/(2*m))

if __name__=='__main__':
    cases=[]
    for shape,S,Q,R,U,K in [
      ((2,2),.5,1,3,1,1),((2,2),1,1,4,1,1),((2,2),1,1,8,1,1),
      ((2,2),4,2,10,1,1),((2,2),.5,1,8,2,.5),((2,3),1,1,6,1,1),
      ((2,3),2,1,7,1,1),((2,3),4,2,9,1,1),
      ((2,2,2),1,1,4,1,1),((2,2,2),1,1,5,1,1),
      ((2,2),1,1,8,1,0),((2,3),1,1,8,1,0)]:
        cases.append(recoil_case(shape,S,Q,R,U,K))
    roundcases=[]
    for L in [2,3,4,6,8,12,16]:
      for Q in [1,max(1,round(L**1.5)),L**2]:
        for d in [(1,0,0),(L//2,L//2,L//2)]:roundcases.append(torus_rounding(L,Q,d))
    out=dict(recoil_cases=cases,rounding_cases=roundcases,torsion_lower_bounds=torsion_bound(),
        gauss_basis_states=sum(x['states'] for x in cases),
        directed_hops=sum(len(x['directed_hops']) for x in cases))
    print(json.dumps(out,indent=2))
