"""Exact mass/transport disentangling from the actual moving-blank exchange words.
sectors.py copied from published record_sector_20270101.
"""
import itertools as it,json
from collections import deque
from pathlib import Path
import numpy as np
from sectors import C,X,t,reps,key,step,dims,group
HERE=Path(__file__).resolve().parent
CS=[C(np.eye(3)[i])for i in range(3)]
DS=[np.diag(X[:,i])for i in range(3)]
MATCH=[[next(q for q in range(4)if p!=q and X[p,j]==X[q,j])for p in range(4)]for j in range(3)]
P5=np.eye(5,dtype=int)
def comp(a,b):return tuple(a[j]for j in b)
def inv(a):return tuple(a.index(j)for j in range(len(a)))
def mul(A,B):return tuple(comp(a,b)for a,b in zip(A,B))
e=tuple(range(5));ident=(e,)*4
def bfs(G):
 old={ident:()};queue=deque([ident])
 while queue:
  a=queue.popleft()
  for j,g in enumerate(G):
   b=mul(a,g)
   if b not in old:old[b]=old[a]+(j,);queue.append(b)
 return old

def HPORT():
 hs=[]
 for p in range(4):
  hp=np.eye(5,dtype=int)
  for q in range(4):
   a=np.array([1,2,3,4])[np.where(np.all(X==X[p]*X[q],axis=1))[0][0]]
   hp[q+1]=np.eye(5,dtype=int)[a]
  hs.append(hp)
 for h in hs:
  assert np.array_equal(h@h,P5) and round(np.linalg.det(h))==1
  assert np.array_equal(h[0],P5[0])
 return hs
HP=HPORT()
# HP[p] is the even label permutation fixing blank and mapping port 0 to p.
# Here p=1,2,3 correspond to DIRECTION 0,1,2 respectively.
for j in range(3):assert HP[j+1][1,MATCH[j][0]+1]==1

def diagonal_group():
 G=[tuple(key(t[p]@t[MATCH[j][p]])for p in range(4))for j in range(3)]
 allgens=G+[tuple(G[j][MATCH[k][p]]for p in range(4))for j,k in it.product(range(3),repeat=2)]
 words=bfs(allgens)
 assert len(words)==60
 # Gauge transforms each conditional tuple to a single common A5 element.
 for u in words:
  allg=[key(HP[p].T@P5[list(u[p])]@HP[p])for p in range(4)]
  assert len(set(allg))==1
 assert {key(HP[0].T@P5[list(u[0])]@HP[0])for u in words}==set(reps)
 return G,len(words),max(map(len,words.values()))

def body():
 G,size,diam=diagonal_group()
 # Check exact group words used by local A_j conjugation.
 checks=0
 for j,p in it.product(range(3),range(4)):
  q=MATCH[j][p]
  assert comp(inv(G[j][p]),G[j][q])==G[j][p]
  checks+=1
 # B rotations from W(a,b)†W(a,b') and A rotations via local L.
 rng=np.random.default_rng(1729);res=0.;ctr=0;rows=[]
 for i,d in enumerate(dims):
  I=np.eye(4*d);J=np.eye(d)
  A=[];B=[];F=[]
  for j in range(3):
   Bj=np.kron(CS[j],J)
   Aj=np.block([[CS[j][p,q]*reps[key(t[p]@t[q])][i]for q in range(4)]for p in range(4)])
   A.append(Aj);B.append(Bj)
   R=np.kron(1j*CS[j],J)
   # independently build expected onsite L as inverse conditional record permutation.
   expected=np.zeros((4*d,4*d),complex)
   for p in range(4):
    expected[p*d:(p+1)*d,p*d:(p+1)*d]=reps[inv(G[j][p])][i]
   assert np.max(abs(expected@Bj@expected.conj().T-Aj))<1e-12
   for k in [np.zeros(3),rng.normal(size=3),rng.uniform(-np.pi,np.pi,size=3)]:
    z=np.eye(3)[j]
    # R from two W's sharing their A: 0-degree leg and orthogonal B leg.
    l=(j+1)%3;m=(j+2)%3
    # C_l C_m=-i C_j for cyclic order; reverse gives R=i C_j.
    raw=step(i,z,np.eye(3)[m],k).conj().T@step(i,z,np.eye(3)[l],k)
    assert np.max(abs(raw-R))<1e-11
    W=step(i,z,z,k)
    L=W@raw@W.conj().T@raw.conj().T
    T=W@L
    texpected=np.kron(np.diag(np.exp(-2j*k[j]*X[:,j])),J)
    for err in [np.max(abs(L-expected)),np.max(abs(T-texpected)),
                np.max(abs(W@W@W-np.kron(np.diag(np.exp(-6j*k[j]*X[:,j])),J)))]:
     res=max(res,float(err));assert err<1e-11
    # Conjugation by arbitrary onsite mass coin rotation can be realized two ways.
    b2=(np.eye(3)[m]+np.eye(3)[l])/np.sqrt(2)
    Q=step(i,z,np.eye(3)[m],k).conj().T@step(i,z,b2,k)
    target=(I+R)/np.sqrt(2)
    assert np.max(abs(Q-target))<1e-11
    assert np.max(abs(L@Q@L.conj().T-(I+1j*Aj)/np.sqrt(2)))<1e-11
    ctr+=1
  # verify quaternionic port gauge explicitly.
  Tg=np.zeros((4*d,4*d),complex)
  for p in range(4):Tg[p*d:(p+1)*d,p*d:(p+1)*d]=reps[key(HP[p])][i]
  for j in range(3):
   hj=HP[j+1]
   Rb=reps[key(hj)][i]
   Ra=reps[key(t[0]@t[MATCH[j][0]]@hj)][i]
   assert np.max(abs(Rb@Rb-J))<1e-12 and np.max(abs(Ra@Ra-J))<1e-12
   assert np.max(abs(Tg.conj().T@B[j]@Tg-np.kron(CS[j],Rb)))<1e-12
   assert np.max(abs(Tg.conj().T@A[j]@Tg-np.kron(CS[j],Ra)))<1e-12
  # Momentum shift parity obstruction. All fixed words, including inverse gates.
  for n in (1,2,3,4,7,10):
   k=rng.normal(size=3);U=I.copy().astype(complex);Up=U.copy()
   for _ in range(n):
    a=rng.uniform(.1,1,3);a/=np.linalg.norm(a)
    b=rng.uniform(.1,1,3);b/=np.linalg.norm(b)
    w=step(i,a,b,k);wp=step(i,a,b,k+np.pi/2)
    if rng.integers(2):w=w.conj().T;wp=wp.conj().T
    U=U@w;Up=Up@wp
   err=float(np.max(abs(Up-(-1)**n*U)));assert err<2e-11
   rows.append(dict(d=d,word_length=n,parity_residual=err))
 out=dict(conditional_record_group=size,group_word_diameter=diam,exact_tuple_checks=checks,
          actual_block_controls=ctr,maximum_native_word_residual=res,parity_obstruction=rows,
          local_transport='T_j = W_j L_j, L_j = W_j (iC_j) W_j^dagger (iC_j)^dagger',
          pure_transport_scale=2,quaternion_gauge='B_j -> C_j times involution h_j; A_j -> C_j times involution t0 t_partner h_j')
 (HERE/'native_words.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
 print('PASS',ctr,'native controls',res,'group',size,diam,'parity words',len(rows))
if __name__=='__main__':body()
