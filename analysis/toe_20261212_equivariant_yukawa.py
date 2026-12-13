"""Equivariant corrections and actual holomorphic matter/Higgs cubic through finite order."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_equivariant_tw_higgs.py').read_text(encoding='utf-8').split('orders=[{},A1]')[0])
import sympy as sp
def obs_at(orders,n):
 o={}
 for k in range(1,n):
  for ij,v in productmat(orders[k],orders[n-k]).items():accum(o,ij,v)
 return {ij:v for ij,v in o.items() if not zero(v)}
def projectmat(o):
 out={}
 for ij,v in o.items():
  assert zero(D(v)) and invpair(v,line(*ij))
  for i,c in enumerate(P(v,line(*ij))):
   for k,a in c.items():out[ij,i,k]=a
 return out
def prim(o):return {ij:checked_primitive(v,line(*ij)) for ij,v in o.items() if not zero(v)}
def addmat(*args):
 out={}
 for c,A in args:
  for ij,v in A.items():accum(out,ij,plus((c,v)))
 return {ij:v for ij,v in out.items() if not zero(v)}
def basisK(K,degree=1):
 for shift in (0,2):
  L=tuple(k-shift for k in K)
  if -1 in L or sum(k<=-2 for k in L)!=degree+int(shift==2):continue
  shape=tuple(abs(k+1) for k in L if k!=0)
  C=invbasis(shape,sum(k<=-2 for k in L))
  for i in range(C.shape[1]):
   e=coh(L,C[:,i].reshape(shape))
   if shift==0:v=(e,{})
   else:
    assert not proj(delta(e),K)
    v=(add((-1,hom(delta(e),K))),e)
   assert zero(D(v)) and invpair(v,K);yield v
def solve(cols,rhs):
 keys=sorted(set(rhs)|{k for c in cols for k in c})
 M0=[[c.get(k,0) for c in cols]+[-rhs.get(k,0)] for k in keys]
 n=len(cols)
 if P0 is None:
  M0=sp.Matrix(M0);r=int(M0[:,:n].rank());a=int(M0.rank())
  if r!=a:return r,a,None
  s,p=M0[:,:n].gauss_jordan_solve(M0[:,n]);s=s.subs({v:0 for v in p})
  return r,a,[Fraction(int(v.p),int(v.q)) for v in s]
 M0=[[int(x)%P0 for x in row] for row in M0];rank=0;piv=[]
 for j in range(n):
  k=next((i for i in range(rank,len(M0)) if M0[i][j]),None)
  if k is None:continue
  M0[rank],M0[k]=M0[k],M0[rank];M0[rank]=[(v*inv(M0[rank][j]))%P0 for v in M0[rank]]
  for i in range(len(M0)):
   if i!=rank and M0[i][j]:
    c=M0[i][j];M0[i]=[(a-c*b)%P0 for a,b in zip(M0[i],M0[rank])]
  piv.append(j);rank+=1
 if any(row[-1] for row in M0[rank:]):return rank,rank+1,None
 s=[0]*n
 for i,j in enumerate(piv):s[j]=M0[i][-1]
 return rank,rank,s
orders=[{},A1];rows=[];cols=[];bs=[]
limit=3 if '--short' in sys.argv else 5
def extra_sign(A,parity):
 return tuple(clean({k:v*(-1 if (k[1][0]+parity)%2 else 1) for k,v in c.items()}) for c in A)
if '--break-sign' not in sys.argv:
 assert all(extra_sign(v,(i==3)+(j==3))==v for (i,j),v in A1.items())
for n in range(2,limit+1):
 o=obs_at(orders,n);vv=projectmat(o);row=dict(order=n,initial_terms=len(vv),cochain_terms=sum(sum(map(len,v)) for v in o.values()))
 if vv:
  if n%3!=2:rows.append(row);break
  if not cols:
   for ij in A1:
    for v in basisK(line(*ij)):
     Q={ij:v};bs.append(({},Q));cols.append(projectmat(addmat((1,productmat(A1,Q)),(1,productmat(Q,A1)))))
   for ij in [(1,2),(2,1)]:
    for v in basisK(line(*ij)):
     Q={ij:v};C=prim(addmat((1,productmat(A1,Q)),(1,productmat(Q,A1))))
     bs.append((Q,C));cols.append(projectmat(addmat((1,productmat(A1,C)),(1,productmat(C,A1)),(1,productmat(orders[2],Q)),(1,productmat(Q,orders[2])))))
  r,aug,s=solve(cols,vv);row.update(rank=r,augmented=aug,variables=len(cols))
  if s is None:rows.append(row);break
  for c,(Q,C) in zip(s,bs):
   if c:
    orders[n-2]=addmat((1,orders[n-2]),(c,Q));orders[n-1]=addmat((1,orders[n-1]),(c,C))
  assert all(zero(plus((1,D(orders[n-1].get(ij,({},{})))),(1,v))) for ij,v in obs_at(orders,n-1).items())
  o=obs_at(orders,n);assert not projectmat(o);row['correction']=list(map(str,s))
 orders.append(prim(o));row['verified']=True;rows.append(row)
 print('EQUIV MC',row,flush=True)
 # stop at order5 for first exact pass; order6 optional
 if n==5:break
pairs=list(it.combinations(range(4),2))
def degree2(pair):return tuple(sum(B[i][j] for i in pair) for j in range(4))
def liftw(A):
 out={}
 for q in pairs:
  for l,i in enumerate(q):
   for (u,j),v in A.items():
    if u!=i or j==q[1-l]:continue
    w=list(q);w[l]=j;s=1 if w[0]<w[1] else -1;w=tuple(sorted(w));accum(out,(q,w),plus((s,v)))
 return out
def liftdual(A):return {(j,i):plus((-1,v)) for (i,j),v in A.items()}
def liftclass(W,start,degreefn,maxn):
 ws=[start];wr=[]
 for n in range(1,maxn+1):
  obs={}
  for k in range(1,n+1):
   for (u,v),a0 in W[k].items():
    if u in ws[n-k]:accum(obs,v,M(a0,ws[n-k][u]))
  obs={k:v for k,v in obs.items() if not zero(v)}
  assert all(zero(D(v)) and invpair(v,degreefn(q)) for q,v in obs.items())
  pp={str(q):[[(str(k),str(x)) for k,x in c.items()] for c in P(v,degreefn(q))] for q,v in obs.items() if not zero(P(v,degreefn(q)))}
  wr.append(dict(order=n,cochain_terms=sum(sum(map(len,v)) for v in obs.values()),projections=pp))
  if pp:break
  ws.append({q:checked_primitive(v,degreefn(q)) for q,v in obs.items()})
 return ws,wr
maxn=len(orders)-1
extra_symmetric=all(extra_sign(v,(i==3)+(j==3))==v for A in orders[1:] for (i,j),v in A.items())
print('EXTRA SIGN SYMMETRIC',extra_symmetric,flush=True)
W=[{}]+[liftw(A) for A in orders[1:]]
pair=(1,2);w0=list(basisK(degree2(pair)))[0]
assert extra_sign(w0,0)==w0
ws,wr=liftclass(W,{pair:w0},degree2,maxn)
print('HIGGS',wr,flush=True)
dual=[{}]+[liftdual(A) for A in orders[1:]]
dK=lambda i:tuple(-k for k in B[i])
ms=[];mr=[]
for i in (1,2,3):
 vv=list(basisK(dK(i)));assert len(vv)==1 and extra_sign(vv[0],int(i==3))==vv[0]
 z,rr=liftclass(dual,{i:vv[0]},dK,maxn);ms.append(z);mr.append(rr)
 print('MATTER',i,rr,flush=True)
maxy=min([len(ws)-1]+[len(z)-1 for z in ms])
Y=[]
for n in range(maxy+1):
 yy=[]
 for i,j in it.combinations_with_replacement(range(3),2):
  o=({},{});cnt=0
  for a in range(n+1):
   for b in range(n-a+1):
    c=n-a-b
    for (p,q),w in ws[c].items():
     x,y=ms[i][a],ms[j][b]
     for s,r,sgn in [(p,q,1),(q,p,-1)]:
      if s in x and r in y:o=plus((1,o),(sgn,M(M(x[s],y[r]),w)))
  assert zero(D(o)) and invpair(o,(0,0,0,0))
  pp=P(o,(0,0,0,0));yy.append(dict(entry=[i,j],coefficient=[str(v) for z in pp for v in z.values()]))
 Y.append(dict(order=n,entries=yy));print('YUKAWA',Y[-1],flush=True)
data=Path(__file__).resolve().parents[1]/'data'
suffix=('_broken_sign' if '--break-sign' in sys.argv else '')+('_exact' if P0 is None else '')
(data/('toe_20261212_equivariant_yukawa'+suffix+'.json')).write_text(json.dumps(dict(prime=P0,MC=rows,formal_order=maxn,Higgs=wr,matter=mr,Yukawa=Y,extra_sign_symmetric=extra_symmetric,
 defining_polynomial=[(list(k),v) for k,v in coeff.items()],
 scope='finite equivariant formal jets in graded-commutative model, actual cohomology products along chosen primitive/correction branch; not stability or all-order convergence'),indent=2),encoding='utf-8')
