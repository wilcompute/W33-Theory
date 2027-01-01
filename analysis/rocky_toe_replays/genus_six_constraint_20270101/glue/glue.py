"""K12 genus-six discriminant gluing, prime-power reversible encoding, characteristic and entanglement certificates."""
import sympy as s,numpy as np,math,json
from itertools import combinations,product
from collections import Counter,deque
from pathlib import Path
from sympy.matrices.normalforms import hermite_normal_form
P=Path(__file__).parent
T=json.loads((P/'faces.json').read_text());E=list(combinations(range(12),2));idx={e:i for i,e in enumerate(E)}
B=s.zeros(12,66);F=s.zeros(66,44)
for k,(i,j) in enumerate(E):B[i,k]=-1;B[j,k]=1
for j,t in enumerate(T):
    for a,b in zip(t,t[1:]+t[:1]):F[idx[tuple(sorted((a,b)))],j]=1 if a<b else -1
assert B*F==s.zeros(12,44) and F*s.ones(44,1)==s.zeros(66,1)
H=s.Matrix.hstack(*B.col_join(F.T).nullspace());d=math.lcm(*[int(v.q) for v in H]);N=H*d
R=hermite_normal_form(s.Matrix([[int(v) for v in row] for row in N.T.tolist()]))
W=s.Matrix([[int(v) for v in row] for row in (H*d*R.T.inv()).T.tolist()]).lll().T
Z=B.T[:,:-1].row_join(F[:,:-1]).row_join(W);G=Z.T*Z
A=6912*Z.inv();M=6912*G.inv()
assert all(z.q==1 for z in A) and all(z.q==1 for z in M)
assert A==M*Z.T and A.T*G*A==6912**2*s.eye(66)
blocks=[Z[:,:11],Z[:,11:54],W];ds=[11,43,12]
assert all(hermite_normal_form(b.T)==s.eye(b.cols) for b in blocks)
dets=[int((b.T*b).det(method='domain-ge')) for b in blocks];I=math.isqrt(math.prod(dets));assert I*I==math.prod(dets)
z,g,a,m,b,f,w=[np.array(v,dtype=np.int64) for v in (Z,G,A,M,B,F,W)]
sl=[slice(0,11),slice(11,54),slice(54,66)]
def rref(a,p=2):
 a=np.array(a,dtype=np.int64).copy()%p;nr,nc=a.shape;r=0;piv=[]
 for c in range(nc):
  k=next((k for k in range(r,nr) if a[k,c]),None)
  if k is None:continue
  a[[r,k]]=a[[k,r]];a[r]=a[r]*pow(int(a[r,c]),-1,p)%p
  for k in range(nr):
   if k!=r:a[k]=(a[k]-a[k,c]*a[r])%p
  piv.append(c);r+=1
  if r==nr:break
 return a,piv
def rank(a,p=2):return len(rref(a,p)[1])
def null(a,p=2):
 R,J=rref(a,p);n=a.shape[1];free=[j for j in range(n) if j not in J];out=np.zeros((n,len(free)),dtype=np.int64)
 for k,j in enumerate(free):
  out[j,k]=1
  for r,c in enumerate(J):out[c,k]=-R[r,j]%p
 assert not np.any(a@out%p)
 return out
def solv(a,b,p=2):
 r,piv=rref(np.column_stack([a,b]),p)
 if a.shape[1] in piv:return None
 x=np.zeros(a.shape[1],dtype=np.int64)
 for j,i in enumerate(piv):x[i]=r[j,-1]
 assert not np.any((a@x-b)%p)
 return x
def inv(a,p):
 n=len(a);r,J=rref(np.column_stack([a,np.eye(n,dtype=np.int64)]),p);assert J[:n]==list(range(n));return r[:,n:]
def left(a,p=2):
 rows=rref(a.T,p)[1];out=np.zeros((a.shape[1],a.shape[0]),dtype=np.int64);out[:,rows]=inv(a[rows],p);return out
def vpad(x,p,k):
 if not x:return k
 v=0
 while x%p==0:x//=p;v+=1
 return v
def modular_smith(a,p,k,track=True):
 q=p**k;D=np.array(a,dtype=np.int64)%q;nr,nc=D.shape
 U=np.eye(nr,dtype=np.int64);V=np.eye(nc,dtype=np.int64);ops=[];vals=[]
 for i in range(min(nr,nc)):
  # min p-adic valuation in active submatrix
  pivot=None;d=1
  for v in range(k):
   where=np.argwhere(D[i:,i:]%(d*p)!=0)
   if len(where):pivot=where[0]+i;break
   d*=p
  if pivot is None:break
  r,c=map(int,pivot)
  if r!=i:D[[r,i]]=D[[i,r]];U[[r,i]]=U[[i,r]];ops.append(('swap',r,i,0))
  if c!=i:D[:,[c,i]]=D[:,[i,c]];V[:,[c,i]]=V[:,[i,c]]
  t=pow(int(D[i,i]//d),-1,q)
  if t!=1:D[i]=D[i]*t%q;U[i]=U[i]*t%q;ops.append(('scale',i,i,t))
  assert D[i,i]==d
  for j in range(i+1,nr):
   if not D[j,i]:continue
   assert D[j,i]%d==0
   t=(-int(D[j,i]//d))%q;D[j]=(D[j]+t*D[i])%q;U[j]=(U[j]+t*U[i])%q;ops.append(('sum',i,j,t))
  for j in range(i+1,nc):
   if not D[i,j]:continue
   assert D[i,j]%d==0
   t=(-int(D[i,j]//d))%q;D[:,j]=(D[:,j]+t*D[:,i])%q;V[:,j]=(V[:,j]+t*V[:,i])%q
  vals.append(v)
 D0=np.zeros_like(D)
 for i,v in enumerate(vals):D0[i,i]=p**v
 assert np.array_equal(D,D0) and not np.any((U@a@V-D)%q)
 Ui=np.eye(nr,dtype=np.int64)
 invops=[]
 for t,i,j,c in reversed(ops):
  if t=='swap':Ui[[i,j]]=Ui[[j,i]];invops.append((t,i,j,0))
  elif t=='scale':c=pow(c,-1,q);Ui[i]=Ui[i]*c%q;invops.append((t,i,j,c))
  else:c=(-c)%q;Ui[j]=(Ui[j]+c*Ui[i])%q;invops.append((t,i,j,c))
 assert not np.any((Ui@U-np.eye(nr,dtype=np.int64))%q)
 return vals,U,Ui,V,invops
def log_order(a,p,k):
 return sum(k-v for v in modular_smith(a,p,k)[0])
def kernel_image(A,rows,p,k):
 q=p**k;v,U,Ui,V,ops=modular_smith(A[rows,:],p,k)
 factor=np.ones(A.shape[1],dtype=np.int64)
 for i,e in enumerate(v):factor[i]=p**(k-e)
 K=A@(V*factor)%q
 assert not np.any(K[rows,:]%q)
 return K
# Hardware graph
nodes=['e'+str(i) for i in range(66)]+['v'+str(i) for i in range(12)]+['f'+str(i) for i in range(44)]+['h'+str(i) for i in range(12)]
adj={x:set() for x in nodes};ndx={x:i for i,x in enumerate(nodes)}
def link(u,v):adj[u].add(v);adj[v].add(u)
for j,(u,v) in enumerate(E):
 link('e'+str(j),'v'+str(u));link('e'+str(j),'v'+str(v))
 for t in range(44):
  if f[j,t]:link('e'+str(j),'f'+str(t))
# distinct anchor edges using harmonic-support matching (actual rank12 ensures one).
match={}
def augment(j,seen):
 for i in np.flatnonzero(w[:,j]):
  i=int(i)
  if i in seen:continue
  seen.add(i)
  if i not in match or augment(match[i],seen):match[i]=j;return True
 return False
assert all(augment(j,set()) for j in range(12))
anchors={j:i for i,j in match.items()}
for j,i in anchors.items():link('h'+str(j),'e'+str(i))
def loc(i):return 'v'+str(i) if i<11 else 'f'+str(i-11) if i<54 else 'h'+str(i-54)
def path(u,v):
 q=deque([[u]]);seen={u}
 while q:
  z=q.popleft()
  if z[-1]==v:return z
  for a in sorted(adj[z[-1]]):
   if a not in seen:seen.add(a);q.append(z+[a])
 raise RuntimeError
def routed(ops,Ui,q):
 U=np.eye(len(nodes),dtype=np.int64);counts=Counter();maxd=0
 def sw(u,v):
  assert v in adj[u];i,j=ndx[u],ndx[v];U[[i,j]]=U[[j,i]];counts['SWAP']+=1
 for typ,i,j,c in ops:
  u,v=loc(i),loc(j)
  if typ=='scale':U[ndx[u]]=U[ndx[u]]*c%q;counts['SCALE']+=1;continue
  p=path(u,v);maxd=max(maxd,len(p)-1)
  pre=list(zip(p[:-2],p[1:-1]))
  for a,b in pre:sw(a,b)
  if typ=='swap':sw(p[-2],p[-1])
  else:
   U[ndx[p[-1]]]=(U[ndx[p[-1]]]+c*U[ndx[p[-2]]])%q;counts['SUM']+=1
  for a,b in reversed(pre):sw(a,b)
 inds=[ndx[loc(i)] for i in range(66)];others=[i for i in range(len(nodes)) if i not in inds]
 assert np.array_equal(U[np.ix_(inds,inds)],Ui%q)
 assert np.array_equal(U[np.ix_(others,others)],np.eye(len(others),dtype=np.int64))
 assert not np.any(U[np.ix_(inds,others)]) and not np.any(U[np.ix_(others,inds)])
 return dict(counts=counts,total=sum(counts.values()),max_route_distance=maxd,hardware_sites=len(nodes))
def power_data(p,k):
 q=p**k;A0=a%q
 vals,U,Ui,V,ops=modular_smith(A0,p,k)
 dd=[k-v for v in vals]
 logL=sum(dd)
 assert logL==s.factorint(I)[p]
 # Independent one-register subgroup state for each diagonal p^v R, followed by Ui.
 # Verify generator identities against original A image via V.
 assert not np.any((Ui[:,:len(vals)]*np.array([p**v for v in vals])-A0@V[:,:len(vals)])%q)
 routing=routed(ops,Ui,q)
 K=kernel_image(A0,sl[2],p,k);Kprime=kernel_image(A0,sl[0],p,k)
 lk=log_order(K,p,k)
 assert lk==logL-s.factorint(dets[2])[p]
 assert lk==log_order(K[sl[0]],p,k)==log_order(K[sl[1]],p,k)
 lB1=log_order(Kprime[sl[1]],p,k)
 lsum=log_order(np.column_stack([K[sl[1]],Kprime[sl[1]]]),p,k)
 lr=lk+lB1-lsum
 assert 0<=lr<=lk
 # independent D block orders and each local surjection
 for j,block in enumerate(sl):
  assert log_order(A0[block],p,k)==s.factorint(dets[j]).get(p,0)
 out=dict(p=p,modulus=q,gluing_cyclic_exponents=dd,log_gluing_order=logL,
          kernel_H_log_order=lk,relative_shift_log_order=lr,bell_log_dimension=lk-lr,
          prime_power_entanglement_dimension=p**(lk-lr),routing=routing,abstract_row_gates=len(ops),
          input_uniform_subgroups=[dict(register=i,step=p**v,count=p**(k-v)) for i,v in enumerate(vals)],
          inverse_row_operation_schedule=ops)
 return out,Ui[:,:len(vals)]
def torsion(L):
 # L[2] on 66 residue bits: compressed local D[2] coordinate basis.
 dd=[];P=[];Q=[];k=8
 for t in sl:
  vals,U,Ui,V,ops=modular_smith(m[t,t],2,k)
  C=Ui[:,:len(vals)]%2;dd.append(C.shape[1]);P.append(left(C));Q.append(C)
 from sympy import diag
 PP=np.array(diag(*[s.Matrix(x) for x in P]),dtype=np.int64)
 QQ=np.array(diag(*[s.Matrix(x) for x in Q]),dtype=np.int64)
 L0=PP@L%2
 assert not np.any((QQ@L0-L)%2) and rank(L0)==L.shape[1]
 n,r=L0.shape;Z0=null(L0.T);cuts=np.cumsum([0]+dd);ss=[slice(cuts[i],cuts[i+1]) for i in range(3)]
 def cocom(C):
  ker=[null(C[j,:]) for j in ss];return [x.shape[1] for x in ker],rank(np.concatenate(ker,axis=1))
 cx,rx=cocom(L0);cz,rz=cocom(Z0)
 ghz=n-rx-rz
 only=[r-rank(np.concatenate([L0[ss[j]] for j in range(3) if j!=i],axis=0)) for i in range(3)]
 ent=[rank(L0[j])-only[i] for i,j in enumerate(ss)]
 ea=(ent[0]+ent[1]-ent[2]-ghz)//2;eh=(ent[0]+ent[2]-ent[1]-ghz)//2;eb=(ent[1]+ent[2]-ent[0]-ghz)//2
 assert min(ea,eh,eb,ghz)>=0
 assert 2*(ea+eh+eb)+3*ghz==sum(ent)
 # Explicit local normal form: AH/BH Bell factors and parity-plane GHZ factors.
 coA=null(L0[ss[0]]);coB=null(L0[ss[1]])
 PA=L0[ss[2]]@coA%2;PB=L0[ss[2]]@coB%2
 rel=null(np.column_stack([PA,PB]));assert rel.shape==(16,4)
 u=coA@rel[:8]%2;v=coB@rel[8:]%2
 assert np.array_equal(L0[ss[2]]@u%2,L0[ss[2]]@v%2)
 def extend(base,choices):
  cols=list(base.T);added=[]
  for c0 in choices.T:
   if rank(np.column_stack(cols+[c0]))>len(cols):cols.append(c0);added.append(c0)
  return np.column_stack(added) if added else np.zeros((base.shape[0],0),dtype=np.int64)
 Aonly=extend(v,coB);Bonly=extend(u,coA)
 assert Aonly.shape==(r,4) and Bonly.shape==(r,4)
 Cgen=np.column_stack([Aonly,Bonly,v,u]);assert rank(Cgen)==r
 ba=L0[ss[0]]@np.column_stack([Aonly,v])%2
 bb=L0[ss[1]]@np.column_stack([Bonly,u])%2
 bh=L0[ss[2]]@np.column_stack([Aonly,Bonly,v])%2
 ba=np.column_stack([ba,extend(ba,np.eye(10,dtype=np.int64))])
 bb=np.column_stack([bb,extend(bb,np.eye(10,dtype=np.int64))])
 UL=np.array(s.diag(s.Matrix(inv(ba,2)),s.Matrix(inv(bb,2)),s.Matrix(inv(bh,2))),dtype=np.int64)
 canonical=np.zeros((32,16),dtype=np.int64)
 for j in range(4):
  canonical[j,j]=canonical[20+j,j]=1
  canonical[10+j,4+j]=canonical[24+j,4+j]=1
  canonical[4+j,8+j]=canonical[28+j,8+j]=1
  canonical[14+j,12+j]=canonical[28+j,12+j]=1
 assert np.array_equal(UL@L0@Cgen%2,canonical)
 # enumerate all 2^16 words, support and projection ranks.
 x=((np.arange(2**r,dtype=np.uint64)[:,None]>>np.arange(r,dtype=np.uint64))&1).astype(np.int64)
 y=x@L0.T%2
 assert len(np.unique(y,axis=0))==2**r
 assert np.array_equal(x@Cgen.T@L0.T@UL.T%2,x@canonical.T%2)
 projected=[len(np.unique(y[:,j],axis=0)) for j in ss]
 assert projected==[2**rank(L0[j]) for j in ss]
 return dict(block_bits=dd,latent_bits=r,entropy_bits=ent,local_product_bits=[d-e for d,e in zip(dd,ent)],
 co_local_X_dimensions=cx,co_local_Z_dimensions=cz,co_local_X_span=rx,co_local_Z_span=rz,GHZ=ghz,
 EPR_AB=ea,EPR_AH=eh,EPR_BH=eb,enumerated_words=len(x),compressed_support=L0.tolist(),single_block_intersections=only,
 projection_orders=projected,local_normal_form=UL.tolist(),latent_basis_change=Cgen.tolist(),canonical_support=canonical.tolist())
def chars():
 w0=solv(z,np.ones(66,dtype=np.int64));assert w0 is not None
 wcan=solv(z[:,:54],np.ones(66,dtype=np.int64));assert wcan is not None
 wc=np.concatenate([wcan,np.zeros(12,dtype=np.int64)])
 assert not np.any((g@wc-np.diag(g))%2)
 chi0=solv(g,np.diag(g));assert chi0 is not None
 ker=null(g);qbad=[]
 # Each compatible lift restricts q_L=0; otherwise character vector 1-Zw is nonzero.
 C=(z@ker)%2
 assert rank(C)==16 and ker.shape[1]==32
 # Explicit bad correction and 66 generator signs
 bad=(wc+ker[:,next(i for i in range(ker.shape[1]) if np.any(C[:,i]))])%2
 for h in [wc,bad]:
  assert not np.any((g@h-np.diag(g))%2);qbad.append(((np.ones(66,dtype=int)-z@h)%2).tolist())
 assert not any(qbad[0]) and any(qbad[1])
 # Character restriction to L[2] depends on the two direct Z2 factors only.
 vals,UU,UI,V,ops=modular_smith(a,2,8)
 powers=[8-v for v in vals]
 E2=V[:,:len(vals)]*np.array([2**(d-1) for d in powers])%2
 full=V[:,:len(vals)].T@C%2;restrict=E2.T@C%2
 assert rank(full)==16 and rank(restrict)==2
 invis=null(restrict)
 witness=next(x for x in invis.T if np.any(C@x%2))
 hidden_bad=(wc+ker@witness)%2
 hidden_sign=(np.ones(66,dtype=np.int64)-z@hidden_bad)%2
 assert np.any(hidden_sign) and not np.any(E2.T@hidden_sign%2)
 # Characteristic changes are exact phase-Pauli errors in D: d= -G delta/2.
 syndrome_charge=-(g@ker)//2
 assert not np.any((g@ker)%2)
 assert not np.any((m@syndrome_charge+3456*ker)%6912)
 # Fourier coset shift carries full 16-bit characteristic mismatch; remaining 16
 # directions are L-equivalent shifts. The pairing with ambient gluing charges
 # is precisely the sign character C.
 assert not np.any(2*syndrome_charge.T@m@z.T+6912*ker.T@z.T)
 # Full q for independent generators by exact ambient identity; nontrivial sign on L.
 return dict(characteristic_dimension=ker.shape[1],compatible_dimension=66-rank(z),compatible_fraction="1/65536",
  compatible_harmonic_zero_dimension=54-rank(z[:,:54]),each_harmonic_choice_extensions=2**(54-rank(z[:,:54])),
  compatible_w=wc.tolist(),incompatible_w=bad.tolist(),generator_sign_exponents=qbad,
  raw_characteristic_solution=chi0.tolist(),full_phase_return_compatible=1,full_phase_return_incompatible=0,
  full_character_sign_rank=rank(full),order2_character_sign_rank=rank(restrict),
  invisible_bad_characteristic=hidden_bad.tolist(),invisible_bad_sign=hidden_sign.tolist(),
  invisible_full_mismatch_characters=2**14-1,
  characteristic_phase_syndrome_charges=syndrome_charge.tolist(),
  normalized_gauss_product_compatible=1,missing_harmonic_fidelity=f'1/{dets[2]}')
def wind():
 C=b.T[:,:-1];D=f[:,:-1]
 # kernel of W logical projection means W coefficients satisfying Wc in given row span
 # use annihilator of stabilizer basis to calculate quotient logical coordinates.
 X=null(D.T).T@w%2;Y=null(C.T).T@w%2
 assert not np.any(w.T@w%2)
 assert not np.any(b@w%2) and not np.any(f.T@w%2)
 c=((np.arange(4096,dtype=np.uint64)[:,None]>>np.arange(12,dtype=np.uint64))&1).astype(np.int64)
 supports=c@w.T%2
 vals=np.sum(supports,axis=1)
 x=np.any(c@X.T%2,axis=1);y=np.any(c@Y.T%2,axis=1)
 return dict(W_rank=rank(w),primal_homology_rank=rank(X),dual_homology_rank=rank(Y),joint_rank=rank(np.vstack([X,Y])),
  self_pairing_rank=rank(w.T@w%2),cut_dual_rank=rank(z[:,:54]),full_Z_rank=rank(z),
  all_binary_harmonic_combinations=len(c),nonzero_primal_homology_words=int(np.sum(x)),nonzero_dual_homology_words=int(np.sum(y)),
  primal_nonzero_min_weight=int(min(vals[x])),dual_nonzero_min_weight=int(min(vals[y])),
  logical_status_hist=Counter(f'{int(a)}{int(b)}' for a,b in zip(x,y)))
def main():
 p2,L2=power_data(2,8);p3,L3=power_data(3,3)
 tor=torsion(L2%2);ch=chars();wi=wind()
 dAB=p2['prime_power_entanglement_dimension']*p3['prime_power_entanglement_dimension']
 out=dict(gluing_index=I,discriminant_order=I*I,determinants=dets,anchors={str(j):list(E[i]) for j,i in anchors.items()},
    prime_power=[p2,p3],order2_torsion=tor,characteristics=ch,mod2_harmonic_winding=wi,
    post_harmonic_trace_bell_dimension=dAB,post_harmonic_trace_log_negativity=math.log(dAB),
    full_fourier_acceptance=1,mixed_fourier_acceptance=f'1/{I}')
 (P/'results.json').write_text(json.dumps(out,indent=2)+'\n')
 for x in (p2,p3):print({k:v for k,v in x.items() if k not in ['inverse_row_operation_schedule','input_uniform_subgroups']})
 print('torsion', {k:v for k,v in tor.items() if k!='compressed_support'})
 print('char', {k:v for k,v in ch.items() if not isinstance(v,list)})
 print('wind',wi,'BELL',dAB)
if __name__=='__main__':main()
